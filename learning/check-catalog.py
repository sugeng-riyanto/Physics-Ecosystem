"""Read-only smoke checks on the local Learning Hub."""
import io
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
from xml.etree import ElementTree
import zipfile

URL = 'http://127.0.0.1:18084'
def get(path):
    with urlopen(URL+path, timeout=8) as r:
        return r.headers, r.read()
def closed(path, allowed):
    try: get(path)
    except HTTPError as e: assert e.code in allowed, (path, e.code)
    else: raise AssertionError(path)
syllabi=json.loads(get('/api/catalog/syllabi')[1])
lessons=json.loads(get('/api/catalog/lessons')[1])
sections=[s['id'] for a in syllabi for t in a['topics'] for s in t['sections']]
assert len(sections)==len(set(sections))
assert set(lessons)<=set(sections)
index=get('/')[1]
assert b'lang="en"' in index and b'id="syllabus-catalog"' in index and b'iframe' not in index
assets={}
for x in lessons.values():
    for k,u in x['worksheet'].items():assets[u]=k
    for v in x['videos']:
        assert v['id']!='TsJfGYccRJQ'
assert len(assets)==15
for path,kind in assets.items():
    h, b=get(path)
    if kind in ('html','flipbook'):
        assert 'text/html' in h['Content-Type']
        if kind=='flipbook': assert b'Next page' in b and b'Previous page' in b
    else: assert h.get('Content-Disposition','').endswith('.'+kind)
    if kind=='pdf': assert b.startswith(b'%PDF-')
    if kind in ('epub','docx'):
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            assert z.testzip() is None
            if kind=='epub':
                assert z.namelist()[0]=='mimetype' and z.read('mimetype')==b'application/epub+zip'
                assert z.infolist()[0].compress_type==zipfile.ZIP_STORED
            for n in z.namelist():
                if n.endswith(('.xml','.rels','.opf','.xhtml')):ElementTree.fromstring(z.read(n))
closed('/worksheets/unknown/pdf',{404})
closed('/api/teacher/momentum-key',{401,403,404})
closed('/api/workspace',{401,403})
print(f'PASS: {len(syllabi)} syllabi, {len(sections)} sections, {len(lessons)} lesson mappings and {len(assets)} resources; classroom and answer key closed to anonymous users.')
