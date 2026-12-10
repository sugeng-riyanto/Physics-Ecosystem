use axum::{
    Json,
    body::Bytes,
    http::{HeaderMap, StatusCode},
};
use serde_json::{Value, json};
use std::{
    io::Write,
    process::{Command, Stdio},
    sync::Mutex,
};

static ACTIVE: Mutex<()> = Mutex::new(());
pub async fn extract(headers: HeaderMap, body: Bytes) -> (StatusCode, Json<Value>) {
    let kind = headers
        .get("x-creator-source")
        .and_then(|h| h.to_str().ok())
        .unwrap_or("")
        .to_owned();
    if !matches!(kind.as_str(), "pdf" | "docx" | "pptx" | "md" | "link")
        || body.is_empty()
        || (kind == "link" && body.len() > 2048)
    {
        return (
            StatusCode::BAD_REQUEST,
            Json(json!({"error":"unsupported"})),
        );
    }
    let result = tokio::task::spawn_blocking(move || {
        let Ok(_guard) = ACTIVE.try_lock() else {
            return json!({"error":"busy"});
        };
        let Ok(mut child) = Command::new("python3")
            .arg("-c")
            .arg(include_str!("../scripts/read_source.py"))
            .arg(kind)
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::null())
            .env("PYTHONNOUSERSITE", "1")
            .spawn()
        else {
            return json!({"error":"unreadable"});
        };
        if let Some(mut input) = child.stdin.take() {
            let _ = input.write_all(&body);
        }
        let Ok(out) = child.wait_with_output() else {
            return json!({"error":"unreadable"});
        };
        serde_json::from_slice(&out.stdout).unwrap_or_else(|_| json!({"error":"unreadable"}))
    })
    .await
    .unwrap_or_else(|_| json!({"error":"unreadable"}));
    (
        if result.get("error").is_some() {
            StatusCode::BAD_REQUEST
        } else {
            StatusCode::OK
        },
        Json(result),
    )
}
