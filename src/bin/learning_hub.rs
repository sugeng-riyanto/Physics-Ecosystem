use axum::{
    Json, Router,
    extract::{DefaultBodyLimit, Path, Request, State},
    http::{HeaderMap, HeaderValue, StatusCode, header},
    middleware::{self, Next},
    response::{IntoResponse, Response},
    routing::{get, post},
};
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};
use sqlx::PgPool;

const PORT: u16 = 18084;
static MARK_SCHEME: std::sync::OnceLock<String> = std::sync::OnceLock::new();
const COOKIE: &str = "physics_hub_session";
type DbResult<T> = Result<T, StatusCode>;
#[derive(sqlx::FromRow, Serialize)]
struct User {
    id: i64,
    name: String,
    role: String,
}
#[derive(sqlx::FromRow, Serialize)]
struct Row {
    class_id: i64,
    class_name: String,
    student_id: i64,
    student_name: String,
    activity: String,
    evidence: String,
    outcome: String,
    feedback: String,
    score: Option<i16>,
    updated_at: Option<String>,
}
const ROSTER: &str = "SELECT c.id class_id,c.label class_name,e.student_id,u.name student_name,
 coalesce(p.activity,'not_started') activity,coalesce(p.evidence,'') evidence,
 coalesce(p.outcome,'pending') outcome,coalesce(p.feedback,'') feedback,p.score,
 to_char(p.updated_at AT TIME ZONE 'UTC','YYYY-MM-DD HH24:MI') updated_at
 FROM hub_enrollment e
 JOIN hub_class c ON c.id=e.class_id
 JOIN hub_user u ON u.id=e.student_id
 LEFT JOIN hub_progress p ON p.class_id=e.class_id AND p.student_id=e.student_id
 WHERE (($2='teacher' AND c.teacher_id=$1) OR ($2='student' AND e.student_id=$1)) AND u.role='student'
 ORDER BY c.id,u.id";

