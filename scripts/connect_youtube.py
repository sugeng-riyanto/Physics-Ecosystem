#!/usr/bin/env python3
"""Run interactively as creatorstudio with a Google OAuth Desktop client JSON."""
import base64
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import secrets
import sys
import time
import urllib.parse as u
import urllib.request as r

os.umask(0o077)
files=Path.home()/".config/physics-ecosystem"
files.mkdir(mode=0o700,parents=True,exist_ok=True)
credential = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["installed"]
oauth_state=secrets.token_urlsafe(32)
verifier=secrets.token_urlsafe(64)
challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
callback={}
class Receive(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_GET(self):
        p=u.urlsplit(self.path)
        q=u.parse_qs(p.query)
        if p.path!="/oauth/callback" or q.get("state")!=[oauth_state] or len(q.get("code",[]))!=1:
            self.send_error(400)
            return
        callback["code"]=q["code"][0]
        self.send_response(200)
        self.send_header("Content-Type","text/plain; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(b"Authorization returned. Go back to your local terminal to see the verification result.")

with HTTPServer(("127.0.0.1",18082),Receive) as server:
    server.timeout=3
    redirect="http://127.0.0.1:18082/oauth/callback"
    auth="https://accounts.google.com/o/oauth2/v2/auth?"+u.urlencode({
      "client_id":credential["client_id"],"redirect_uri":redirect,"response_type":"code","access_type":"offline",
      "prompt":"consent","scope":"https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly",
      "state":oauth_state,"code_challenge":challenge,"code_challenge_method":"S256"})
    print("Open this URL in the browser on this PC. Choose Physics Ecosystem. Do not copy it into chat.\n"+auth,flush=True)
    deadline=time.monotonic()+240
    while not callback and time.monotonic()<deadline:
        server.handle_request()
if not callback:
    raise SystemExit("No valid approval received. Nothing was saved.")
with r.urlopen("https://oauth2.googleapis.com/token",u.urlencode({"code":callback["code"],
               "client_id":credential["client_id"],"client_secret":credential["client_secret"],
               "redirect_uri":redirect,"grant_type":"authorization_code","code_verifier":verifier}).encode(),timeout=20) as resp:
    tokens=json.load(resp)
request=r.Request("https://youtube.googleapis.com/youtube/v3/channels?part=id&mine=true",
                  headers={"Authorization":"Bearer "+tokens["access_token"]})
with r.urlopen(request,timeout=20) as resp:
    channel=json.load(resp)
if {i["id"] for i in channel.get("items",[])}!={"UCwWKL24pCVZB0EgMgQkN8vA"} or channel.get("nextPageToken"):
    raise SystemExit("Not the Physics Ecosystem channel. No local credential was saved.")
tmp=files/".youtube-oauth.tmp"
try:
    with tmp.open("x", encoding="utf-8") as f:
        json.dump({"client_id":credential["client_id"],"client_secret":credential["client_secret"],
                   "refresh_token":tokens["refresh_token"]},f)
    tmp.replace(files/"youtube-oauth.json")
finally:
    tmp.unlink(missing_ok=True)
print("Physics Ecosystem OAuth verified. Nothing was uploaded.")
