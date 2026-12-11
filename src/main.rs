mod catalog;
mod goals;
mod learning;
mod narration;
mod pipeline;
mod quality;
mod source;
mod syllabi;
mod video;
mod vidiq;
mod voice_storage;
mod workflow;
mod worksheet;

use axum::{
    Json, Router,
    extract::{DefaultBodyLimit, Path, Request, State},
    http::{HeaderValue, StatusCode, header},
    middleware::{self, Next},
    response::{IntoResponse, Response},
    routing::get,
};
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};
use sqlx::{PgPool, postgres::PgPoolOptions};
use std::{
    collections::BTreeMap,
    fs::{self, OpenOptions},
    io::{self, BufReader, Write},
    path::{Path as FilePath, PathBuf},
    sync::{Arc, Mutex},
};

#[derive(Clone, Debug, Serialize, Deserialize, sqlx::FromRow)]
struct Plan {
    id: i64,
    topic: String,
    language: String,
    status: String,
    plan: Value,
}

#[derive(Clone, Default)]
struct Local {
    next: i64,
    plans: BTreeMap<i64, Plan>,
    path: Option<PathBuf>,
}

impl Local {
    fn load(path: &FilePath) -> io::Result<Self> {
        if !path.is_absolute() {
            return Err(io::Error::new(
                io::ErrorKind::InvalidInput,
                "absolute draft path required",
            ));
        }
        let mut local = Self {
            path: Some(path.into()),
            ..Self::default()
        };
        let f = match fs::File::open(path) {
            Ok(f) => f,
            Err(e) if e.kind() == io::ErrorKind::NotFound => return Ok(local),
            Err(e) => return Err(e),
        };
        if f.metadata()?.len() > 32 * 1024 * 1024 {
            return Err(io::ErrorKind::InvalidData.into());
        }
        let rows: Vec<Plan> = serde_json::from_reader(BufReader::new(f))?;
        if rows.len() > 100 {
            return Err(io::ErrorKind::InvalidData.into());
        }
        for row in rows {
            if row.id <= 0
                || row.id >= i64::MAX
                || row.status != "draft"
                || !matches!(row.language.as_str(), "id" | "en")
                || !row.plan.is_object()
            {
                return Err(io::ErrorKind::InvalidData.into());
            }
            local.next = local.next.max(row.id);
            if local.plans.insert(row.id, row).is_some() {
                return Err(io::ErrorKind::InvalidData.into());
            }
        }
        Ok(local)
    }

    fn write_to_disk(&self) -> io::Result<()> {
        let Some(path) = &self.path else {
            return Ok(());
        };
        let mut tmp_name = path.as_os_str().to_owned();
        tmp_name.push(format!(".{}.tmp", std::process::id()));
        let tmp = PathBuf::from(tmp_name);
        let mut options = OpenOptions::new();
        options.write(true).create_new(true);
        #[cfg(unix)]
        {
            use std::os::unix::fs::OpenOptionsExt;
            options.mode(0o600);
        }
        let mut f = options.open(&tmp)?;
        let result = (|| -> io::Result<()> {
            serde_json::to_writer(&mut f, &self.plans.values().collect::<Vec<_>>())?;
            f.flush()?;
            f.sync_all()?;
            drop(f);
            fs::rename(&tmp, path)
        })();
        if result.is_err() {
            let _ = fs::remove_file(tmp);
        }
        result
    }

    fn modify<T>(
        &mut self,
        write: impl FnOnce(&mut Self) -> Result<T, AppError>,
    ) -> Result<T, AppError> {
        let before = self.path.as_ref().map(|_| self.clone());
        let item = write(self)?;
        if self.write_to_disk().is_err() {
            if let Some(snapshot) = before {
                *self = snapshot;
            }
            return Err(AppError::Internal);
        }
        Ok(item)
    }
}

#[derive(Clone)]
enum Store {
    Memory(Arc<Mutex<Local>>),
    Postgres(PgPool),
}
impl Default for Store {
    fn default() -> Self {
        Self::Memory(Arc::default())
    }
}

