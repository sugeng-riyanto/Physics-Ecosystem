use crate::{AppError, Store, read};
use axum::{
    Json,
    body::Body,
    extract::{Path, State},
    http::{HeaderMap, StatusCode, header},
    response::{IntoResponse, Response},
};
use serde::Deserialize;
use serde_json::{Value, json};
use std::{
    fs, io,
    path::PathBuf,
    process::{Command, Stdio},
    sync::atomic::{AtomicBool, Ordering},
    time::{SystemTime, UNIX_EPOCH},
};

const MIN_FREE: u64 = 400;
const VIDEO_MAX: usize = 40 * 1024 * 1024;
const CHANNEL: &str = "UCwWKL24pCVZB0EgMgQkN8vA";
static ACTIVE: AtomicBool = AtomicBool::new(false);
struct Work;
impl Work {
    fn take() -> Option<Self> {
        ACTIVE
            .compare_exchange(false, true, Ordering::AcqRel, Ordering::Acquire)
            .ok()
            .map(|_| Self)
    }
}
impl Drop for Work {
    fn drop(&mut self) {
        ACTIVE.store(false, Ordering::Release);
    }
}
fn root() -> Option<PathBuf> {
    Some(PathBuf::from(std::env::var_os("HOME")?).join(".local/share/physics-ecosystem/video-jobs"))
}
fn credential() -> Option<PathBuf> {
    Some(
        PathBuf::from(std::env::var_os("HOME")?)
            .join(".config/physics-ecosystem/youtube-oauth.json"),
    )
}
fn configured() -> bool {
    credential()
        .and_then(|p| fs::symlink_metadata(p).ok())
        .is_some_and(|m| {
            #[cfg(unix)]
            {
                use std::os::unix::fs::PermissionsExt;
                m.is_file() && m.len() < 32768 && m.permissions().mode() & 0o077 == 0
            }
            #[cfg(not(unix))]
            {
                m.is_file() && m.len() < 32768
            }
        })
}
fn job(id: i64) -> Option<PathBuf> {
    if id <= 0 {
        None
    } else {
        Some(root()?.join(id.to_string()))
    }
}
fn document(dir: &std::path::Path, name: &str) -> Option<Value> {
    let path = dir.join(name);
    if fs::metadata(&path).ok()?.len() > 1_000_000 {
        return None;
    }
    serde_json::from_slice(&fs::read(path).ok()?).ok()
}
fn save(dir: &std::path::Path, name: &str, v: &Value) -> io::Result<()> {
    let tmp = dir.join(format!("{name}.rust.tmp"));
    fs::write(&tmp, serde_json::to_vec(v).map_err(io::Error::other)?)?;
    fs::rename(tmp, dir.join(name))
}
fn private_dir(path: &std::path::Path) -> io::Result<()> {
    let mut builder = fs::DirBuilder::new();
    builder.recursive(true);
    #[cfg(unix)]
    {
        use std::os::unix::fs::DirBuilderExt;
        builder.mode(0o700);
    }
    builder.create(path)
}
fn snapshot(row: &crate::Plan) -> Value {
    json!({"id":row.id,"topic":row.topic,"language":row.language,"plan":row.plan})
}
fn token(dir: &std::path::Path) -> Value {
    document(dir, "version.json")
        .and_then(|v| v.get("version").cloned())
        .unwrap_or(Value::Null)
}
fn state(dir: &std::path::Path, current: &Value) -> Value {
    let mut s = document(dir, "state.json").unwrap_or_else(|| json!({"stage":"idle"}));
    let latest = document(dir, "snapshot.json").as_ref() == Some(current);
    if matches!(
        s["stage"].as_str(),
        Some("queued" | "preparing" | "narration" | "slides" | "encoding" | "verification")
    ) && !ACTIVE.load(Ordering::Acquire)
    {
        s = json!({"stage":"failed","error":"interrupted"});
    }
    let pub_state = document(dir, "publish.json").unwrap_or(Value::Null);
    s["checklist_generated"] = json!(
        latest
            && s["stage"] == "ready"
            && s["verified"] == true
            && dir.join("preview.mp4").is_file()
            && dir.join("thumbnail.jpg").is_file()
    );
    s["stale"] = json!(!latest);
    s["version"] = token(dir);
    s["youtube"] = pub_state;
    s["youtube_configured"] = json!(configured());
    s
}
fn has_header(headers: &HeaderMap) -> bool {
    headers.get("x-creator-video").and_then(|x| x.to_str().ok()) == Some("1")
}
fn failed(status: StatusCode, code: &str) -> Response {
    (status, Json(json!({"error":code}))).into_response()
}

