from pathlib import Path
from html import escape,unescape
import re, json, zipfile, textwrap, unicodedata
R=Path(__file__).resolve().parents[1]
A=R/'web/learning/assets'
A.mkdir(exist_ok=True)
def plain(s):
 return (unicodedata.normalize('NFKD',s.replace('\u2019',"'").replace('\u2013','-').replace('\u00b7',' - ')).encode('ascii','ignore').decode())
def text(html):
 return unescape(re.sub(r'<[^>]+>','',html)).strip()
moment=(R/'web/learning/worksheet.html').read_text()
groups=[]
for tag,val in re.findall(r'<(h2|p|li)\b[^>]*>(.*?)</\1>',moment,re.S):
 txt=text(val)
 if tag=='h2' and txt!='Student worksheet': groups.append((txt,[]))
 elif groups and (tag=='li' or (tag=='p' and not txt.startswith('Cambridge syllabus'))):
  if txt:groups[-1][1].append(txt)
assert len(groups)==4 and sum(x.startswith('(') for _,body in groups for x in body)==12,groups
packs={
'momentum':('Momentum and collisions','Cambridge IGCSE Physics 0625 | Section 1.6 | 27 marks',groups),
'quantities':('Physical quantities and units','Cambridge AS Level Physics 9702 | Topic 01 | 20 marks',[
 ('1. Units and conversion', ['(a) Convert 24.0 mm to metres. [2]','(b) Convert 3.0 mm^2 to m^2. Explain why you square the length conversion factor. [3]']),
 ('2. Dimensions and units',['(a) Derive the SI base units of pressure from p = F/A and F = ma. [3]','(b) The terms in s = ut + at^2 have matching dimensions. Explain why a dimensional check cannot detect the missing factor 1/2. [2]']),
 ('3. Measurement and uncertainty',['A micrometer reads 15.62 mm and has a positive zero error of 0.12 mm.','(a) Calculate the corrected reading. [2]','(b) A ruler gives a length of (20.0 +/- 0.2) cm. Calculate the percentage uncertainty. [2]','(c) Explain the effect of repeating a measurement with an uncorrected zero error. [2]']),
 ('4. Vector reasoning',['Two forces of 6.0 N east and 8.0 N north act at the same point. Draw a vector diagram and determine the magnitude and direction of the resultant. [4]'])]),
'fluids':('Fluids: pressure, buoyancy and flow','Indonesian National Curriculum | Phase F, Grade XI | 20 marks',[
 ('1. Hydrostatic pressure',['Water has density 1000 kg/m^3. Take g = 10 N/kg.','(a) Calculate the gauge pressure 0.20 m below the surface. [2]','(b) Two holes are at the same depth on opposite sides of the bottle. Compare their initial water pressures and explain. [2]']),
 ('2. Hydraulic lift',['Two ideal pistons at the same height have areas of 4.0 cm^2 and 20 cm^2. A force of 20 N acts on the small piston.','(a) Determine the output force. [3]','(b) Explain why this does not mean that the lift produces extra energy. [2]']),
 ('3. Buoyancy and continuity',['(a) A floating block has 60% of its volume below water. Determine the average density of the block. [3]','(b) Water moves at 1.0 m/s through a pipe of cross-sectional area 12 cm^2. Find its speed in a 4.0 cm^2 section for steady incompressible flow. [3]']),
 ('4. Plan a fair test',['Predict how the depth of a hole below the water surface changes the initial speed of its jet. Plan a comparison, name two control variables, and explain why the jet landing farther away is not by itself proof of a higher exit speed. [5]'])])
}
css='body{font:1.02rem/1.6 system-ui;margin:auto;max-width:58rem;padding:clamp(1rem,4vw,3rem);background:#eff5fa;color:#172944}header,section{background:white;border:1px solid #cfdae7;border-radius:1rem;padding:1.3rem;margin:1.1rem 0}header{border-top:.5rem solid #156c8b}h1,h2{line-height:1.2}h2{color:#126582}a{color:#105882}nav{display:flex;flex-wrap:wrap;gap:.8rem}textarea{box-sizing:border-box;width:100%;min-height:4rem;padding:.5rem}.flip section{min-height:50vh;scroll-margin:1rem}.flip main:has(section:target) section:not(:target),.flip main:not(:has(section:target)) section:not(:first-child){display:none}@media print{.flip main section{display:block!important;min-height:0}}@media print{body{background:white;padding:0}.no-print{display:none}section{break-inside:avoid}}'
def page(title,sub,groups,flip=False):
 n=len(groups)
 nav='<nav class="no-print" aria-label="Pages">'+''.join(f'<a href="#p{i}">Page {i}</a>' for i in range(1,n+1))+'</nav>' if flip else ''
 body=''
 for i,(h,items) in enumerate(groups,1):
  body+=f'<section id="p{i}"><h2>{escape(h)}</h2>'+''.join(f'<p>{escape(v)}</p>' for v in items)
  body+=f'<label class="no-print">Your working (not saved)<textarea aria-label="Working for question {i}"></textarea></label>'
  if flip:
   body+='<nav class="no-print">'+(f'<a href="#p{i-1}">Previous page</a>' if i>1 else '')+(f'<a href="#p{i+1}">Next page</a>' if i<n else '')+'</nav>'
  body+='</section>'
 return f'<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><link rel="stylesheet" href="/worksheet.css"></head><body class="{"flip" if flip else "worksheet"}"><header><a class="no-print" href="/#library">Learning Hub</a><h1>{escape(title)}</h1><p>{escape(sub)}</p><p>Student worksheet. Show your working and include units. Answers are not included.</p>{nav}</header><main>{body}</main></body></html>'