#[derive(Deserialize)]
struct Input {
    topic: String,
    language: String,
    #[serde(default)]
    brief: pipeline::Brief,
}

#[derive(Debug)]
enum AppError {
    Invalid,
    Internal,
    NotFound,
    Full,
    Duplicate,
}
impl IntoResponse for AppError {
    fn into_response(self) -> Response {
        let (code, error) = match self {
            Self::Invalid => (
                StatusCode::BAD_REQUEST,
                "Check topic length (3–160), language (id/en), duration (300/600/900), and brief fields.",
            ),
            Self::Internal => (StatusCode::INTERNAL_SERVER_ERROR, "Storage error."),
            Self::NotFound => (StatusCode::NOT_FOUND, "Draft not found."),
            Self::Duplicate => (
                StatusCode::CONFLICT,
                "A draft already exists for this section, Bloom process, command word and language.",
            ),
            Self::Full => (StatusCode::CONFLICT, "Demo is full. Delete an older draft."),
        };
        (code, Json(json!({ "error": error, "code": if matches!(self, Self::Duplicate) { "duplicate_draft" } else { "" } }))).into_response()
    }
}
impl From<sqlx::Error> for AppError {
    fn from(error: sqlx::Error) -> Self {
        if error.as_database_error().and_then(|e| e.constraint())
            == Some("creator_plans_narration_draft_key_uq")
        {
            Self::Duplicate
        } else {
            Self::Internal
        }
    }
}

fn validate(input: Input) -> Result<(String, String, Value), AppError> {
    let topic = input.topic.trim().to_owned();
    if !(3..=160).contains(&topic.chars().count())
        || topic.chars().any(char::is_control)
        || !matches!(input.language.as_str(), "id" | "en")
    {
        return Err(AppError::Invalid);
    }
    let brief = input.brief.normalized().ok_or(AppError::Invalid)?;
    if !brief.bloom.is_empty()
        && !narration::processes(&brief.depth, input.language == "id")
            .iter()
            .any(|(b, _)| *b == brief.bloom)
    {
        return Err(AppError::Invalid);
    }
    if !brief.command.is_empty() {
        let reference = syllabi::section(&brief.syllabus_section_id);
        let design = learning::build(reference.as_ref(), &brief.depth, &input.language);
        if !design["commands"]
            .as_array()
            .is_some_and(|verbs| verbs.iter().any(|verb| verb == &brief.command))
        {
            return Err(AppError::Invalid);
        }
    }
    let reference = syllabi::section(&brief.syllabus_section_id);
    if !goals::supports_valid(
        &brief.supporting_goals,
        reference.as_ref(),
        &brief.depth,
        &brief.bloom,
        &input.language,
    ) {
        return Err(AppError::Invalid);
    }
    let plan = pipeline::run(&topic, &input.language, brief);
    Ok((topic, input.language, plan))
}

#[derive(Deserialize)]
struct DraftBackup {
    format: String,
    version: u8,
    draft: Input,
}

async fn preview_import(Json(backup): Json<DraftBackup>) -> Result<Json<Value>, AppError> {
    if backup.format != "physics-ecosystem-draft" || backup.version != 1 {
        return Err(AppError::Invalid);
    }
    let (topic, language, plan) = validate(backup.draft)?;
    // Regenerate from validated input. Persisted IDs, permissions and rendered output are not imported.
    Ok(Json(json!({"topic":topic,"language":language,"plan":plan})))
}

async fn list(State(store): State<Store>) -> Result<Json<Vec<Plan>>, AppError> {
    let plans = match store {
        Store::Memory(db) => db.lock().map_err(|_| AppError::Internal)?.plans.values().rev().take(100).cloned().collect(),
        Store::Postgres(db) => sqlx::query_as::<_, Plan>("SELECT id, topic, language, status, plan FROM creator_plans ORDER BY id DESC LIMIT 100").fetch_all(&db).await?,
    };
    Ok(Json(plans))
}