pub async fn status(
    State(store): State<Store>,
    Path(id): Path<i64>,
) -> Result<Json<Value>, AppError> {
    let row = read(State(store), Path(id)).await?.0;
    let dir = job(id).ok_or(AppError::Invalid)?;
    Ok(Json(state(&dir, &snapshot(&row))))
}
pub async fn start(
    State(store): State<Store>,
    Path(id): Path<i64>,
    headers: HeaderMap,
) -> Response {
    if !has_header(&headers) {
        return failed(StatusCode::FORBIDDEN, "forbidden");
    }
    let row = match read(State(store), Path(id)).await {
        Ok(v) => v.0,
        Err(e) => return e.into_response(),
    };
    if !row.plan["narration_draft"].is_object() || !row.plan["lesson_quality"].is_object() {
        return failed(StatusCode::CONFLICT, "upgrade_draft");
    }
    let Some(dir) = job(id) else {
        return failed(StatusCode::BAD_REQUEST, "storage");
    };
    let current = snapshot(&row);
    let Some(work) = Work::take() else {
        return failed(StatusCode::CONFLICT, "busy");
    };
    let existing = state(&dir, &current);
    if existing["checklist_generated"] == true {
        return (StatusCode::OK, Json(existing)).into_response();
    }
    if matches!(
        existing["youtube"]["stage"].as_str(),
        Some("sent" | "uploading" | "unknown")
    ) {
        return failed(StatusCode::CONFLICT, "new_draft_for_new_version");
    }
    if private_dir(&dir).is_err() {
        return failed(StatusCode::INTERNAL_SERVER_ERROR, "storage");
    }
    if !space_available(&dir) {
        return failed(StatusCode::INSUFFICIENT_STORAGE, "disk_space");
    }
    let jobs = dir
        .parent()
        .and_then(|d| fs::read_dir(d).ok())
        .map(|d| d.filter_map(Result::ok).take(51).count());
    if jobs.is_some_and(|n| n > 50) {
        return failed(StatusCode::INSUFFICIENT_STORAGE, "storage_limit");
    }
    for stale in [
        "preview.mp4",
        "thumbnail.jpg",
        "captions.vtt",
        "metadata.json",
        "publish.json",
    ] {
        let _ = fs::remove_file(dir.join(stale));
    }
    let version = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|n| n.as_nanos().to_string())
        .unwrap_or_default();
    if save(&dir, "snapshot.json", &current).is_err()
        || save(&dir, "version.json", &json!({"version":version})).is_err()
        || save(&dir, "state.json", &json!({"stage":"queued"})).is_err()
    {
        return failed(StatusCode::INTERNAL_SERVER_ERROR, "storage");
    }
    tokio::task::spawn_blocking(move || {
        let _work = work;
        let out = Command::new("python3")
            .arg("-c")
            .arg(include_str!("../scripts/render_video.py"))
            .arg(&dir)
            .stdout(Stdio::null())
            .stderr(Stdio::null())
            .env("PYTHONNOUSERSITE", "1")
            .status();
        if !out.is_ok_and(|s| s.success())
            && document(&dir, "state.json").is_none_or(|s| s["stage"] != "failed")
        {
            // Pillow import happens before the script can provide structured status.
            let _ = save(
                &dir,
                "state.json",
                &json!({"stage":"failed","error":"missing_dependencies"}),
            );
        }
    });
    (StatusCode::ACCEPTED, Json(json!({"stage":"queued"}))).into_response()
}
fn space_available(dir: &std::path::Path) -> bool {
    Command::new("df")
        .args(["-P", "-m"])
        .arg(dir)
        .output()
        .ok()
        .filter(|o| o.status.success())
        .and_then(|o| String::from_utf8(o.stdout).ok())
        .and_then(|s| {
            s.lines()
                .last()?
                .split_whitespace()
                .nth(3)?
                .trim_end_matches('M')
                .parse::<u64>()
                .ok()
        })
        .is_some_and(|m| m >= MIN_FREE)
}
fn bounds(range: Option<&str>, n: usize) -> Option<(usize, usize, bool)> {
    match range {
        None => Some((0, n.checked_sub(1)?, false)),
        Some(r) => {
            let (a, b) = r.strip_prefix("bytes=")?.split_once('-')?;
            if a.is_empty() {
                let count = b.parse::<usize>().ok()?.min(n);
                if count == 0 {
                    return None;
                }
                return Some((n - count, n - 1, true));
            }
            let start = a.parse::<usize>().ok()?;
            if start >= n {
                return None;
            }
            let end = if b.is_empty() {
                n - 1
            } else {
                b.parse::<usize>().ok()?.min(n - 1)
            };
            (start <= end).then_some((start, end, true))
        }
    }
}
pub async fn asset(
    State(store): State<Store>,
    Path((id, file)): Path<(i64, String)>,
    headers: HeaderMap,
) -> Response {
    if read(State(store), Path(id)).await.is_err() {
        return StatusCode::NOT_FOUND.into_response();
    }
    let Some(dir) = job(id) else {
        return StatusCode::NOT_FOUND.into_response();
    };
    let Some((mime, download)) = (match file.as_str() {
        "preview.mp4" => Some(("video/mp4", false)),
        "thumbnail.jpg" => Some(("image/jpeg", false)),
        "captions.vtt" => Some(("text/vtt; charset=utf-8", false)),
        "download.mp4" => Some(("video/mp4", true)),
        _ => None,
    }) else {
        return StatusCode::NOT_FOUND.into_response();
    };
    if document(&dir, "state.json").is_none_or(|s| s["stage"] != "ready") {
        return StatusCode::NOT_FOUND.into_response();
    }
    let path = dir.join(if download { "preview.mp4" } else { &file });
    let range = headers
        .get(header::RANGE)
        .and_then(|r| r.to_str().ok())
        .map(str::to_owned);
    tokio::task::spawn_blocking(move || {
        use std::io::{Read, Seek, SeekFrom};
        let Ok(mut f) = fs::File::open(path) else {
            return StatusCode::NOT_FOUND.into_response();
        };
        let n = f.metadata().ok().map(|m| m.len() as usize).unwrap_or(0);
        if n == 0 || n > VIDEO_MAX {
            return StatusCode::NOT_FOUND.into_response();
        }
        let Some((a, b, partial)) = bounds(range.as_deref(), n) else {
            return Response::builder()
                .status(StatusCode::RANGE_NOT_SATISFIABLE)
                .header(header::CONTENT_RANGE, format!("bytes */{n}"))
                .body(Body::empty())
                .unwrap();
        };
        let mut buf = vec![0; b - a + 1];
        if f.seek(SeekFrom::Start(a as u64)).is_err() || f.read_exact(&mut buf).is_err() {
            return StatusCode::NOT_FOUND.into_response();
        }
        let mut result = Response::builder()
            .status(if partial {
                StatusCode::PARTIAL_CONTENT
            } else {
                StatusCode::OK
            })
            .header(header::CONTENT_TYPE, mime)
            .header(header::CONTENT_LENGTH, buf.len())
            .header(header::ACCEPT_RANGES, "bytes");
        if partial {
            result = result.header(header::CONTENT_RANGE, format!("bytes {a}-{b}/{n}"));
        }
        if download {
            result = result.header(
                header::CONTENT_DISPOSITION,
                format!("attachment; filename=physics-lesson-{id}.mp4"),
            );
        }
        result.body(Body::from(buf)).unwrap()
    })
    .await
    .unwrap_or_else(|_| StatusCode::INTERNAL_SERVER_ERROR.into_response())
}

