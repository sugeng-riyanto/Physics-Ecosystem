#!/usr/bin/env python3
"""Upload only after explicit, version-bound UI approval. Never retry an uncertain upload."""
import json
import os
from pathlib import Path
import re
import stat
import sys
import urllib.error
import urllib.parse
import urllib.request

os.umask(0o077)
root = Path(sys.argv[1])
privacy, audience, expected = sys.argv[2:]
TOKEN_URL = "https://oauth2.googleapis.com/token"
YT = "https://youtube.googleapis.com"
cred = Path.home() / ".config/physics-ecosystem/youtube-oauth.json"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

opener = urllib.request.build_opener(NoRedirect())
def http(url, headers=None, data=None, method=None, timeout=15):
    if not url.startswith(("https://youtube.googleapis.com/","https://www.googleapis.com/","https://oauth2.googleapis.com/")):
        raise ValueError("unexpected upstream")
    req = urllib.request.Request(url, headers=headers or {}, data=data, method=method)
    with opener.open(req, timeout=timeout) as r:
        body = r.read(1_000_001)
        if len(body) > 1_000_000:
            raise ValueError("oversized response")
        return r.headers, json.loads(body) if body else {}

def update(stage, **info):
    f=root/"publish.tmp"
    f.write_text(json.dumps({"stage":stage,"privacy":privacy,**info}),encoding="utf-8")
    f.replace(root/"publish.json")

def oauth():
    s=cred.lstat()
    if not stat.S_ISREG(s.st_mode) or s.st_mode & 0o077 or s.st_size>32768:
        raise ValueError("unsafe credential")
    auth=json.loads(cred.read_text(encoding="utf-8"))
    answer=http(TOKEN_URL,{"Content-Type":"application/x-www-form-urlencoded"},urllib.parse.urlencode({
        "client_id":auth["client_id"],"client_secret":auth["client_secret"],
        "refresh_token":auth["refresh_token"],"grant_type":"refresh_token",
    }).encode())[1]
    return {"Authorization":"Bearer "+answer["access_token"]}

def main():
    if privacy not in {"private","public"} or audience not in {"kids","general"} or expected!="UCwWKL24pCVZB0EgMgQkN8vA":
        raise ValueError("bad destination")
    meta=json.loads((root/"metadata.json").read_text())
    if meta.get("scaffold"):
        update("failed",error="complete_script")
        return
    try:
        auth=oauth()
        result=http(YT+"/youtube/v3/channels?part=id&mine=true",auth)[1]
        ids={x["id"] for x in result.get("items",[])}
        if ids!={expected} or result.get("nextPageToken"):
            update("failed",error="wrong_channel")
            return
    except Exception:
        update("failed",error="oauth_or_channel")
        return
    file=root/"preview.mp4"
    media=file.read_bytes()
    if not 0<len(media)<=40*1024*1024:
        update("failed",error="preview_size")
        return
    body={"snippet":{"title":meta["title"],"description":meta["description"],"tags":meta["tags"],
                     "categoryId":"27","defaultLanguage":meta["default_language"]},
          "status":{"privacyStatus":privacy,"selfDeclaredMadeForKids":audience=="kids"}}
    update("uploading")
    try:
        initiation=http(YT+"/upload/youtube/v3/videos?part=snippet,status&uploadType=resumable",
                        {**auth,"Content-Type":"application/json","X-Upload-Content-Type":"video/mp4",
                         "X-Upload-Content-Length":str(len(media))},json.dumps(body).encode(),"POST")[0]
        loc=initiation.get("Location","")
        parsed=urllib.parse.urlsplit(loc)
        if parsed.scheme!="https" or parsed.netloc not in {"www.googleapis.com","youtube.googleapis.com"}           or parsed.path!="/upload/youtube/v3/videos" or not parsed.query:
            raise ValueError("illegal session location")
    except urllib.error.HTTPError as exc:
        if 400<=exc.code<500:
            update("failed",error="upload_denied")
        else:
            update("unknown",error="check_studio")
        return
    except Exception:
        update("unknown",error="check_studio")
        return
    try:
        result=http(loc,{**auth,"Content-Type":"video/mp4"},media,"PUT",timeout=180)[1]
        video_id=result["id"]
        if not re.fullmatch("[A-Za-z0-9_-]{11}",video_id):
            raise ValueError("invalid video ID")
    except Exception:
        update("unknown",error="check_studio")
        return
    # Persist the receipt before thumbnail/readback; partial success must not create a second video.
    update("sent",video_id=video_id,confirmed=False,thumbnail=False)
    thumb=False
    try:
        jpeg=(root/"thumbnail.jpg").read_bytes()
        if 4 <= len(jpeg) <= 2*1024*1024:
            http(YT+"/upload/youtube/v3/thumbnails/set?"+urllib.parse.urlencode({"videoId":video_id,"uploadType":"media"}),
                 {**auth,"Content-Type":"image/jpeg"},jpeg,"POST")
            thumb=True
    except Exception:
        pass
    confirmed=False
    actual=None
    try:
        v=http(YT+"/youtube/v3/videos?"+urllib.parse.urlencode({"part":"snippet,status","id":video_id}),auth)[1]["items"][0]
        actual=v["status"]["privacyStatus"]
        confirmed=v["snippet"]["channelId"]==expected and actual==privacy
    except Exception:
        pass
    update("sent",video_id=video_id,confirmed=confirmed,thumbnail=thumb,actual_visibility=actual)

if __name__ == "__main__":
    main()