fn check_unique(local: &Local, plan: &Value, excluding: Option<i64>) -> Result<(), AppError> {
    if let Some(key) = plan.get("draft_key")
        && local
            .plans
            .values()
            .any(|r| Some(r.id) != excluding && r.plan.get("draft_key") == Some(key))
    {
        return Err(AppError::Duplicate);
    }
    Ok(())
}

async fn create(
    State(store): State<Store>,
    Json(input): Json<Input>,
) -> Result<(StatusCode, Json<Plan>), AppError> {
    let (topic, language, plan) = validate(input)?;
    let record = match store {
        Store::Memory(db) => {
            let mut db = db.lock().map_err(|_| AppError::Internal)?;
            check_unique(&db, &plan, None)?;
            if db.plans.len() >= 100 { return Err(AppError::Full); }
            db.modify(|local| {
                local.next = local.next.checked_add(1).ok_or(AppError::Full)?;
                let r = Plan { id: local.next, topic, language, plan, status: "draft".into() };
                local.plans.insert(r.id, r.clone());
                Ok(r)
            })?
        }
        Store::Postgres(db) => sqlx::query_as::<_, Plan>("INSERT INTO creator_plans (topic, language, plan) VALUES ($1, $2, $3) RETURNING id, topic, language, status, plan")
            .bind(topic).bind(language).bind(plan).fetch_one(&db).await?,
    };
    Ok((StatusCode::CREATED, Json(record)))
}

async fn read(State(store): State<Store>, Path(id): Path<i64>) -> Result<Json<Plan>, AppError> {
    let row = match store {
        Store::Memory(db) => db
            .lock()
            .map_err(|_| AppError::Internal)?
            .plans
            .get(&id)
            .cloned(),
        Store::Postgres(db) => {
            sqlx::query_as::<_, Plan>(
                "SELECT id, topic, language, status, plan FROM creator_plans WHERE id = $1",
            )
            .bind(id)
            .fetch_optional(&db)
            .await?
        }
    };
    row.map(Json).ok_or(AppError::NotFound)
}

async fn update(
    State(store): State<Store>,
    Path(id): Path<i64>,
    Json(input): Json<Input>,
) -> Result<Json<Plan>, AppError> {
    let (topic, language, plan) = validate(input)?;
    let row = match store {
        Store::Memory(db) => {
            let mut db = db.lock().map_err(|_| AppError::Internal)?;
            check_unique(&db, &plan, Some(id))?;
            Some(db.modify(|local| {
                let r = local.plans.get_mut(&id).ok_or(AppError::NotFound)?;
                r.topic = topic; r.language = language; r.plan = plan;
                Ok(r.clone())
            })?)
        }
        Store::Postgres(db) => sqlx::query_as::<_, Plan>("UPDATE creator_plans SET topic=$2, language=$3, plan=$4 WHERE id=$1 RETURNING id, topic, language, status, plan").bind(id).bind(topic).bind(language).bind(plan).fetch_optional(&db).await?,
    };
    row.map(Json).ok_or(AppError::NotFound)
}

async fn remove(State(store): State<Store>, Path(id): Path<i64>) -> Result<StatusCode, AppError> {
    let deleted = match store {
        Store::Memory(db) => db.lock().map_err(|_| AppError::Internal)?.modify(|local| {
            local
                .plans
                .remove(&id)
                .map(|_| true)
                .ok_or(AppError::NotFound)
        })?,
        Store::Postgres(db) => {
            sqlx::query("DELETE FROM creator_plans WHERE id=$1")
                .bind(id)
                .execute(&db)
                .await?
                .rows_affected()
                == 1
        }
    };
    if deleted {
        Ok(StatusCode::NO_CONTENT)
    } else {
        Err(AppError::NotFound)
    }
}