def pdf(path,title,sub,groups):
 objs=[]
 def add(x):
  objs.append(x if isinstance(x,bytes) else x.encode());return len(objs)
 add('<< /Type /Catalog /Pages 2 0 R >>');add('');font=add('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')
 def esc(s):return plain(s).replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
 kids=[]
 for off in range(0,len(groups),2):
  cmds=[]; y=793
  def line(s,size=11,c='0.08 0.16 0.27'):
   nonlocal y
   for x in textwrap.wrap(plain(s),width=92 if size<15 else 52):
    cmds.append(f'{c} rg BT /F1 {size} Tf 46 {y} Td ({esc(x)}) Tj ET');y-=size+6
  line(title,20,'0.03 0.34 0.48');line(sub,10);line('Show your working and include units. Student edition.');y-=12
  for h,items in groups[off:off+2]:
   line(h,14,'0.03 0.34 0.48')
   for v in items:
    line(v)
    if v.startswith('('):
     cmds.append(f'0.85 0.90 0.94 RG 46 {y-5} m 548 {y-5} l S');y-=17
   y-=15
  line(f'Physics Ecosystem | Page {off//2+1}',9)
  stream='\n'.join(cmds).encode()
  o=add(b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream')
  kids.append(add(f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 {font} 0 R >> >> /Contents {o} 0 R >>'))
 objs[1]=f'<< /Type /Pages /Count {len(kids)} /Kids [{" ".join(f"{x} 0 R" for x in kids)}] >>'.encode()
 out=bytearray(b'%PDF-1.4\n'); offsets=[0]
 for i,x in enumerate(objs,1):
  offsets.append(len(out));out.extend(f'{i} 0 obj\n'.encode()+x+b'\nendobj\n')
 start=len(out);out.extend(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode())
 for x in offsets[1:]:out.extend(f'{x:010d} 00000 n \n'.encode())
 out.extend(f'trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF'.encode());path.write_bytes(out)
def docx(path,title,sub,groups):
 w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
 def p(txt,head=False):
  return f'<w:p><w:r>'+('<w:rPr><w:b/><w:color w:val="126582"/><w:sz w:val="30"/></w:rPr>' if head else '')+f'<w:t xml:space="preserve">{escape(txt)}</w:t></w:r></w:p>'
 body=p(title,True)+p(sub)+p('Show your working and include units.')+''.join(p(h,True)+''.join(p(i)+(p('_____________________________________________________') if i.startswith('(') else '') for i in it) for h,it in groups)
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
  z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
  z.writestr('word/document.xml',f'<w:document xmlns:w="{w}"><w:body>{body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1000" w:bottom="1000" w:left="1000" w:right="1000"/></w:sectPr></w:body></w:document>')
def epub(path,slug,title,sub,groups):
 xhtml='http://www.w3.org/1999/xhtml'
 root='META-INF/container.xml'
 p='<h1>'+escape(title)+'</h1><p>'+escape(sub)+'</p>'+''.join(f'<section id="p{i}"><h2>{escape(h)}</h2>'+''.join('<p>'+escape(el)+'</p>' for el in it)+'</section>' for i,(h,it) in enumerate(groups,1))
 nav='<nav epub:type="toc"><h1>Contents</h1><ol>'+''.join(f'<li><a href="lesson.xhtml#p{i}">{escape(h)}</a></li>' for i,(h,_) in enumerate(groups,1))+'</ol></nav>'
 def html(p):return f'<html xmlns="{xhtml}" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en"><head><title>{escape(title)}</title><link rel="stylesheet" href="lesson.css"/></head><body>{p}</body></html>'
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
  z.writestr(root,'<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="EPUB/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
  z.writestr('EPUB/content.opf',f'<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uuid"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uuid">urn:physics-ecosystem:worksheet:{slug}</dc:identifier><dc:title>{escape(title)}</dc:title><dc:language>en</dc:language><meta property="dcterms:modified">2026-12-11T00:00:00Z</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="lesson" href="lesson.xhtml" media-type="application/xhtml+xml"/><item id="css" href="lesson.css" media-type="text/css"/></manifest><spine><itemref idref="lesson"/></spine></package>')
  z.writestr('EPUB/nav.xhtml',html(nav));z.writestr('EPUB/lesson.xhtml',html(p));z.writestr('EPUB/lesson.css','body{font-family:serif;color:#152d43}h2{color:#126582}')
(R/'web/learning/worksheet.css').write_text(css)
types={'html':'text/html; charset=utf-8','pdf':'application/pdf','docx':'application/vnd.openxmlformats-officedocument.wordprocessingml.document','epub':'application/epub+zip','flipbook':'text/html; charset=utf-8'}
routes=[]
for slug,(title,sub,g) in packs.items():
 (A/f'{slug}.html').write_text(page(title,sub,g),encoding='utf-8')
 (A/f'{slug}.flipbook').write_text(page(title,sub,g,True),encoding='utf-8')
 pdf(A/f'{slug}.pdf',title,sub,g);docx(A/f'{slug}.docx',title,sub,g);epub(A/f'{slug}.epub',slug,title,sub,g)
 for fmt,ctype in types.items():
  routes.append(f'("{slug}", "{fmt}") => ("{ctype}", include_bytes!("../../web/learning/assets/{slug}.{fmt}")),')
(R/'src/bin/learning_assets.inc').write_text('match (slug.as_str(), fmt.as_str()) {\n'+'\n'.join(routes)+'\n_ => return StatusCode::NOT_FOUND.into_response(),\n}\n')
def asset(slug):return {f:(f'/worksheets/momentum' if slug=='momentum' and f=='html' else f'/worksheets/{slug}/{f}') for f in types}
def item(en,id,videos,slug,scope,book=None):
 x={'title':{'en':en,'id':id},'videos':[dict(language=l,id=v) for l,v in videos],'worksheet':asset(slug),'scope':{'en':scope}}
 if book:x['book']=book
 return x
m={
 'cam-0625-26-28-01-2':item('Momentum and collisions','Momentum dan tumbukan',[('en','MbmI0ZCG21A')],'momentum','Momentum supplement; not the whole section.'),
 'cam-9702-25-27-01-1':item('Physical quantities and SI units','Besaran fisika dan satuan SI',[('en','VkpriA4EkaU'),('id','SvHpfJbMMAA')],'quantities','Topic 01 companion lesson and worksheet covering SI units, measurement uncertainties and vectors.','https://sugeng-riyanto.github.io/ASA-Summaries/topic-01-physical-quantities.html'),
 'cam-9702-25-27-01-2':item('Uncertainties and vectors','Ketidakpastian dan vektor',[('en','VkpriA4EkaU'),('id','SvHpfJbMMAA')],'quantities','Use questions 3 and 4; this worksheet does not assess graphing.','https://sugeng-riyanto.github.io/ASA-Summaries/topic-01-physical-quantities.html'),
 'id-cp-fisika-03-1':item('Fluids at rest and in motion','Fluida diam dan bergerak',[('id','eQ89m48xwOo')],'fluids','Grade XI: pressure, hydraulics, buoyancy and ideal flow.')
}
valid={s['id'] for x in json.loads((R/'data/syllabi.json').read_text()) for t in x['topics'] for s in t['sections']}
assert set(m)<=valid
(R/'web/learning/lessons.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Generated',len(packs),'worksheet packs and',len(m),'verified syllabus section mappings.')