#[derive(Deserialize)]
pub struct Approval {
    version: String,
    privacy: String,
    audience: String,
    reviewed: bool,
    #[serde(default)]
    checks: Vec<String>,
}
pub async fn publish(
    State(store): State<Store>,
    Path(id): Path<i64>,
    headers: HeaderMap,
    Json(request): Json<Approval>,
) -> Response {
    if !has_header(&headers) {
        return failed(StatusCode::FORBIDDEN, "forbidden");
    }
    if !request.reviewed
        || request.checks.len() != 4
        || !["audio", "visual", "lesson", "rights"]
            .iter()
            .all(|c| request.checks.iter().any(|a| a == c))
        || !matches!(request.privacy.as_str(), "private" | "public")
        || !matches!(request.audience.as_str(), "kids" | "general")
    {
        return failed(StatusCode::BAD_REQUEST, "review_required");
    }
    let Some(work) = Work::take() else {
        return failed(StatusCode::CONFLICT, "busy");
    };
    let row = match read(State(store), Path(id)).await {
        Ok(r) => r.0,
        Err(e) => return e.into_response(),
    };
    let Some(dir) = job(id) else {
        return failed(StatusCode::BAD_REQUEST, "storage");
    };
    let s = state(&dir, &snapshot(&row));
    if s["checklist_generated"] != true || s["version"] != request.version {
        return failed(StatusCode::CONFLICT, "refresh_preview");
    }
    if s["metadata"]["scaffold"] == true {
        return failed(StatusCode::CONFLICT, "complete_script");
    }
    if !configured() {
        return failed(StatusCode::CONFLICT, "connect_youtube");
    }
    if matches!(
        s["youtube"]["stage"].as_str(),
        Some("sent" | "uploading" | "unknown")
    ) {
        return failed(StatusCode::CONFLICT, "already_attempted");
    }
    if save(
        &dir,
        "publish.json",
        &json!({"stage":"checking","privacy":request.privacy}),
    )
    .is_err()
    {
        return failed(StatusCode::INTERNAL_SERVER_ERROR, "storage");
    }
    tokio::task::spawn_blocking(move || {
        let _work = work;
        let out = Command::new("python3")
            .arg("-c")
            .arg(include_str!("../scripts/publish_youtube.py"))
            .arg(&dir)
            .arg(request.privacy)
            .arg(request.audience)
            .arg(CHANNEL)
            .stdin(Stdio::null())
            .stdout(Stdio::null())
            .stderr(Stdio::null())
            .status();
        if !out.is_ok_and(|s| s.success())
            && document(&dir, "publish.json").is_none_or(|s| s["stage"] == "checking")
        {
            let _ = save(
                &dir,
                "publish.json",
                &json!({"stage":"failed","error":"oauth_or_channel"}),
            );
        }
    });
    (StatusCode::ACCEPTED, Json(json!({"stage":"checking"}))).into_response()
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn only_valid_ranges() {
        assert_eq!(bounds(Some("bytes=0-3"), 4), Some((0, 3, true)));
        assert_eq!(bounds(Some("bytes=-2"), 4), Some((2, 3, true)));
        assert_eq!(bounds(Some("bytes=5-"), 4), None);
        assert_eq!(bounds(Some("bytes=0-1,2-3"), 4), None);
    }
}