async fn local_headers(req: Request, next: Next) -> Response {
    let host = req
        .headers()
        .get(header::HOST)
        .and_then(|v| v.to_str().ok())
        .and_then(|raw| raw.parse::<axum::http::uri::Authority>().ok());
    if !host
        .as_ref()
        .is_some_and(|h| matches!(h.host(), "localhost" | "127.0.0.1"))
    {
        return StatusCode::FORBIDDEN.into_response();
    }
    if let Some(origin) = req.headers().get(header::ORIGIN) {
        let same = origin
            .to_str()
            .ok()
            .and_then(|o| o.strip_prefix("http://"))
            .zip(host.as_ref())
            .is_some_and(|(o, h)| {
                o == h.as_str() || h.port().is_none() && o == format!("{}:80", h.host())
            });
        if !same {
            return StatusCode::FORBIDDEN.into_response();
        }
    }
    let is_api = req.uri().path().starts_with("/api/");
    let is_voice = req.uri().path() == "/voice-studio";
    let audio_library = is_voice || req.uri().path() == "/";
    let mut res = next.run(req).await;
    let headers = res.headers_mut();
    if is_api {
        headers.insert(header::CACHE_CONTROL, HeaderValue::from_static("no-store"));
    }
    if audio_library {
        headers.insert(header::CONTENT_SECURITY_POLICY, HeaderValue::from_static("default-src 'self'; media-src 'self' blob:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"));
        headers.insert(
            "permissions-policy",
            HeaderValue::from_static(if is_voice {
                "microphone=(self), camera=()"
            } else {
                "microphone=(), camera=()"
            }),
        );
    } else {
        headers.insert(header::CONTENT_SECURITY_POLICY, HeaderValue::from_static("default-src 'self'; media-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"));
    }
    headers.insert(
        header::X_CONTENT_TYPE_OPTIONS,
        HeaderValue::from_static("nosniff"),
    );
    res
}

fn asset(content_type: &'static str, body: impl IntoResponse) -> impl IntoResponse {
    (
        [
            (header::CONTENT_TYPE, content_type),
            (header::CACHE_CONTROL, "no-store"),
        ],
        body,
    )
}

