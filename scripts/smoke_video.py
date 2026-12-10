#!/usr/bin/env python3
"""Run with a compiled app and real local rendering dependencies. No live uploads."""
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request as r
import zipfile

binary = Path(sys.argv[1] if len(sys.argv)>1 else "target/debug/physics-ecosystem").resolve()
with tempfile.TemporaryDirectory(prefix="creator-video-smoke-") as temp:
    home=Path(temp)
    env={**os.environ,"HOME":temp,"PORT":"0"}
    for inherited in ("DATABASE_URL","CREATOR_LOCAL_DRAFTS"): env.pop(inherited,None)
    p=subprocess.Popen([str(binary)],stdout=subprocess.PIPE,text=True,env=env)
    try:
        url=p.stdout.readline().split()[-1]
        def call(path,body=None,headers=None):
            method="GET" if body is None else "POST"
            if isinstance(body,dict):
                headers={"Content-Type":"application/json",**(headers or {})}
                body=json.dumps(body).encode()
            return r.urlopen(r.Request(url+path,data=body,headers=headers or {},method=method),timeout=20)
        def data(*args):
            with call(*args) as v:return json.load(v)
        for kind,payload in [("md",b"# Motion\nA velocity-time graph shows acceleration.")]:
            assert "velocity" in data("/api/source/preview",payload,{"X-Creator-Source":kind})["source_text"]
        for kind,name,content in [
            ("docx","word/document.xml",'<w:document xmlns:w="urn:word"><w:p><w:t>Gradient is acceleration.</w:t></w:p></w:document>'),
            ("pptx","ppt/slides/slide1.xml",'<p:sld xmlns:p="urn:p" xmlns:a="urn:a"><a:p><a:t>Gradient is acceleration.</a:t></a:p></p:sld>')]:
            buf=io.BytesIO()
            with zipfile.ZipFile(buf,"w") as z:z.writestr(name,content)
            assert "Gradient" in data("/api/source/preview",buf.getvalue(),{"X-Creator-Source":kind})["source_text"]
        pdf=home/"source.pdf"
        subprocess.run(["python3","-c","from PIL import Image; import sys; Image.new('RGB',(20,20),'white').save(sys.argv[1])",str(pdf)],check=True)
        try:
            data("/api/source/preview",pdf.read_bytes(),{"X-Creator-Source":"pdf"})
            raise AssertionError("A raster-only PDF must not invent text")
        except urllib.error.HTTPError as e: assert json.load(e)["error"]=="no_text"
        plan=data("/api/plans",{"topic":"Interpreting a velocity-time graph","language":"en","brief":{
            "syllabus_section_id":"ib-dp-phy-2025-01-1","duration_seconds":300,
            "objective":"Read acceleration from the gradient.",
            "supporting_goals":[{"depth":"basic","bloom":"remember","command":"State"},
                                {"depth":"intermediate","bloom":"analyze","command":"Analyse"}],
            "source_note":"A cart changes speed along a straight track.","source_label":"Test notes",
            "narration":{"introduction":"Let's read a velocity-time graph.",
                         "main":"The gradient shows the acceleration. The area gives displacement.",
                         "closing":"Choose the correct graph feature before calculating."}}})
        assert plan["plan"]["source_notes"]["source"]=="Test notes"
        route=f"/api/plans/{plan['id']}/video"
        opt={"X-Creator-Video":"1"}
        assert not data(route)["checklist_generated"]
        assert data(route,{},opt)["stage"]=="queued"
        stop=time.monotonic()+150
        while time.monotonic()<stop:
            status=data(route)
            assert status["stage"]!="failed",status
            if status["stage"]=="ready":break
            time.sleep(1)
        else:raise AssertionError("render did not finish")
        assert status["checklist_generated"] and status["verified"] and status["metadata"]["duration_seconds"]>5
        assert status["metadata"]["parts"]==["Introduction","Main","Closing"]
        assert status["metadata"]["title"] and status["metadata"]["description"]
        assert "in 5 Minutes" not in status["metadata"]["title"]
        with call(route+"/assets/preview.mp4",None,{"Range":"bytes=0-23"}) as v:
            assert v.status==206 and b"ftyp" in v.read()
        with call(route+"/assets/thumbnail.jpg") as v:
            assert v.read(2)==b"\xff\xd8"
        with call(route+"/assets/captions.vtt") as v:
            cc=v.read()
            assert cc.startswith(b"WEBVTT")
            words = " ".join(line for line in cc.decode("utf-8").splitlines() if line and "-->" not in line)\n            assert "Start with this." in words and "Now take that one step further." in words
        try:
            data(route+"/publish",{"version":status["version"],"privacy":"public","audience":"general","reviewed":True,"checks":["audio","visual","lesson","rights"]},opt)
            raise AssertionError("Must not publish without credentials in the isolated profile")
        except urllib.error.HTTPError as e:
            assert e.code==409 and json.load(e)["error"]=="connect_youtube"
        print("PASS real MP4 + audio, thumbnail, captions, sources, checked status, no OAuth/no upload",status["metadata"]["duration_seconds"])
    finally:
        p.terminate()
        p.wait(timeout=10)
