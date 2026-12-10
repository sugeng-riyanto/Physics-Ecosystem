"""Local fixture acceptance only: no network targets or real users."""
import http.cookiejar, json, urllib.error, urllib.request
from time import sleep
base='http://127.0.0.1:18084'
def client():return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
def call(c,path,data=None):
 headers={} if data is None else {'Origin':base,'X-Physics-Hub':'1','Content-Type':'application/json'}
 req=urllib.request.Request(base+path,None if data is None else json.dumps(data).encode(),headers)
 try:r=c.open(req,timeout=4)
 except urllib.error.HTTPError as e:r=e
 return r.code,r.read().decode()
def status(c,path,want,data=None):
 code,body=call(c,path,data);assert code==want,(path,want,code,body[:130]);return body
def login(persona):
 c=client();status(c,'/api/demo/start',204,{'persona':persona});return c
anon=client()
status(anon,'/health',200)
assert '<textarea' in status(anon,'/worksheets/momentum',200)
status(anon,'/api/teacher/momentum-key',401)
status(anon,'/api/workspace',401)
ta,tb,sa,s2=map(login,('teacher-a','teacher-b','student-a1','student-a2'))
def rows(c):return json.loads(status(c,'/api/workspace',200))['rows']
assert {(r['class_id'],r['student_id']) for r in rows(ta)}=={(1,100),(1,101)}
assert {(r['class_id'],r['student_id']) for r in rows(tb)}=={(2,200)}
assert {(r['class_id'],r['student_id']) for r in rows(sa)}=={(1,100)}
assert {(r['class_id'],r['student_id']) for r in rows(s2)}=={(1,101)}
key_status, key_body=call(ta,'/api/teacher/momentum-key')
assert key_status in (200,404),key_status
if key_status==200: assert 'Video objectives vs. worksheet' in key_body
status(sa,'/api/teacher/momentum-key',403)
attempt={'activity':'practised','evidence':'Momentum adds with signs because velocity has direction.'}
status(sa,'/api/check-in/1',204,attempt)
assert rows(sa)[0]['evidence']==attempt['evidence']
assert rows(ta)[0]['activity']=='practised'
assert rows(sa)[0]['outcome']=='pending'
status(sa,'/api/check-in/2',404,attempt)
status(ta,'/api/check-in/1',403,attempt)
grade={'outcome':'revisit','score':18,'feedback':'Explain why both trolleys share the final velocity.'}
status(ta,'/api/review/1/100',204,grade)
assert (rows(sa)[0]['score'],rows(sa)[0]['feedback'])==(18,grade['feedback'])
assert (rows(s2)[0]['score'],rows(s2)[0]['feedback'])==(None,'')
status(tb,'/api/review/1/100',404,grade)
status(sa,'/api/review/1/100',403,grade)
status(ta,'/api/review/1/100',400,{**grade,'score':28})
status(sa,'/api/check-in/1',204,attempt)
assert rows(sa)[0]['score']==18
status(sa,'/api/check-in/1',204,{**attempt,'evidence':attempt['evidence']+' Choose right as positive.'})
assert rows(sa)[0]['outcome']=='pending' and rows(sa)[0]['score'] is None
status(sa,'/api/demo/end',204,{})
status(sa,'/api/workspace',401)
print('PASS: local public worksheet, private key, two teachers/classes, student privacy, saved progress, review, and logout.')
