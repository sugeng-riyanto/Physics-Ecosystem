#!/usr/bin/env python3
"""Extract bounded plain text; never execute document content."""
import io
import json
import re
import subprocess
import sys
import urllib.parse as u
import urllib.request as r
import xml.etree.ElementTree as xml
import zipfile

MAX = 10 * 1024 * 1024
MAX_TEXT = 7500
ALLOWED = {"drive.google.com","docs.google.com","drive.usercontent.google.com"}

def trusted(url):
    p=u.urlsplit(url)
    return p.scheme=="https" and p.netloc in ALLOWED

class GoogleRedirect(r.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, target):
        if not trusted(target):
            raise ValueError("unsupported_redirect")
        return super().redirect_request(req,fp,code,msg,headers,target)

def remote(text):
    p=u.urlsplit(text.strip())
    if not trusted(text.strip()):
        raise ValueError("unsupported_link")
    path=p.path
    if p.netloc=="docs.google.com":
        m=re.fullmatch(r"/(document|presentation)/d/([A-Za-z0-9_-]{10,120})(?:/[^/]*)?",path)
        if not m: raise ValueError("unsupported_link")
        t,k=m.groups()
        if t=="document": url=f"https://docs.google.com/document/d/{k}/export?format=txt"
        else: url=f"https://docs.google.com/presentation/d/{k}/export/pdf"
    else:
        m=re.fullmatch(r"/file/(?:u/[0-9]+/)?d/([A-Za-z0-9_-]{10,120})(?:/[^/]*)?",path)
        if not m: raise ValueError("unsupported_link")
        url=f"https://drive.usercontent.google.com/download?export=download&id={m.group(1)}"
    try:
        with r.build_opener(GoogleRedirect()).open(url,timeout=8) as response:
            if response.headers.get_content_type()=="text/html":
                raise ValueError("drive_access")
            data=response.read(MAX+1)
    except Exception:
        raise ValueError("drive_access")
    if len(data)>MAX:
        raise ValueError("too_large")
    return data

def xml_file(z, member):
    info=z.getinfo(member)
    if info.file_size>2*1024*1024:
        raise ValueError("too_large")
    body=z.read(member)
    if b"<!DOCTYPE" in body.upper() or b"<!ENTITY" in body.upper():
        raise ValueError("unsupported")
    root=xml.fromstring(body)
    paragraphs=[]
    for p in root.iter():
        if p.tag.split("}")[-1]=="p":
            parts=[x.text or "" for x in p.iter() if x.tag.split("}")[-1]=="t"]
            if parts: paragraphs.append("".join(parts))
    return "\n".join(paragraphs)

def extract(data, kind):
    if data.startswith(b"%PDF-") and kind in {"pdf","link"}:
        try:
            p=subprocess.run(["pdftotext","-f","1","-l","18","-layout","-","-"],input=data,capture_output=True,timeout=20,check=True)
        except FileNotFoundError:
            raise ValueError("pdf_dependency")
        return p.stdout.decode("utf-8","replace"),"pdf"
    if data.startswith(b"PK\x03\x04") and kind in {"docx","pptx","link"}:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            if len(z.infolist())>1200:
                raise ValueError("too_large")
            names=set(z.namelist())
            if "word/document.xml" in names and kind in {"docx","link"}:
                return xml_file(z,"word/document.xml"),"docx"
            slides=[s for s in names if re.fullmatch(r"ppt/slides/slide[0-9]+\.xml",s)]
            if slides and kind in {"pptx","link"}:
                slides=sorted(slides,key=lambda s:int(re.search(r"([0-9]+)\.xml",s)[1]))[:20]
                return "\n\n".join(xml_file(z,s) for s in slides),"pptx"
        raise ValueError("unsupported")
    if kind not in {"md","link"}:
        raise ValueError("unsupported")
    plain=data.decode("utf-8-sig")
    if "\x00" in plain or plain.lstrip().lower().startswith(("<!doctype","<html")):
        raise ValueError("unsupported")
    return plain,"text"

try:
    kind=sys.argv[1]
    data=sys.stdin.buffer.read(MAX+1)
    if len(data)>MAX:
        raise ValueError("too_large")
    if kind=="link":
        data=remote(data.decode("utf-8"))
    text,doc=extract(data,kind)
    text="\n".join(" ".join(l.split()) for l in text.splitlines()).strip()
    text=re.sub(r"\n{3,}","\n\n",text)
    if len(text)<10:
        raise ValueError("no_text")
    print(json.dumps({"source_text":text[:MAX_TEXT],"format":doc,"limited":doc in {"pdf","pptx"} or len(text)>MAX_TEXT}))
except Exception as exc:
    code=str(exc)
    print(json.dumps({"error":code if code in {
        "unsupported_link","drive_access","no_text","too_large","unsupported","pdf_dependency"} else "unreadable"}))
