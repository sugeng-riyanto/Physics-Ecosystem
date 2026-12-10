//! Optional, read-only vidIQ MCP client. The only tool this adapter can call is credit balance.
use axum::{
    Json,
    http::{HeaderMap, StatusCode},
};
use serde_json::{Value, json};
use std::{
    fs,
    io::Write,
    path::PathBuf,
    process::{Command, Stdio},
    sync::Mutex,
};

const URL: &str = "https://mcp.vidiq.com/mcp";
const PROTOCOL: &str = "2025-03-26";
static CHECK: Mutex<()> = Mutex::new(());

fn path() -> Option<PathBuf> {
    Some(PathBuf::from(std::env::var_os("HOME")?).join(".config/physics-ecosystem/vidiq.key"))
}
fn safe_ascii(s: &str) -> bool {
    !s.is_empty()
        && s.len() <= 4096
        && s.bytes()
            .all(|c| c.is_ascii_alphanumeric() || b"._~+/-=".contains(&c))
}
fn key() -> Option<String> {
    let p = path()?;
    let meta = fs::symlink_metadata(&p).ok()?;
    if !meta.is_file() || meta.len() > 4097 {
        return None;
    }
    #[cfg(unix)]
    {
        use std::os::unix::fs::PermissionsExt;
        if meta.permissions().mode() & 0o077 != 0 {
            return None;
        }
    }
    let read = fs::read_to_string(p).ok()?;
    let s = read.trim_end_matches(['\r', '\n']);
    safe_ascii(s).then(|| s.to_owned())
}

#[derive(Debug, PartialEq)]
enum Error {
    InvalidKey,
    Upstream,
}
struct Reply {
    session: Option<String>,
    body: Option<Value>,
}

fn parse_response(raw: &[u8], want_id: Option<u64>) -> Result<Reply, Error> {
    let text = std::str::from_utf8(raw).map_err(|_| Error::Upstream)?;
    let (headers, body) = text.split_once("\r\n\r\n").ok_or(Error::Upstream)?;
    let status = headers
        .lines()
        .next()
        .and_then(|l| l.split_whitespace().nth(1))
        .and_then(|v| v.parse::<u16>().ok())
        .ok_or(Error::Upstream)?;
    if matches!(status, 401 | 403) {
        return Err(Error::InvalidKey);
    }
    if !(200..300).contains(&status) {
        return Err(Error::Upstream);
    }
    let session = headers
        .lines()
        .filter_map(|l| l.split_once(':'))
        .find(|(n, _)| n.eq_ignore_ascii_case("mcp-session-id"))
        .map(|(_, v)| v.trim().to_string());
    if session.as_ref().is_some_and(|v| !safe_ascii(v)) {
        return Err(Error::Upstream);
    }
    let result = if let Some(id) = want_id {
        let matches = |v: &Value| v["id"].as_u64() == Some(id);
        let obj = serde_json::from_str::<Value>(body)
            .ok()
            .filter(matches)
            .or_else(|| {
                body.split("\n\n")
                    .find_map(|event| {
                        let data = event
                            .lines()
                            .filter_map(|l| l.strip_prefix("data:"))
                            .map(str::trim_start)
                            .collect::<Vec<_>>()
                            .join("\n");
                        serde_json::from_str::<Value>(&data).ok().filter(matches)
                    })
                    .or_else(|| {
                        body.lines()
                            .filter_map(|l| l.strip_prefix("data:"))
                            .find_map(|l| {
                                serde_json::from_str::<Value>(l.trim()).ok().filter(matches)
                            })
                    })
            })
            .ok_or(Error::Upstream)?;
        Some(
            obj.get("result")
                .filter(|r| r["isError"] != true)
                .ok_or(Error::Upstream)?
                .clone(),
        )
    } else {
        None
    };
    Ok(Reply {
        session,
        body: result,
    })
}

