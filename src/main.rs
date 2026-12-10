mod catalog;
mod pipeline;
mod syllabi;
mod workflow;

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
    sync::{Arc, Mutex},
};

#[derive(Clone, Debug, Serialize, sqlx::FromRow)]
struct Plan {
    id: i64,
    topic: String,
    language: String,
    status: String,
    plan: Value,
}

#[derive(Default)]
struct Local {
    next: i64,
    plans: BTreeMap<i64, Plan>,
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
            Self::Full => (StatusCode::CONFLICT, "Demo is full. Delete an older draft."),
        };
        (code, Json(json!({ "error": error }))).into_response()
    }
}
impl From<sqlx::Error> for AppError {
    fn from(_: sqlx::Error) -> Self {
        Self::Internal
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
    let plan = pipeline::run(&topic, &input.language, brief);
    Ok((topic, input.language, plan))
}

async fn list(State(store): State<Store>) -> Result<Json<Vec<Plan>>, AppError> {
    let plans = match store {
        Store::Memory(db) => db.lock().map_err(|_| AppError::Internal)?.plans.values().rev().take(100).cloned().collect(),
        Store::Postgres(db) => sqlx::query_as::<_, Plan>("SELECT id, topic, language, status, plan FROM creator_plans ORDER BY id DESC LIMIT 100").fetch_all(&db).await?,
    };
    Ok(Json(plans))
}

async fn create(
    State(store): State<Store>,
    Json(input): Json<Input>,
) -> Result<(StatusCode, Json<Plan>), AppError> {
    let (topic, language, plan) = validate(input)?;
    let record = match store {
        Store::Memory(db) => {
            let mut db = db.lock().map_err(|_| AppError::Internal)?;
            if db.plans.len() >= 100 { return Err(AppError::Full); }
            db.next += 1;
            let r = Plan { id: db.next, topic, language, plan, status: "draft".into() };
            db.plans.insert(r.id, r.clone());
            r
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
            let r = db.plans.get_mut(&id).ok_or(AppError::NotFound)?;
            r.topic = topic; r.language = language; r.plan = plan;
            Some(r.clone())
        }
        Store::Postgres(db) => sqlx::query_as::<_, Plan>("UPDATE creator_plans SET topic=$2, language=$3, plan=$4 WHERE id=$1 RETURNING id, topic, language, status, plan").bind(id).bind(topic).bind(language).bind(plan).fetch_optional(&db).await?,
    };
    row.map(Json).ok_or(AppError::NotFound)
}

async fn remove(State(store): State<Store>, Path(id): Path<i64>) -> Result<StatusCode, AppError> {
    let deleted = match store {
        Store::Memory(db) => db
            .lock()
            .map_err(|_| AppError::Internal)?
            .plans
            .remove(&id)
            .is_some(),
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
    let mut res = next.run(req).await;
    let headers = res.headers_mut();
    if is_api {
        headers.insert(header::CACHE_CONTROL, HeaderValue::from_static("no-store"));
    }
    headers.insert(header::CONTENT_SECURITY_POLICY, HeaderValue::from_static("default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"));
    headers.insert(
        header::X_CONTENT_TYPE_OPTIONS,
        HeaderValue::from_static("nosniff"),
    );
    res
}

fn asset(content_type: &'static str, body: &'static str) -> impl IntoResponse {
    ([(header::CONTENT_TYPE, content_type)], body)
}

fn app(store: Store) -> Router {
    Router::new()
        .route(
            "/",
            get(|| async {
                asset(
                    "text/html; charset=utf-8",
                    include_str!("../web/index.html"),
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
        .route("/api/catalog", get(|| async { Json(json!({
            "publication_target": catalog::target(),
            "chapters": [{
                "id": catalog::CHAPTER_ID,
                "en": catalog::chapter(catalog::CHAPTER_ID, "en").expect("known chapter"),
                "id_locale": catalog::chapter(catalog::CHAPTER_ID, "id").expect("known chapter")
            }]
        })) }))
        .route("/syllabus.js", get(|| async { asset("text/javascript; charset=utf-8", include_str!("../web/syllabus.js")) }))
        .route("/syllabus.css", get(|| async { asset("text/css; charset=utf-8", include_str!("../web/syllabus.css")) }))
        .route("/api/syllabi", get(|| async { Json(syllabi::index()) }))
        .route("/api/plans", get(list).post(create))
        .route("/api/plans/{id}", get(read).put(update).delete(remove))
        .layer(DefaultBodyLimit::max(4096))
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
        Err(std::env::VarError::NotPresent) => Store::default(),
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
    axum::serve(listener, app(store))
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
        crud(Store::Postgres(pg)).await;
    }
}
