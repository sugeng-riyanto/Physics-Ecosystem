use axum::{
    Extension, Json,
    body::Bytes,
    extract::{Path, Query},
    http::{HeaderMap, StatusCode, header},
    response::{IntoResponse, Response},
};
use serde::{Deserialize, Serialize};
use sqlx::{PgPool, postgres::PgPoolOptions};

#[derive(Clone)]
pub struct Database(pub Option<PgPool>);
const LIMIT: usize = 8 * 1024 * 1024;

pub async fn connect() -> Result<Database, &'static str> {
    let url = match std::env::var("VOICE_DATABASE_URL") {
        Ok(url) => url,
        Err(std::env::VarError::NotPresent) => return Ok(Database(None)),
        Err(_) => return Err("VOICE_DATABASE_URL is not valid UTF-8."),
    };
    let pool = PgPoolOptions::new()
        .max_connections(3)
        .connect(&url)
        .await
        .map_err(|_| "Voice PostgreSQL connection failed.")?;
    sqlx::migrate!("./voice_migrations")
        .run(&pool)
        .await
        .map_err(|_| "Voice database migration failed.")?;
    Ok(Database(Some(pool)))
}

#[derive(Serialize, sqlx::FromRow)]
pub struct Take {
    id: i64,
    language: String,
    style: String,
    elapsed: i32,
    created_at: i64,
    mime: String,
    title: String,
    profile: String,
}

#[derive(Deserialize)]
pub struct Sample {
    elapsed: i32,
    #[serde(flatten)]
    metadata: Metadata,
}

#[derive(Deserialize)]
pub struct Metadata {
    language: String,
    style: String,
    #[serde(default)]
    title: String,
    #[serde(default = "original")]
    profile: String,
}
fn original() -> String {
    "original".into()
}

fn validate(m: &Metadata) -> Result<&str, StatusCode> {
    let title = m.title.trim();
    if !matches!(m.language.as_str(), "en" | "id")
        || !matches!(m.style.as_str(), "casual" | "bright" | "pro" | "formal")
        || !(m.profile == "original" || (m.profile == "american" && m.language == "en"))
        || title.chars().count() > 100
        || title.chars().any(char::is_control)
    {
        return Err(StatusCode::BAD_REQUEST);
    }
    Ok(title)
}

fn allowed(headers: &HeaderMap) -> Result<(), StatusCode> {
    if headers.get("x-creator-voice").is_some_and(|v| v == "1") {
        Ok(())
    } else {
        Err(StatusCode::FORBIDDEN)
    }
}
type Error = StatusCode;
const FAILURE: Error = StatusCode::SERVICE_UNAVAILABLE;

pub async fn list(
    Extension(db): Extension<Database>,
    headers: HeaderMap,
) -> Result<Json<Vec<Take>>, Error> {
    allowed(&headers)?;
    let pool = db.0.ok_or(FAILURE)?;
    sqlx::query_as("SELECT id, language, style, elapsed, created_at, mime, title, profile FROM voice_takes ORDER BY id DESC LIMIT 100")
        .fetch_all(&pool).await.map(Json).map_err(|_| FAILURE)
}

fn media_type(header_type: &str, bytes: &[u8]) -> Option<&'static str> {
    match header_type.split(';').next()?.trim() {
        "audio/webm" if bytes.starts_with(&[0x1a, 0x45, 0xdf, 0xa3]) => Some("audio/webm"),
        "audio/ogg" if bytes.starts_with(b"OggS") => Some("audio/ogg"),
        "audio/mp4" if bytes.get(4..8) == Some(b"ftyp") => Some("audio/mp4"),
        "audio/wav" | "audio/x-wav" | "audio/wave"
            if bytes.starts_with(b"RIFF") && bytes.get(8..12) == Some(b"WAVE") =>
        {
            Some("audio/wav")
        }
        _ => None,
    }
}