fn invoke(
    key: &str,
    protocol: &str,
    session: Option<&str>,
    req: Value,
    id: Option<u64>,
) -> Result<Reply, Error> {
    // Header (including the bearer) and RPC body go to curl on stdin, never argv or logs.
    let mut cmd = Command::new("curl");
    cmd.args([
        "-q",
        "--silent",
        "--include",
        "--proto",
        "=https",
        "--noproxy",
        "*",
        "--connect-timeout",
        "3",
        "--max-time",
        "7",
        "--max-filesize",
        "65536",
        "--http1.1",
        "--request",
        "POST",
        "--config",
        "-",
    ])
    .stdin(Stdio::piped())
    .stdout(Stdio::piped())
    .stderr(Stdio::null());
    let mut child = cmd.spawn().map_err(|_| Error::Upstream)?;
    let write_result = (|| -> std::io::Result<()> {
        let mut stdin = child.stdin.take().ok_or(std::io::ErrorKind::BrokenPipe)?;
        writeln!(
            stdin,
            "url = \"{URL}\"\nheader = \"Authorization: Bearer {key}\"\nheader = \"MCP-Protocol-Version: {protocol}\"\nheader = \"Accept: application/json, text/event-stream\"\nheader = \"Content-Type: application/json\""
        )?;
        if let Some(s) = session {
            writeln!(stdin, "header = \"Mcp-Session-Id: {s}\"")?;
        }
        writeln!(
            stdin,
            "data = {}",
            serde_json::to_string(&req.to_string()).expect("valid string")
        )
    })();
    let out = child.wait_with_output().map_err(|_| Error::Upstream)?;
    if write_result.is_err() || !out.status.success() || out.stdout.len() > 70_000 {
        return Err(Error::Upstream);
    }
    parse_response(&out.stdout, id)
}

fn balance(key: &str) -> Result<Value, Error> {
    let init = invoke(
        key,
        PROTOCOL,
        None,
        json!({"jsonrpc":"2.0","id":1,"method":"initialize","params":{
            "protocolVersion":PROTOCOL,"capabilities":{},"clientInfo":{"name":"Physics Ecosystem Creator Studio","version":"0.1.0"}
        }}),
        Some(1),
    )?;
    let protocol = init
        .body
        .as_ref()
        .and_then(|b| b["protocolVersion"].as_str())
        .filter(|s| {
            matches!(
                *s,
                "2024-11-05" | "2025-03-26" | "2025-06-18" | "2025-11-25"
            )
        })
        .ok_or(Error::Upstream)?;
    let session = init.session.as_deref();
    invoke(
        key,
        protocol,
        session,
        json!({"jsonrpc":"2.0","method":"notifications/initialized"}),
        None,
    )?;
    let response = invoke(
        key,
        protocol,
        session,
        json!({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"vidiq_balance","arguments":{}}}),
        Some(2),
    )?;
    let response = response.body.ok_or(Error::Upstream)?;
    let v = response
        .get("structuredContent")
        .cloned()
        .or_else(|| {
            response["content"]
                .as_array()?
                .iter()
                .find_map(|v| serde_json::from_str::<Value>(v["text"].as_str()?).ok())
        })
        .ok_or(Error::Upstream)?;
    match v["type"].as_str() {
        Some("limited") => Ok(
            json!({"state":"connected","credits":v["totalCredits"].as_u64().ok_or(Error::Upstream)?}),
        ),
        Some("unlimited") => Ok(json!({"state":"connected","unlimited":true})),
        _ => Err(Error::Upstream),
    }
}

pub async fn check(headers: HeaderMap) -> (StatusCode, Json<Value>) {
    // A simple cross-site HTML form cannot set this header; the router also checks Origin and Host.
    if headers.get("x-creator-vidiq").and_then(|v| v.to_str().ok()) != Some("balance") {
        return (StatusCode::FORBIDDEN, Json(json!({"state":"forbidden"})));
    }
    let result = tokio::task::spawn_blocking(|| {
        let Ok(_guard) = CHECK.try_lock() else {
            return json!({"state":"busy"});
        };
        let Some(api_key) = key() else {
            return json!({"state":"missing_key"});
        };
        match balance(&api_key) {
            Ok(info) => info,
            Err(Error::InvalidKey) => json!({"state":"invalid_key"}),
            Err(Error::Upstream) => json!({"state":"unavailable"}),
        }
    })
    .await
    .unwrap_or_else(|_| json!({"state":"unavailable"}));
    (StatusCode::OK, Json(result))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn parses_stream_and_rejects_unsafe_header() {
        let sample=b"HTTP/1.1 200 OK\r\nMcp-Session-Id: abc_DEF\r\n\r\nevent: message\ndata: {\"jsonrpc\":\"2.0\",\"id\":2,\"result\":{\"structuredContent\":{\"type\":\"limited\",\"totalCredits\":20}}}\n\n";
        let parsed = parse_response(sample, Some(2)).unwrap();
        assert_eq!(parsed.session.as_deref(), Some("abc_DEF"));
        assert_eq!(
            parsed.body.unwrap()["structuredContent"]["totalCredits"],
            20
        );
        assert!(parse_response(b"HTTP/1.1 403 Forbidden\r\n\r\n", None).is_err());
        assert!(parse_response(b"HTTP/1.1 200 OK\r\nMcp-Session-Id: a \"b\r\n\r\n", None).is_err());
        assert!(!safe_ascii("value\r\nbad"));
    }
}