#[derive(Deserialize)]
struct GoalQuery {
    language: Option<String>,
    topic: Option<String>,
}
async fn goal_options(
    Path(section): Path<String>,
    axum::extract::Query(q): axum::extract::Query<GoalQuery>,
) -> Result<Json<Value>, AppError> {
    if section == "standalone" {
        let language = q.language.as_deref().unwrap_or("en");
        let topic = q.topic.as_deref().unwrap_or("").trim();
        if !matches!(language, "en" | "id")
            || !(3..=160).contains(&topic.chars().count())
            || topic.chars().any(char::is_control)
        {
            return Err(AppError::Invalid);
        }
        return Ok(Json(
            json!({"section":null,"language":language,"variants":goals::variants(None,topic,language),"objective_source":null}),
        ));
    }
    let r = syllabi::section(&section).ok_or(AppError::NotFound)?;
    let language = q
        .language
        .as_deref()
        .or_else(|| r["syllabus_language"].as_str())
        .unwrap_or("en");
    if !matches!(language, "en" | "id") {
        return Err(AppError::Invalid);
    }
    Ok(Json(goals::options(&r, language)))
}
#[cfg(test)]
fn app(store: Store) -> Router {
    app_with_voice(store, voice_storage::Database(None))
}
fn app_with_voice(store: Store, voice: voice_storage::Database) -> Router {
    Router::new()
        .route(
            "/",
            get(|| async {
                asset(
                    "text/html; charset=utf-8",
                    include_str!("../web/index.html")
                        .replace("<!-- BOOK_CHAPTER_OPTIONS -->", &catalog::options_html()),
                )
            }),
        )
        .route(
            "/app.js",
            get(|| async {
                asset(
                    "text/javascript; charset=utf-8",
                    include_str!("../web/app.js"),
                )
            }),
        )
        .route(
            "/app.css",
            get(|| async { asset("text/css; charset=utf-8", include_str!("../web/app.css")) }),
        )
        .route(
            "/tailwind.css",
            get(|| async {
                asset(
                    "text/css; charset=utf-8",
                    include_str!("../web/tailwind.css"),
                )
            }),
        )
        .route(
            "/health",
            get(|| async {
                Json(json!({"status":"ok","service":"physics-ecosystem","mode":"local_demo"}))
            }),
        )
        .route(
            "/api/catalog",
            get(|| async {
                Json(json!({
                    "publication_target": catalog::target(),
                    "chapters": catalog::index()
                }))
            }),
        )
        .route(
            "/voice-studio",
            get(|| async {
                asset(
                    "text/html; charset=utf-8",
                    include_str!("../web/voice.html"),
                )
            }),
        )
        .route(
            "/voice-library.js",
            get(|| async {
                asset(
                    "text/javascript; charset=utf-8",
                    include_str!("../web/voice-library.js"),
                )
            }),
        )
        .route(
            "/voice.js",
            get(|| async {
                asset(
                    "text/javascript; charset=utf-8",
                    include_str!("../web/voice.js"),
                )
            }),
        )
        .route(
            "/voice.css",
            get(|| async { asset("text/css; charset=utf-8", include_str!("../web/voice.css")) }),
        )
        .route(
            "/syllabus.js",
            get(|| async {
                asset(
                    "text/javascript; charset=utf-8",
                    include_str!("../web/syllabus.js"),
                )
            }),
        )
        .route(
            "/syllabus.css",
            get(|| async {
                asset(
                    "text/css; charset=utf-8",
                    include_str!("../web/syllabus.css"),
                )
            }),
        )
        .route(
            "/syllabus-map.md",
            get(|| async {
                asset(
                    "text/markdown; charset=utf-8",
                    include_str!("../docs/SYLLABUS-MAP.md"),
                )
            }),
        )
        .route(
            "/learning-depth.md",
            get(|| async {
                asset(
                    "text/markdown; charset=utf-8",
                    include_str!("../docs/LEARNING-DEPTH.md"),
                )
            }),
        )
        .route(
            "/api/learning-depth",
            get(|| async { Json(learning::profiles()) }),
        )
        .route("/api/goal-options/{section}", get(goal_options))
        .route("/api/syllabi", get(|| async { Json(syllabi::index()) }))
        .route("/api/vidiq/balance", axum::routing::post(vidiq::check))
        .route(
            "/api/plans/import-preview",
            axum::routing::post(preview_import),
        )
        .route(
            "/api/source/preview",
            axum::routing::post(source::extract).layer(DefaultBodyLimit::max(10 * 1024 * 1024)),
        )
        .route(
            "/api/plans/{id}/video",
            get(video::status).post(video::start),
        )
        .route(
            "/api/plans/{id}/video/publish",
            axum::routing::post(video::publish),
        )
        .route("/api/plans/{id}/video/assets/{file}", get(video::asset))
        .route("/api/plans", get(list).post(create))
        .route("/api/plans/{id}", get(read).put(update).delete(remove))
        .route("/api/voice/takes", get(voice_storage::list))
        .route(
            "/api/voice/takes",
            axum::routing::post(voice_storage::save).layer(DefaultBodyLimit::max(8 * 1024 * 1024)),
        )
        .route(
            "/api/voice/takes/{id}",
            get(voice_storage::audio)
                .patch(voice_storage::update)
                .delete(voice_storage::delete),
        )
        .layer(DefaultBodyLimit::max(128 * 1024))
        .layer(axum::Extension(voice))
        .layer(middleware::from_fn(local_headers))
        .with_state(store)
}