fn internal(_: sqlx::Error) -> StatusCode {
    StatusCode::INTERNAL_SERVER_ERROR
}
fn token(h: &HeaderMap) -> Option<&str> {
    h.get(header::COOKIE)?
        .to_str()
        .ok()?
        .split(';')
        .find_map(|s| {
            let (k, v) = s.trim().split_once('=')?;
            (k == COOKIE && v.len() == 36 && v.bytes().all(|b| b.is_ascii_hexdigit() || b == b'-'))
                .then_some(v)
        })
}
async fn session(pool: &PgPool, h: &HeaderMap) -> DbResult<User> {
    let t = token(h).ok_or(StatusCode::UNAUTHORIZED)?;
    sqlx::query_as("SELECT u.id,u.name,u.role FROM hub_session s JOIN hub_user u ON u.id=s.user_id WHERE s.token::text=$1 AND s.expires_at>now()")
        .bind(t).fetch_optional(pool).await.map_err(internal)?.ok_or(StatusCode::UNAUTHORIZED)
}
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Persona {
    persona: String,
}
async fn login(
    State(pool): State<PgPool>,
    h: HeaderMap,
    Json(body): Json<Persona>,
) -> DbResult<Response> {
    let id = match body.persona.as_str() {
        "teacher-a" => 10_i64,
        "teacher-b" => 20,
        "student-a1" => 100,
        "student-a2" => 101,
        "student-b1" => 200,
        _ => return Err(StatusCode::BAD_REQUEST),
    };
    if let Some(t) = token(&h) {
        sqlx::query("DELETE FROM hub_session WHERE token::text=$1")
            .bind(t)
            .execute(&pool)
            .await
            .map_err(internal)?;
    }
    sqlx::query("DELETE FROM hub_session WHERE expires_at<=now()")
        .execute(&pool)
        .await
        .map_err(internal)?;
    let t: String =
        sqlx::query_scalar("INSERT INTO hub_session(user_id) VALUES($1) RETURNING token::text")
            .bind(id)
            .fetch_one(&pool)
            .await
            .map_err(internal)?;
    let cookie = format!("{COOKIE}={t}; Path=/; HttpOnly; SameSite=Strict; Max-Age=7200");
    Ok(([(header::SET_COOKIE, cookie)], StatusCode::NO_CONTENT).into_response())
}
async fn logout(State(pool): State<PgPool>, h: HeaderMap) -> DbResult<Response> {
    if let Some(t) = token(&h) {
        sqlx::query("DELETE FROM hub_session WHERE token::text=$1")
            .bind(t)
            .execute(&pool)
            .await
            .map_err(internal)?;
    }
    Ok((
        [(
            header::SET_COOKIE,
            "physics_hub_session=; Path=/; HttpOnly; SameSite=Strict; Max-Age=0",
        )],
        StatusCode::NO_CONTENT,
    )
        .into_response())
}
async fn workspace(State(pool): State<PgPool>, h: HeaderMap) -> DbResult<Json<Value>> {
    let u = session(&pool, &h).await?;
    let rows = sqlx::query_as::<_, Row>(ROSTER)
        .bind(u.id)
        .bind(&u.role)
        .fetch_all(&pool)
        .await
        .map_err(internal)?;
    Ok(Json(json!({"user":u,"rows":rows})))
}
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct CheckIn {
    activity: String,
    evidence: String,
}
async fn check_in(
    State(pool): State<PgPool>,
    Path(class): Path<i64>,
    h: HeaderMap,
    Json(b): Json<CheckIn>,
) -> DbResult<StatusCode> {
    let actor = session(&pool, &h).await?;
    if actor.role != "student" {
        return Err(StatusCode::FORBIDDEN);
    }
    let evidence = b.evidence.trim();
    if !matches!(b.activity.as_str(), "studied" | "practised")
        || evidence.chars().count() > 600
        || (b.activity == "practised" && evidence.is_empty())
    {
        return Err(StatusCode::BAD_REQUEST);
    }
    let q=sqlx::query("INSERT INTO hub_progress(class_id,student_id,activity,evidence)
     SELECT class_id,student_id,$3,$4 FROM hub_enrollment WHERE class_id=$1 AND student_id=$2
     ON CONFLICT(class_id,student_id) DO UPDATE SET activity=EXCLUDED.activity,evidence=EXCLUDED.evidence,
     outcome=CASE WHEN (hub_progress.activity,hub_progress.evidence) IS DISTINCT FROM (EXCLUDED.activity,EXCLUDED.evidence) THEN 'pending' ELSE hub_progress.outcome END,
     score=CASE WHEN (hub_progress.activity,hub_progress.evidence) IS DISTINCT FROM (EXCLUDED.activity,EXCLUDED.evidence) THEN NULL ELSE hub_progress.score END,
     feedback=CASE WHEN (hub_progress.activity,hub_progress.evidence) IS DISTINCT FROM (EXCLUDED.activity,EXCLUDED.evidence) THEN '' ELSE hub_progress.feedback END,updated_at=now()")
      .bind(class).bind(actor.id).bind(b.activity).bind(evidence).execute(&pool).await.map_err(internal)?;
    if q.rows_affected() != 1 {
        return Err(StatusCode::NOT_FOUND);
    }
    Ok(StatusCode::NO_CONTENT)
}
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Review {
    outcome: String,
    feedback: String,
    score: Option<i16>,
}
async fn review(
    State(pool): State<PgPool>,
    Path((class, student)): Path<(i64, i64)>,
    h: HeaderMap,
    Json(b): Json<Review>,
) -> DbResult<StatusCode> {
    let actor = session(&pool, &h).await?;
    if actor.role != "teacher" {
        return Err(StatusCode::FORBIDDEN);
    }
    let feedback = b.feedback.trim();
    if !matches!(b.outcome.as_str(), "pending" | "revisit" | "mastered")
        || feedback.chars().count() > 600
        || b.score.is_some_and(|x| !(0..=27).contains(&x))
    {
        return Err(StatusCode::BAD_REQUEST);
    }
    let q=sqlx::query("INSERT INTO hub_progress(class_id,student_id,outcome,feedback,score)
     SELECT e.class_id,e.student_id,$4,$5,$6 FROM hub_enrollment e
     JOIN hub_class c ON c.id=e.class_id JOIN hub_user u ON u.id=e.student_id AND u.role='student'
     WHERE e.class_id=$1 AND e.student_id=$2 AND c.teacher_id=$3
     ON CONFLICT(class_id,student_id) DO UPDATE SET outcome=EXCLUDED.outcome,feedback=EXCLUDED.feedback,score=EXCLUDED.score,updated_at=now()")
        .bind(class).bind(student).bind(actor.id).bind(b.outcome).bind(feedback).bind(b.score)
        .execute(&pool).await.map_err(internal)?;
    if q.rows_affected() != 1 {
        return Err(StatusCode::NOT_FOUND);
    }
    Ok(StatusCode::NO_CONTENT)
}
async fn mark_scheme(State(pool): State<PgPool>, h: HeaderMap) -> DbResult<Response> {
    if session(&pool, &h).await?.role != "teacher" {
        return Err(StatusCode::FORBIDDEN);
    }
    let key = MARK_SCHEME.get().ok_or(StatusCode::NOT_FOUND)?;
    Ok((
        [(header::CONTENT_TYPE, "text/html; charset=utf-8")],
        key.clone(),
    )
        .into_response())
}
fn page(m: &'static str, txt: &'static str) -> Response {
    ([(header::CONTENT_TYPE, m)], txt).into_response()
}
async fn worksheet_asset(Path((slug, fmt)): Path<(String, String)>) -> Response {
    let (mime, bytes): (&str, &[u8]) = include!("learning_assets.inc");
    let mut response = ([(header::CONTENT_TYPE, mime)], bytes).into_response();
    if matches!(fmt.as_str(), "pdf" | "docx" | "epub") {
        let value = format!("attachment; filename={slug}-worksheet.{fmt}");
        response.headers_mut().insert(
            header::CONTENT_DISPOSITION,
            HeaderValue::from_str(&value).expect("static worksheet filename"),
        );
    }
    response
}
async fn guard(req: Request, next: Next) -> Response {
    let headers = req.headers();
    let host = headers
        .get(header::HOST)
        .and_then(|x| x.to_str().ok())
        .unwrap_or("");
    if !matches!(host, "127.0.0.1:18084" | "localhost:18084") {
        return StatusCode::FORBIDDEN.into_response();
    }
    if !matches!(
        *req.method(),
        axum::http::Method::GET | axum::http::Method::HEAD
    ) {
        let local = headers
            .get(header::ORIGIN)
            .and_then(|v| v.to_str().ok())
            .is_some_and(|s| s.strip_prefix("http://") == Some(host));
        if !local || headers.get("X-Physics-Hub").and_then(|v| v.to_str().ok()) != Some("1") {
            return StatusCode::FORBIDDEN.into_response();
        }
    }
    let mut r = next.run(req).await;
    let h = r.headers_mut();
    for (k, v) in [
        ("x-content-type-options", "nosniff"),
        ("cache-control", "no-store"),
        ("referrer-policy", "no-referrer"),
        (
            "content-security-policy",
            "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-src https://www.youtube-nocookie.com; base-uri 'none'; frame-ancestors 'none'; form-action 'self'",
        ),
    ] {
        h.insert(k, HeaderValue::from_static(v));
    }
    r
}
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    if std::env::var("PHYSICS_HUB_DEMO").as_deref() != Ok("1") {
        return Err("Learning Hub is local-demo only.".into());
    }
    let url = std::env::var("PHYSICS_LEARNING_DB")?;
    if let Ok(path) = std::env::var("PHYSICS_HUB_TEACHER_KEY") {
        if std::fs::metadata(&path)?.len() > 100_000 {
            return Err("Teacher key exceeds local demo limit.".into());
        }
        MARK_SCHEME
            .set(std::fs::read_to_string(path)?)
            .map_err(|_| "Key already initialized")?;
    }
    let pool = sqlx::postgres::PgPoolOptions::new()
        .max_connections(5)
        .connect(&url)
        .await?;
    let name: String = sqlx::query_scalar("SELECT current_database()")
        .fetch_one(&pool)
        .await?;
    if name != "physics_learning_demo" {
        return Err("Use the dedicated Physics Learning demo database.".into());
    }
    sqlx::raw_sql(include_str!("../../learning/schema.sql"))
        .execute(&pool)
        .await?;
    let app = Router::new()
        .route(
            "/",
            get(|| async {
                page(
                    "text/html; charset=utf-8",
                    include_str!("../../web/learning/index.html"),
                )
            }),
        )
        .route(
            "/hub.css",
            get(|| async {
                page(
                    "text/css; charset=utf-8",
                    include_str!("../../web/learning/hub.css"),
                )
            }),
        )
        .route(
            "/hub.js",
            get(|| async {
                page(
                    "application/javascript; charset=utf-8",
                    include_str!("../../web/learning/hub.js"),
                )
            }),
        )
        .route(
            "/worksheets/momentum",
            get(|| async {
                page(
                    "text/html; charset=utf-8",
                    include_str!("../../web/learning/worksheet.html"),
                )
            }),
        )
        .route(
            "/catalog.js",
            get(|| async {
                page(
                    "application/javascript; charset=utf-8",
                    include_str!("../../web/learning/catalog.js"),
                )
            }),
        )
        .route(
            "/worksheet.css",
            get(|| async {
                page(
                    "text/css; charset=utf-8",
                    include_str!("../../web/learning/worksheet.css"),
                )
            }),
        )
        .route(
            "/api/catalog/syllabi",
            get(|| async { page("application/json", include_str!("../../data/syllabi.json")) }),
        )
        .route(
            "/api/catalog/lessons",
            get(|| async {
                page(
                    "application/json",
                    include_str!("../../web/learning/lessons.json"),
                )
            }),
        )
        .route("/worksheets/{slug}/{fmt}", get(worksheet_asset))
        .route("/api/teacher/momentum-key", get(mark_scheme))
        .route("/api/workspace", get(workspace))
        .route("/api/demo/start", post(login))
        .route("/api/demo/end", post(logout))
        .route("/api/check-in/{class}", post(check_in))
        .route("/api/review/{class}/{student}", post(review))
        .route(
            "/health",
            get(|| async { Json(json!({"status":"ok","mode":"local-demo"})) }),
        )
        .layer(DefaultBodyLimit::max(8192))
        .layer(middleware::from_fn(guard))
        .with_state(pool);
    let listener = tokio::net::TcpListener::bind(("127.0.0.1", PORT)).await?;
    println!("Learning Hub local demo: http://127.0.0.1:{PORT}/");
    axum::serve(listener, app).await?;
    Ok(())
}