pub async fn save(
    Extension(db): Extension<Database>,
    Query(s): Query<Sample>,
    headers: HeaderMap,
    bytes: Bytes,
) -> Result<(StatusCode, Json<Take>), Error> {
    allowed(&headers)?;
    let pool = db.0.ok_or(FAILURE)?;
    let mime = headers
        .get(header::CONTENT_TYPE)
        .and_then(|v| v.to_str().ok())
        .and_then(|t| media_type(t, &bytes))
        .ok_or(StatusCode::UNSUPPORTED_MEDIA_TYPE)?;
    let title = validate(&s.metadata)?;
    if !(0..=185).contains(&s.elapsed) || !(100..=LIMIT).contains(&bytes.len()) {
        return Err(StatusCode::BAD_REQUEST);
    }
    let mut tx = pool.begin().await.map_err(|_| FAILURE)?;
    sqlx::query("SELECT pg_advisory_xact_lock(728411901)")
        .execute(&mut *tx)
        .await
        .map_err(|_| FAILURE)?;
    let (count, used): (i64, i64) =
        sqlx::query_as("SELECT count(*), coalesce(sum(octet_length(audio)), 0) FROM voice_takes")
            .fetch_one(&mut *tx)
            .await
            .map_err(|_| FAILURE)?;
    if count >= 100 || used + bytes.len() as i64 > 160 * 1024 * 1024 {
        return Err(StatusCode::INSUFFICIENT_STORAGE);
    }
    let take = sqlx::query_as("INSERT INTO voice_takes (language, style, elapsed, mime, audio, title, profile) VALUES ($1,$2,$3,$4,$5,$6,$7) RETURNING id, language, style, elapsed, created_at, mime, title, profile")
        .bind(&s.metadata.language).bind(&s.metadata.style).bind(s.elapsed).bind(mime).bind(bytes.as_ref()).bind(title).bind(&s.metadata.profile)
        .fetch_one(&mut *tx).await.map_err(|_| FAILURE)?;
    tx.commit().await.map_err(|_| FAILURE)?;
    Ok((StatusCode::CREATED, Json(take)))
}

pub async fn update(
    Extension(db): Extension<Database>,
    Path(id): Path<i64>,
    headers: HeaderMap,
    Json(m): Json<Metadata>,
) -> Result<Json<Take>, Error> {
    allowed(&headers)?;
    let pool = db.0.ok_or(FAILURE)?;
    let title = validate(&m)?;
    if title.is_empty() {
        return Err(StatusCode::BAD_REQUEST);
    }
    sqlx::query_as("UPDATE voice_takes SET language=$2, style=$3, title=$4, profile=$5 WHERE id=$1 RETURNING id, language, style, elapsed, created_at, mime, title, profile")
        .bind(id).bind(&m.language).bind(&m.style).bind(title).bind(&m.profile)
        .fetch_optional(&pool).await.map_err(|_| FAILURE)?.map(Json).ok_or(StatusCode::NOT_FOUND)
}

pub async fn audio(
    Extension(db): Extension<Database>,
    Path(id): Path<i64>,
    headers: HeaderMap,
) -> Result<Response, Error> {
    allowed(&headers)?;
    let pool = db.0.ok_or(FAILURE)?;
    let (mime, bytes): (String, Vec<u8>) =
        sqlx::query_as("SELECT mime, audio FROM voice_takes WHERE id=$1")
            .bind(id)
            .fetch_optional(&pool)
            .await
            .map_err(|_| FAILURE)?
            .ok_or(StatusCode::NOT_FOUND)?;
    Ok(([(header::CONTENT_TYPE, mime)], bytes).into_response())
}

pub async fn delete(
    Extension(db): Extension<Database>,
    Path(id): Path<i64>,
    headers: HeaderMap,
) -> Result<StatusCode, Error> {
    allowed(&headers)?;
    let pool = db.0.ok_or(FAILURE)?;
    let rows = sqlx::query("DELETE FROM voice_takes WHERE id=$1")
        .bind(id)
        .execute(&pool)
        .await
        .map_err(|_| FAILURE)?
        .rows_affected();
    if rows == 1 {
        Ok(StatusCode::NO_CONTENT)
    } else {
        Err(StatusCode::NOT_FOUND)
    }
}