#[tokio::main]
async fn main() -> Result<(), &'static str> {
    let store = match std::env::var("DATABASE_URL") {
        Ok(url) => {
            let pg = PgPoolOptions::new()
                .max_connections(5)
                .connect(&url)
                .await
                .map_err(|_| "PostgreSQL connection failed; verify DATABASE_URL locally.")?;
            sqlx::migrate!()
                .run(&pg)
                .await
                .map_err(|_| "PostgreSQL migration failed.")?;
            Store::Postgres(pg)
        }
        Err(std::env::VarError::NotPresent) => {
            if let Some(path) = std::env::var_os("CREATOR_LOCAL_DRAFTS") {
                let db = Local::load(FilePath::new(&path))
                    .map_err(|_| "Unable to open local draft file.")?;
                Store::Memory(Arc::new(Mutex::new(db)))
            } else {
                Store::default()
            }
        }
        Err(_) => return Err("DATABASE_URL is not valid UTF-8."),
    };
    let port = std::env::var("PORT")
        .unwrap_or_else(|_| "8080".into())
        .parse::<u16>()
        .map_err(|_| "PORT must be numeric.")?;
    let listener = tokio::net::TcpListener::bind(("127.0.0.1", port))
        .await
        .map_err(|_| "Unable to bind loopback.")?;
    println!(
        "Physics Ecosystem: http://{}",
        listener
            .local_addr()
            .map_err(|_| "Unable to read bind address.")?
    );
    axum::serve(
        listener,
        app_with_voice(store, voice_storage::connect().await?),
    )
    .await
    .map_err(|_| "HTTP server stopped.")
}

#[cfg(test)]
mod tests {
    use super::*;
    use axum::body::{Body, to_bytes};
    use tower::ServiceExt;

    async fn call(app: &Router, method: &str, path: &str, body: &str) -> Response {
        app.clone()
            .oneshot(
                Request::builder()
                    .method(method)
                    .uri(path)
                    .header("host", "127.0.0.1:8080")
                    .header("content-type", "application/json")
                    .body(Body::from(body.to_owned()))
                    .unwrap(),
            )
            .await
            .unwrap()
    }
    async fn data(r: Response) -> Value {
        serde_json::from_slice(&to_bytes(r.into_body(), 200_000).await.unwrap()).unwrap()
    }
    async fn crud(store: Store) {
        let r = app(store);
        assert_eq!(call(&r, "GET", "/", "").await.status(), 200);
        let created = call(
            &r,
            "POST",
            "/api/plans",
            r#"{"topic":"   Periode bandul  ","language":"id"}"#,
        )
        .await;
        assert_eq!(created.status(), 201);
        let a = data(created).await;
        let id = a["id"].as_i64().unwrap();
        assert_eq!(a["topic"], "Periode bandul");
        assert_eq!(a["status"], "draft");
        assert_eq!(a["plan"]["mode"], "demo_rules");
        let path = format!("/api/plans/{id}");
        assert_eq!(
            data(call(&r, "GET", &path, "").await).await["language"],
            "id"
        );
        assert_eq!(
            data(
                call(
                    &r,
                    "PUT",
                    &path,
                    r#"{"topic":"Kinematics","language":"en"}"#
                )
                .await
            )
            .await["language"],
            "en"
        );
        assert!(
            data(call(&r, "GET", "/api/plans", "").await)
                .await
                .as_array()
                .unwrap()
                .iter()
                .any(|x| x["id"] == id)
        );
        assert_eq!(call(&r, "DELETE", &path, "").await.status(), 204);
        assert_eq!(call(&r, "GET", &path, "").await.status(), 404);
    }
    #[tokio::test]
    async fn preserves_legacy_draft_on_local_disk() {
        let now = std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_nanos();
        let path =
            std::env::temp_dir().join(format!("creator-demo-{}-{now}.json", std::process::id()));
        let old = json!([{"id": 42, "topic": "Old draft", "language": "en", "status": "draft",
            "plan": {"schema_version": 2, "brief": {"duration_seconds": 180}}}]);
        fs::write(&path, old.to_string()).unwrap();
        let r = app(Store::Memory(Arc::new(Mutex::new(
            Local::load(&path).unwrap(),
        ))));
        assert_eq!(data(call(&r, "GET", "/api/plans", "").await).await, old);
        let x = call(
            &r,
            "POST",
            "/api/plans",
            r#"{"topic":"New draft","language":"id"}"#,
        )
        .await;
        assert_eq!(data(x).await["id"], 43);
        assert_eq!(
            Local::load(&path).unwrap().plans[&42].plan["brief"]["duration_seconds"],
            180
        );
        assert_eq!(call(&r, "DELETE", "/api/plans/43", "").await.status(), 204);
        assert_eq!(Local::load(&path).unwrap().plans.len(), 1);
        fs::remove_file(&path).unwrap();
    }

    async fn narration_dedup(store: Store) {
        let r = app(store);
        let mut input = json!({"topic":"Sample motion","language":"en","brief":{
            "syllabus_section_id":"ib-dp-phy-2025-01-1","depth":"intermediate","bloom":"analyze"
        }});
        let payload = input.to_string();
        let (a, b) = tokio::join!(
            call(&r, "POST", "/api/plans", &payload),
            call(&r, "POST", "/api/plans", &payload)
        );
        let (created, conflict) = if a.status() == 201 { (a, b) } else { (b, a) };
        assert_eq!(created.status(), 201);
        assert_eq!(conflict.status(), 409);
        assert_eq!(data(conflict).await["code"], "duplicate_draft");
        let row = data(created).await;
        let id = row["id"].as_i64().unwrap();
        assert_eq!(
            row["plan"]["references"]["official"],
            "https://ibo.org/programmes/diploma-programme/curriculum/sciences/physics/"
        );
        assert_eq!(row["plan"]["worksheet"]["kind"], "worked_example");
        let path = format!("/api/plans/{id}");
        input["brief"]["objective"] = json!("Analyse a velocity graph.");
        input["brief"]["narration"]["main"] = json!("Revised narration with natural pauses.");
        input["brief"]["worksheet"] =
            json!({"questions":["Q1","Q2","Q3"],"answers":["A1","A2","A3"]});
        let edited = call(&r, "PUT", &path, &input.to_string()).await;
        assert_eq!(edited.status(), 200);
        let doc = data(edited).await;
        assert_eq!(
            doc["plan"]["narration_draft"]["learning_goal"],
            "Analyse a velocity graph."
        );
        assert_eq!(
            doc["plan"]["narration_draft"]["main"],
            "Revised narration with natural pauses."
        );
        assert_eq!(doc["plan"]["worksheet"]["answer_key"][0], "A1");
        input["brief"]["bloom"] = json!("create");
        assert_eq!(
            call(&r, "PUT", &path, &input.to_string()).await.status(),
            400
        );
        assert_eq!(call(&r, "DELETE", &path, "").await.status(), 204);
        input["brief"]["bloom"] = json!("analyze");
        let created = data(call(&r, "POST", "/api/plans", &input.to_string()).await).await;
        assert!(created["id"].is_i64());
        assert_eq!(
            call(&r, "DELETE", &format!("/api/plans/{}", created["id"]), "")
                .await
                .status(),
            204
        );
    }
    #[tokio::test]
    async fn narration_crud_and_duplicate_race() {
        narration_dedup(Store::default()).await;
    }
    #[tokio::test]
    async fn versioned_preview_rebuilds_without_creating_or_using_ids() {
        let r = app(Store::default());
        let mut payload = json!({"format":"physics-ecosystem-draft","version":1,"draft":{
            "id":999,"topic":"Import circuit plan","language":"id","status":"published",
            "plan":{"publishing_enabled":true},
            "brief":{"syllabus_section_id":"id-tka-fisika-06-5","depth":"intermediate","bloom":"apply","command":"Hitung","narration":{"main":"Narasi revisi."},
            "worksheet":{"questions":["Soal 1","Soal 2","Soal 3"],"answers":["Jawaban 1","Jawaban 2","Jawaban 3"]}}
        }});
        let response = call(
            &r,
            "POST",
            "/api/plans/import-preview",
            &payload.to_string(),
        )
        .await;
        assert_eq!(response.status(), 200);
        let d = data(response).await;
        assert!(d.get("id").is_none());
        assert_eq!(d["plan"]["narration_draft"]["main"], "Narasi revisi.");
        assert_eq!(d["plan"]["worksheet"]["answer_key"][0], "Jawaban 1");
        assert_eq!(d["plan"]["publication_target"]["publishing_enabled"], false);
        assert_eq!(
            data(call(&r, "GET", "/api/plans", "").await).await,
            json!([])
        );
        payload["version"] = json!(2);
        assert_eq!(
            call(
                &r,
                "POST",
                "/api/plans/import-preview",
                &payload.to_string()
            )
            .await
            .status(),
            400
        );
        assert_eq!(
            call(&r, "POST", "/api/vidiq/balance", "").await.status(),
            403
        );
    }
    #[tokio::test]
    async fn two_supporting_bloom_processes_preserve_the_primary_goal() {
        let app = app(Store::default());
        let mut body = json!({"topic":"Temperature and particles","language":"en","brief":{
            "syllabus_section_id":"cam-0625-26-28-02-1","depth":"intermediate","bloom":"apply","command":"Calculate",
            "supporting_goals":[{"depth":"intermediate","bloom":"analyze","command":"Deduce"},{"depth":"basic","bloom":"understand","command":"Describe"}]
        }});
        let response = call(&app, "POST", "/api/plans", &body.to_string()).await;
        assert_eq!(response.status(), 201);
        let p = data(response).await;
        assert!(
            p["plan"]["narration_draft"]["learning_goal"]
                .as_str()
                .unwrap()
                .contains("Kelvin temperature")
        );
        assert_eq!(
            p["plan"]["narration_draft"]["bloom_path"][0]["bloom"],
            "understand"
        );
        assert_eq!(
            p["plan"]["narration_draft"]["bloom_path"][1]["role"],
            "Primary"
        );
        assert_eq!(
            p["plan"]["narration_draft"]["bloom_path"][2]["bloom"],
            "analyze"
        );
        assert_eq!(
            p["plan"]["worksheet"]["supporting_tasks"]
                .as_array()
                .unwrap()
                .len(),
            2
        );
        assert_eq!(
            p["plan"]["outline"][2]["supporting_tasks"],
            p["plan"]["worksheet"]["supporting_tasks"]
        );
        body["brief"]["supporting_goals"][0]["bloom"] = json!("apply");
        assert_eq!(
            call(&app, "POST", "/api/plans", &body.to_string())
                .await
                .status(),
            400
        );
        let r = data(
            call(
                &app,
                "GET",
                "/api/goal-options/standalone?language=en&topic=A%20moving%20cart",
                "",
            )
            .await,
        )
        .await;
        assert_eq!(r["variants"].as_array().unwrap().len(), 12);
    }
    #[tokio::test]
    async fn dashboard_and_crud() {
        crud(Store::default()).await;
    }
    #[tokio::test]
    async fn rejects_invalid_body_and_cross_origin() {
        let app = app(Store::default());
        assert_eq!(
            call(
                &app,
                "POST",
                "/api/plans",
                r#"{"topic":"  ","language":"en"}"#
            )
            .await
            .status(),
            400
        );
        assert_eq!(
            call(
                &app,
                "POST",
                "/api/plans",
                r#"{"topic":"Vectors","language":"es"}"#
            )
            .await
            .status(),
            400
        );
        let r = app
            .clone()
            .oneshot(
                Request::builder()
                    .uri("/api/plans")
                    .header("host", "hostile.example")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(r.status(), 403);
        let r = app
            .oneshot(
                Request::builder()
                    .uri("/api/plans")
                    .header("host", "localhost:8080")
                    .header("origin", "http://localhost:3000")
                    .body(Body::empty())
                    .unwrap(),
            )
            .await
            .unwrap();
        assert_eq!(r.status(), 403);
    }
    #[tokio::test]
    #[ignore = "Requires dedicated TEST_DATABASE_URL; run only on a disposable database."]
    async fn postgres_crud() {
        let url = std::env::var("TEST_DATABASE_URL").expect("TEST_DATABASE_URL");
        let pg = PgPool::connect(&url).await.unwrap();
        sqlx::migrate!().run(&pg).await.unwrap();
        crud(Store::Postgres(pg.clone())).await;
        narration_dedup(Store::Postgres(pg)).await;
    }
}
