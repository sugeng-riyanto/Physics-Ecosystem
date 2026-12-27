# R5 Chapter 1 Trilogy Design Proof
**Prototype; not a release; 27 December 2026 WIB.**
Companions: [Editorial audit](TEXTBOOK-TRILOGY-R5-EDITORIAL-AUDIT.md), [SDGs progression](R5-SDGS-LEARNING-PROGRESSION.md), [Learning architecture](R5-PHYSICS-ECOSYSTEM-LEARNING-ARCHITECTURE.md).

## Purpose and evidence
Demonstrate a working student-facing design, not hypothetical badge placement. Four representative pages per title and one editor comparison page (13 pages total). Baselines inspected:
- 0893 R4 Student Book v5.0, PDF pp. 7–16 (Ch. 1). Good concept structure, worked examples, diagnostic and summary; p. 13 plant-cell overgeneralisation and p. 15 all organisms are specialised need correction.
- 0625 Ch01 modular PDF pp. 1–18. Good measurement examples, pendulum practical, vectors and answer key; p. 4 uses exact SHM for pendulum, requiring small-angle qualification.
- 9702 R4 v4.0 PDF pp. 9–21. Good mathematical scope, data and practical; distinguish dimensional homogeneity from validity, explicit uncertainty conditions, and Paper 3/5 graph-method requirements.

Scope: English student-facing proof. 0893 structure and function, microscopy, classification and assessment; 0625 instruments, timing, plotted vectors and assessment; 9702 units, uncertainty, graph data, vectors/CRO and assessment. All new numerical datasets are explicitly synthetic; scientific diagrams from programmatic coordinates. No human cover art introduced. The existing master, all chapter content, cover, PDF/flipbook and deployment are unchanged. This is not an exhaustive rewrite. Next reviewers must restore/retain full chapter objective coverage, teacher answer-key separation, full safety and legal/rights review, publisher-approved assets and official route-specific map before publishing.

## Why the design matters
- Readable text (~10–11 pt body, 25 pt opener), one focus per page, authentic question, concise evidence/assumptions and independent practice.
- Checkpoint: nature-oriented green; IGCSE: cyan-blue measurement; 9702: indigo quantitative research. Shared grid, not identical aesthetics.
- A cell diagram explicitly shows typical models; a ruler uses actual consistent intervals, vector length scales verified with coordinates; pendulum small-angle model stated and calculated; data plot reflects the actual synthetic values with units/error bars.
- Distinguish recall, mechanism, application and unfamiliar transfer. No more claiming mastery from a tick box alone.
- Proof rendered, checked and corrected for label overlap and plot scale. Independent reviewers still needed. The sample provides immediate feedback to demonstrate assessment; actual print/digital build can separate answers and provide deliberate writing space.

## Reproduce the review PDF
The following original Python generator creates the 13-page A4 review proof with ReportLab, NumPy and DejaVu Sans. Run in a workspace with fonts at the listed Linux paths or adapt explicitly. Create output/pdf/ first; no network, no proprietary figures. Do not run directly against production PDFs or push a rendered edition without owner review.

```python
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor,white
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from math import sin,cos,pi
import numpy as np, os
for name,fn in [('D','DejaVuSans.ttf'),('DB','DejaVuSans-Bold.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+fn))
pdfmetrics.registerFontFamily('D',normal='D',bold='DB',italic='D',boldItalic='DB')
OUT='output/pdf/Physics-Ecosystem-R5-Chapter-1-Trilogy-Design-Proof.pdf'
c=canvas.Canvas(OUT,pagesize=A4)
c.setTitle('Physics Ecosystem R5 - Chapter 1 Trilogy Design Proof');c.setAuthor('Physics Ecosystem - proposed editorial proof')
W,H=A4
M=44; CW=W-M*2
INK='#142633'; MUT='#526572'; RULE='#DCE4E8'; BG='#F4F7F8'
pal={'0893':('#125C48','#E8F3ED'),'0625':('#175C85','#E8F2F7'),'9702':('#34376A','#EFF0F9'),'proof':('#263A48','#F0F3F5')}
page=0; code='proof'; subject=''
def col(x):return HexColor(x)
def box(x,top,w,h,fill,stroke=None,r=7):
 c.setFillColor(col(fill)); c.setStrokeColor(col(stroke or fill)); c.roundRect(x,H-top-h,w,h,r,fill=1,stroke=int(bool(stroke)))
def line(x1,t1,x2,t2,color=RULE,width=1):
 c.setStrokeColor(col(color)); c.setLineWidth(width); c.line(x1,H-t1,x2,H-t2)
def txt(x,t,s,size=10,color=INK,bold=False):
 c.setFillColor(col(color)); c.setFont('DB' if bold else 'D',size);c.drawString(x,H-t-size,s)
def p(x,t,s,w=CW,size=11,leading=None,color=INK,bold=False):
 st=ParagraphStyle('x',fontName='DB' if bold else 'D',fontSize=size,leading=leading or size*1.38,textColor=col(color),spaceAfter=0,allowWidows=0,allowOrphans=0)
 a=Paragraph(s,st); aw,ah=a.wrap(w,1000);a.drawOn(c,x,H-t-ah);return t+ah
def heading(t,s):return p(M,t,s,size=15,bold=True,color=pal[code][0])+9
def label(x,t,s):txt(x,t,s,9,pal[code][0],True)
def block(t,title,body,fill=None):
 h0= len(body)
 st=ParagraphStyle('b',fontName='D',fontSize=10.9,leading=15,textColor=col(INK))
 q=Paragraph(body,st);w,h=q.wrap(CW-28,1000)
 box(M,t,CW,h+45,fill or pal[code][1]);txt(M+14,t+9,title,11,pal[code][0],True);q.drawOn(c,M+14,H-t-30-h)
 return t+h+56
def start(k,name,section,title,sub):
 global page,code,subject
 page+=1;code=k;subject=name
 accent,tint=pal[k]
 c.setFillColor(col(accent));c.rect(0,H-39,W,39,fill=1,stroke=0)
 txt(M,12,'PHYSICS ECOSYSTEM  /  '+name,10,'#FFFFFF',True)
 c.setFillColor(white);c.setFont('D',8);c.drawRightString(W-M,H-23,'R5 DESIGN PROOF')
 txt(M,57,section.upper(),9,accent,True)
 t=p(M,76,title,size=25,bold=True,leading=30)+8
 t=p(M,t,sub,size=11,leading=15,color=MUT)+19
 return t
def end():
 line(M,795,W-M,795)
 txt(M,803,'Chapter 1 prototype • review edition • not for publication',8,MUT)
 c.setFont('DB',9);c.setFillColor(col(pal[code][0]));c.drawRightString(W-M,H-812,str(page).zfill(2))
 c.showPage()
def table(t,headers,rows,widths,sizes=10.2):
 x=M;hhead=30
 box(x,t,CW,hhead,pal[code][0],r=0)
 for i,(hd,w) in enumerate(zip(headers,widths)):
  p(x+8,t+7,hd,w-16,9.4,11,'#FFFFFF',True);x+=w
 t+=hhead
 for j,row in enumerate(rows):
  heights=[]
  for s,w in zip(row,widths):
   z=Paragraph(s,ParagraphStyle('r',fontName='D',fontSize=sizes,leading=sizes*1.28))
   _,h=z.wrap(w-16,1000);heights.append(h)
  rh=max(heights)+15
  box(M,t,CW,rh,'#F2F6F7' if j%2==0 else '#FFFFFF',r=0)
  x=M
  for s,w in zip(row,widths):
   p(x+8,t+7,s,w-16,sizes,sizes*1.28);x+=w
  line(M,t+rh,W-M,t+rh)
  t+=rh
 return t+12
def tasks(t,arr):
 for title,body in arr:
  t=p(M,t,title,size=11.2,bold=True,color=pal[code][0])+4
  t=p(M,t,body,size=10.7,leading=14.5)+11
 return t
def circle(x,t,r,fill,stroke=None):
 c.setFillColor(col(fill));c.setStrokeColor(col(stroke or fill));c.circle(x,H-t,r,fill=1,stroke=int(bool(stroke)))
def ellipse(x,y,w,h,fill,stroke=None):
 c.setFillColor(col(fill));c.setStrokeColor(col(stroke or fill));c.ellipse(x,H-y-h,x+w,H-y,fill=1,stroke=int(bool(stroke)))
def dotnum(x,t,n):
 circle(x,t,7,'#FFFFFF',pal[code][0]);c.setFont('DB',8);c.setFillColor(col(pal[code][0]));c.drawCentredString(x,H-t-2.6,str(n))
def arrow(x1,t1,x2,t2,color='#175C85',width=1.6):
 line(x1,t1,x2,t2,color,width)
 a=np.arctan2(t2-t1,x2-x1);l=8
 for k in [-.48,.48]:line(x2,t2,x2-l*cos(a+k),t2-l*sin(a+k),color,width)
def gridplot(x,t,w,h,xs,ys,xmax,ymax,xlab,ylab,err=None,fit=None,color='#34376A'):
 for iv in range(6):
  xx=x+w*iv/5; yy=t+h-h*iv/5
  line(xx,t,xx,t+h,'#DCE4E8',.6);line(x,yy,x+w,yy,'#DCE4E8',.6)
  txt(xx-7,t+h+6,format(xmax*iv/5,'.2g'),8,MUT);txt(x-27,yy-5,format(ymax*iv/5,'.2g'),8,MUT)
 line(x,t,x,t+h,INK,1);line(x,t+h,x+w,t+h,INK,1)
 txt(x+w/2-40,t+h+23,xlab,9,MUT,True);txt(x-26,t-19,ylab,9,MUT,True)
 if fit is not None:
  k,b=fit; line(x,t+h-h*b/ymax,x+w,t+h-h*(k*xmax+b)/ymax,color,1.4)
 for i,(a,b) in enumerate(zip(xs,ys)):
  xx=x+w*a/xmax; yy=t+h-h*b/ymax
  if err:
   ep=h*err/ymax;line(xx,yy-ep,xx,yy+ep,color,1.1);line(xx-4,yy-ep,xx+4,yy-ep,color,1);line(xx-4,yy+ep,xx+4,yy+ep,color,1)
  circle(xx,yy,3,color)
# overview
t=start('proof','TRILOGY','EDITORIAL COMPARISON','A chapter that teaches thinking','Three working prototypes. English student-facing content; all illustrative measurements are synthetic unless stated.')
t=p(M,t,'What will change?',size=19,bold=True)+12
t=table(t,['Current chapter / locator','R5 transformation'],[
 ('<b>0893</b> Cells, Microorganisms &amp; Classification<br/>Master pp. 7–16','Structure → evidence → classification. Correct overgeneralised cell model and make inquiry concrete.'),
 ('<b>0625</b> Physical Quantities<br/>Ch. 01 modular PDF pp. 1–18','Instrument choice → repeated measurements → critique. Correct exact-SHM wording; distinguish Core and Supplement.'),
 ('<b>9702</b> Physical Quantities &amp; Units<br/>Master pp. 9–21','Quantity → calibrated measurement → uncertainty → model validation. Distinguish AS skills from A Level extension.')],[CW*.45,CW*.55])
t=heading(t,'Design decisions')
t=p(M,t,'A readable editorial grid, three subject palettes, generous spacing, large vector diagrams, data with units, visible worked reasoning, goal-linked activities, and a clear distinction between science facts, idealised models and synthetic data. No decorative badge overload. Figures are drawn programmatically and checked for conceptual accuracy.',size=11.4)+12
t=block(t,'Editorial status','This is a 12-page student-facing sample (four pages per title), not a complete replacement for all 10/18/13 baseline chapter pages. The existing full scope, syllabus mapping, assessment bank, teacher keys, branding and publication gates must be preserved and reviewed. Original book files and flipbooks remain unchanged.')
t=p(M,t,'Baseline sources: 0893 Student Book v5.0 R4; 0625 public flipbook Chapter 01; 9702 Student Book v4.0 R4. Refer to the R5 audit, SDG progression and PELA documents in the repository. Prototype not an official Cambridge resource.',size=9,color=MUT)
end()
# 0893 page 1
t=start('0893','SCIENCE CHECKPOINT','CHAPTER 01 / CONCEPT','Cells: small structures, big functions','Why can a green leaf capture light while a root hair cell absorbs water?')
t=block(t,'Learning intentions','Recognise common cell structures; explain the link between structure and function; compare typical plant and animal cells without assuming all cells are identical.')
t=heading(t,'Two typical eukaryotic cells')
# cell drawings two schematic diagrams
base=t; accent=pal[code][0]
box(M,base,CW,214,'#F4F8F5')
txt(M+22,base+9,'Typical animal cell',11,accent,True);txt(M+280,base+9,'Typical green plant cell',11,accent,True)
# animal ellipse, nucleus, mito
ellipse(M+37,base+43,174,133,'#F0DCCE','#845745')
ellipse(M+103,base+83,53,45,'#BEA6D0','#715B84')
ellipse(M+61,base+114,35,16,'#DE8A4D','#9B552E')
ellipse(M+156,base+72,30,15,'#DE8A4D','#9B552E')
dotnum(M+130,base+105,1);line(M+42,base+64,M+57,base+71,'#125C48',.8);dotnum(M+42,base+64,2);dotnum(M+87,base+104,3);dotnum(M+78,base+122,4)
# plant wall/membrane gap
box(M+285,base+42,175,137,'#96B78B','#34613F',r=10)
box(M+293,base+50,159,121,'#EEF5D7','#407447',r=6)
box(M+320,base+65,104,87,'#BFE3EA','#6099A4',r=8)
ellipse(M+298,base+139,30,24,'#BEA6D0','#715B84')
for dx,dy in [(303,62),(438,83),(437,133),(305,104)]:
 ellipse(M+dx,base+dy,11,26,'#4A9861','#2B653A')
ellipse(M+385,base+154,28,12,'#DE8A4D','#9B552E')
line(M+276,base+43,M+285,base+54,'#125C48',.8);line(M+315,base+32,M+315,base+50,'#125C48',.8)
for x,y,n in [(313,150,1),(315,32,2),(430,56,3),(398,161,4),(276,43,5),(443,96,6),(372,108,7)]:dotnum(M+x,base+y,n)
txt(M+14,base+190,'Schematic cross-sections • not to scale • numbers match the key below',9,MUT)
t=base+222
t=table(t,['Shared in these examples','In the green plant example'],[
 ('1 Nucleus: genetic material<br/>2 Cell membrane: controls exchange<br/>3 Cytoplasm: many chemical reactions<br/>4 Mitochondria: aerobic respiration','5 Cell wall: support<br/>6 Chloroplasts: photosynthesis<br/>7 Large vacuole: helps maintain turgor')],[CW*.53,CW*.47],10.6)
t=block(t,'Misconception clinic','Not all plant cells contain chloroplasts: most root hair cells do not. Some unicellular organisms have different cell structures. The pictures are typical models, not universal blueprints.')
t=p(M,t,'Quick check: Which structure helps a green leaf cell photosynthesise? Why does a root hair cell not need that structure for its main function?',size=10.7,bold=True)
end()
# 0893 page 2
t=start('0893','SCIENCE CHECKPOINT','CHAPTER 01 / INVESTIGATE','How do we know a cell is small?','A scale bar links an image to an actual size; a magnification label alone can change when the image is resized.')
t=heading(t,'Read a microscope model')
base=t;box(M,base,CW,188,'#EFF5EF')
# pseudo onion micrograph as illustrative tiles, mark scale line relative original size as reference illustrative map
for j in range(3):
 for i in range(5):
  xx=M+17+i*61; yy=base+15+j*49
  box(xx,yy,57,45,'#DCE9CF','#678A69',r=3)
  ellipse(xx+12,yy+10,15,14,'#B5AECF','#76698A')
# separate labels / attached scale; scale exactly 40mm in PDF for model actual 100 µm? use synthetic image lengths 20mm etc don't imply graphic true scale
txt(M+343,base+17,'Model image',11,accent,True)
p(M+343,base+40,'Cells repeat in a tissue. A microscope image is evidence of visible features, not every structure.',w=151,size=10.2)
line(M+22,base+164,M+79,base+164,INK,2.8);txt(M+26,base+168,'100 µm',8,MUT)
t=base+198
t=block(t,'Worked example • synthetic dimensions','A printed cell image measures 20 mm; its actual length is 40 µm. Convert image size: 20 mm = 20,000 µm. Magnification = 20,000 ÷ 40 = <b>×500</b>. Magnification has no unit. These given dimensions are separate from the schematic above.')
t=heading(t,'Inquiry: evidence and observation')
t=tasks(t,[('Stage 7 • observe','Use a teacher-approved prepared slide or supplied micrograph. Draw two visible features, label only what can reasonably be seen and include the scale.'),
 ('Stage 8 • compare','Measure three different cells from supplied scaled images. Repeat a reading. Report range and explain why cells of the same tissue may differ.'),
 ('Stage 9 • evaluate','Another student says the largest printed cell must be the largest real cell. What additional evidence is needed? State one limitation of the image.')])
t=p(M,t,'Safety: prepared slides or supplied images only; teacher supervision. Do not culture unknown microorganisms.',size=9.6,color=MUT)
end()
# 0893 p3
t=start('0893','SCIENCE CHECKPOINT','CHAPTER 01 / CLASSIFY','One cell, many cells, and the evidence of life','Classification is useful only when the criteria and evidence are clear.')
t=heading(t,'Organisation is not identical in every organism')
base=t;box(M,base,CW,126,'#F3F7F3')
# two pathways
circle(M+37,base+39,15,'#BFD9C1','#125C48');txt(M+63,base+21,'Unicellular organism',12,accent,True)
p(M+63,base+39,'One cell carries out the life processes.',w=425,size=10.5)
for i,wrd in enumerate(['Cells','Tissues','Organs','Systems']):
 x=M+12+i*125;box(x,base+79,105,32,'#D4E7D8',r=4);txt(x+11,base+88,wrd,10,accent,True)
 if i<3:arrow(x+105,base+95,x+123,base+95,accent)
t=base+137
t=p(M,t,'Multicellular organisms can have specialised cells and levels of organisation. MRS GREN helps describe characteristics of living organisms. Viruses are acellular and depend on host cells for replication; their classification challenges simple definitions of life. A biological species concept based on reproduction is useful for many sexually reproducing organisms but not universal.',size=11.1)+16
t=heading(t,'A two-choice key • model organisms')
t=table(t,['Observable feature','Next decision'],[
 ('Has visible legs?','Yes → go to 2. No → go to 3.'),
 ('2. Has six legs?','Yes → insect in this illustrative set. No → another-legged animal; seek further evidence.'),
 ('3. Has a segmented elongated body?','Yes → earthworm-like candidate. No → other candidate; this key is incomplete.')],[CW*.44,CW*.56])
t=block(t,'Think like a scientist','A key is valid for its intended set of organisms. It does not identify every possible organism in nature. Use a source/image when features cannot be seen reliably.')
t=p(M,t,'Transfer: A microscope shows a moving single-celled organism. Does movement alone demonstrate that it is alive? Explain what additional evidence you would look for.',size=11,bold=True)
end()
# 0893 p4
t=start('0893','SCIENCE CHECKPOINT','CHAPTER 01 / PRACTICE','Show what you understand','Attempt independently before using the feedback. Original practice; not a past-paper reproduction.')
t=tasks(t,[('1 • recall [2]','Name the structure controlling what enters and leaves a cell. State one function of a nucleus.'),
 ('2 • mechanism [2]','A leaf cell has many chloroplasts. Explain how this feature helps the cell carry out its function.'),
 ('3 • application [3]','An image of a cell is 15 mm long; the actual cell is 30 µm long. Calculate its magnification; show the unit conversion.'),
 ('4 • evidence and classification [3]','A student says every living organism has tissues and organs. Give one counterexample and explain why this disproves the claim.')])
t=heading(t,'Feedback after attempting')
t=table(t,['Item','Expected evidence'],[('1','Cell membrane; contains genetic material and helps control cell activities.'),('2','Chloroplasts contain chlorophyll that absorbs light for photosynthesis.'),('3','15 mm = 15,000 µm; 15,000 ÷ 30 = ×500 (dimensionless).'),('4','A unicellular organism carries out life processes in one cell; tissues/organs are not universal.')],[75,CW-75],10.6)
t=block(t,'Transfer mission • science and life','Use the cell model to explain why green leaf tissue and root hair tissue have different functions. Use one labelled diagram, a claim, evidence from the cell model, a reason and one limitation. This can link to sustainable agriculture (SDG 2) without implying plant growth alone solves hunger.')
t=p(M,t,'Self-check: I can explain a relationship, not only recite a label. If unsure, return to the comparison diagram and attempt a different example tomorrow.',size=10.1,color=MUT)
end()
# 0625 p1
t=start('0625','IGCSE PHYSICS','CHAPTER 01 / MEASUREMENT','Every number has a method','A length is not simply a number: the instrument, scale, units and reading technique matter.')
t=heading(t,'Choose an instrument for the task')
t=table(t,['Quantity','Instrument / illustrative resolution','Reason'],[
 ('Desk length','Metre rule / 1 mm','Range is suitable for long lengths.'),
 ('Wire diameter','Micrometer / 0.01 mm','Small divisions for a small thickness.'),
 ('Liquid volume','Measuring cylinder / 1 cm³','Read the meniscus at eye level.'),
 ('Short period','Clock or timer / stated resolution','Time multiples to reduce effect of timing scatter.')],[95,195,CW-290],10.3)
t=heading(t,'Read before you calculate')
base=t;box(M,base,CW,112,'#EEF5F8')
# ruler 0–5 cm, marks 1mm
x=M+32;y=base+44;step=8
for i in range(51):
 line(x+i*step,y,x+i*step,y+(17 if i%10==0 else 8),INK,.65 if i%10 else 1)
 if i%10==0:txt(x+i*step-3,y+21,str(i//10),9,INK)
line(x,y,x+400,y,INK)
box(x+80,base+21,256,17,'#8BB8CB','#175C85',r=2)
txt(x+80,base+6,'Object starts at 1.0 cm; ends at 4.2 cm',9,pal[code][0],True)
txt(x+410,y+21,'cm',9,INK)
t=base+123
t=block(t,'Worked example • ruler reading','Length = end reading − start reading = 4.2 cm − 1.0 cm = <b>3.2 cm</b>. A ruler need not start at zero if both positions are read correctly. Align the object and minimise parallax. Stated scale division is not a guarantee of accuracy.')
t=p(M,t,'Core task: choose a suitable instrument for the thickness of 100 sheets of paper. Explain why measuring the stack is better than measuring one sheet with a metre rule. Instrument examples beyond the exact syllabus are marked extension after objective verification.',size=10.7)
end()
# 0625 p2
t=start('0625','IGCSE PHYSICS','CHAPTER 01 / INVESTIGATE','Timing a period with reliable data','Why does timing many oscillations usually reduce the fractional effect of start/stop timing uncertainty?')
base=t;box(M,base,CW,167,'#EEF5F8')
# Equal time positions small angle exaggerated schematic; use theta=0.16cos phase, span with graphic length 165, angle only 9.17deg; dots very small; scale layout
cx=M+118;py=base+24;L=120;theta0=.16
circle(cx,py,4,pal[code][0])
for j,phase in enumerate(np.linspace(0,pi,9)):
 th=theta0*cos(phase)
 xx=cx+L*sin(th);yy=py+L*cos(th)
 line(cx,py,xx,yy,'#77A5BC',.7);circle(xx,yy,3,'#175C85')
line(cx,py,cx,py+L+10,'#B1BDC5',.7);txt(M+16,base+12,'Fixed pivot',9,pal[code][0],True);line(cx,py+L+2,cx+23,py+L+10,'#526572',.7);txt(cx+26,py+L+4,'Equilibrium',8,MUT)
p(M+220,base+20,'<b>Small-angle pendulum model</b><br/>Equal-time locations calculated with sinusoidal approximation; not exact motion at arbitrary angles.',w=275,size=11)
p(M+220,base+100,'A complete oscillation returns to the same position and direction.',w=275,size=10.5,color=MUT)
t=base+179
t=heading(t,'Synthetic dataset • 20 oscillations')
t=table(t,['Trial','1','2','3','Mean'],[('Time / s','32.4','32.6','32.5','32.5')],[CW*.32,CW*.17,CW*.17,CW*.17,CW*.17])
t=block(t,'Worked solution','Mean time = (32.4 + 32.6 + 32.5) ÷ 3 = 32.5 s. Period T = 32.5/20 = 1.625 s ≈ <b>1.63 s</b>. Count 20 full cycles. For similar start/stop timing uncertainty, dividing a longer measured interval by count reduces the uncertainty contribution per cycle.')
t=tasks(t,[('Core • practical reasoning','Why repeat readings? Why does taking the mean not remove a systematic timer error?'),
 ('Extension • model literacy','A sinusoidal pendulum approximation assumes small angles and negligible damping. Do not present the period formula as required Core knowledge unless the objective map confirms it.')])
t=p(M,t,'Safe teacher-approved apparatus or simulation. No unsupervised suspended heavy loads.',size=9.5,color=MUT)
end()
# 0625 p3
t=start('0625','IGCSE PHYSICS','CHAPTER 01 / REPRESENT','Scalars and vectors tell different stories','A distance tells how far. A displacement also gives a direction.')
t=heading(t,'A vector model for perpendicular motion')
base=t;box(M,base,CW,225,'#EEF5F8')
x=M+64; y=base+183;scale=37
for i in range(6):line(x+i*scale,base+27,x+i*scale,y,'#CFDEE5',.6)
for i in range(5):line(x,y-i*scale,x+5*scale,y-i*scale,'#CFDEE5',.6)
arrow(x,y,x+4*scale,y,'#175C85',2)
arrow(x+4*scale,y,x+4*scale,y-3*scale,'#0E786C',2)
arrow(x,y,x+4*scale,y-3*scale,'#C07423',2.4)
txt(x+45,y+6,'4.0 m east',9,'#175C85',True)
txt(x+4*scale+8,y-3*scale+35,'3.0 m north',9,'#0E786C',True)
txt(x+36,y-79,'5.0 m',10,'#C07423',True)
p(M+285,base+35,'<b>Resultant displacement</b><br/>√(4.0² + 3.0²) = 5.0 m<br/><br/>θ = tan⁻¹(3/4) = 37° north of east.',w=200,size=11)
p(M+285,base+154,'Grid scale: one square = 1 m. Vectors drawn to scale.',w=200,size=9.4,color=MUT)
t=base+237
t=block(t,'Misconception clinic','Total path distance = 7.0 m, but resultant displacement = 5.0 m north-east at 37° north of east. The vector depends on starting and ending positions, not the path length.')
t=tasks(t,[('Supplement • concept check','Identify the scalar in “speed 5 m s⁻¹” and why direction is needed to specify velocity. Follow the current objective map for assessed route.'),
 ('Supplement • transfer','A robot travels 8 m east, then 6 m south. Sketch a scaled vector diagram and calculate the resultant magnitude and direction.')])
t=p(M,t,'Feedback: 10 m, about 37° south of east. A vector answer needs magnitude and direction.',size=10.4,bold=True)
end()
# 0625 p4
t=start('0625','IGCSE PHYSICS','CHAPTER 01 / PRACTICE','Measurement decisions, not formula recall','Original practice. Route tags are proposed and must be confirmed against the authorised current syllabus.')
t=tasks(t,[('1 • Core / measurement [3]','A stack of 200 identical thin sheets is 24.0 mm thick. Calculate the thickness of one sheet. State why measuring a stack can reduce fractional reading error.'),
 ('2 • Core / practical [3]','A cylinder reading rises from 36.0 cm³ to 44.5 cm³ when an insoluble object is fully submerged. Find the object volume and one reading precaution.'),
 ('3 • Core / data [3]','Three times for 10 full oscillations are 14.8, 15.0 and 15.2 s. Find the mean time and period. Explain one limitation of these readings.'),
 ('4 • Supplement / vectors [4]','A displacement is 6.0 m west, then 8.0 m north. Draw a scale diagram and calculate magnitude and direction.')])
t=heading(t,'Feedback and reasoning')
t=table(t,['Item','Expected evidence'],[('1','24.0/200 = 0.120 mm. Stack gives larger measured length relative to fixed scale-reading uncertainty.'),('2','8.5 cm³; read the bottom of the water meniscus at eye level, cylinder level.'),('3','15.0 s; 1.50 s. Repeatability alone does not establish accuracy; timing bias or resolution may remain.'),('4','10 m; 53° north of west; correct head-to-tail vectors.')],[68,CW-68],10.2)
t=block(t,'Transfer mission • energy and access','Use a supplied low-voltage device dataset to decide which measurements are needed to compare performance fairly. State what you would hold constant and one limitation. Do not claim a device is better based on resolution alone.')
t=p(M,t,'Mastery test next lesson: choose a new measurement method, explain its limitation and solve a different vector problem.',size=9.8,color=MUT)
end()
# 9702 p1
t=start('9702','AS & A LEVEL PHYSICS','CHAPTER 01 / MODELS','Physical quantities: the language of models','Can an equation have the correct units but still describe the wrong physics?')
t=heading(t,'Quantity, unit, dimension')
t=table(t,['Quantity','SI unit','Base-unit expression'],[('Length','m','m'),('Mass','kg','kg'),('Time','s','s'),('Electric current','A','A'),('Thermodynamic temperature','K','K'),('Force','N','kg m s⁻²'),('Pressure','Pa','kg m⁻¹ s⁻²'),('Energy','J','kg m² s⁻²')],[CW*.41,CW*.24,CW*.35],10.0)
t=p(M,t,'The full SI has seven base quantities; this table highlights the five base quantities commonly used in the relevant AS physics objective. Amount of substance (mol) and luminous intensity (cd) are also SI base quantities. Verify scope and prefixes against the applicable syllabus.',size=10.4,color=MUT)+10
t=block(t,'Equation passport • model of a falling object','Candidate: v² = u² + 2as. Both sides have units m² s⁻². This is dimensionally homogeneous and applies to one-dimensional constant acceleration with a consistent sign reference. Correct dimensions alone do not establish the equation, numerical factors or applicability.')
t=heading(t,'Counterexample')
t=p(M,t,'v² = u² + 3as is also homogeneous, but it is not the stated kinematic relation. A dimensional test can reject some incorrect expressions; it cannot establish a physical law by itself.',size=11.1)+9
t=p(M,t,'AS practice: show that pressure × volume has the units of energy, then explain why matching units does not make all such products physically identical.',size=10.7,bold=True)
end()
# 9702 p2
t=start('9702','AS & A LEVEL PHYSICS','CHAPTER 01 / MEASUREMENT','Accuracy, precision and uncertainty','Reliable measurement requires both a calibrated method and an honest statement of uncertainty.')
t=heading(t,'Distinguish bias from scatter')
base=t; box(M,base,CW,126,'#F0F0F8')
for j,(title,pts) in enumerate([('Low bias, low scatter',[(1,0),(4,-3),(-3,3),(0,5)]),('Bias, low scatter',[(17,12),(20,13),(16,15),(21,16)]),('Greater scatter',[(-18,16),(16,14),(-14,-17),(20,-12)])]):
 cx=M+84+j*169;cy=base+52
 for r in [28,19,9]:circle(cx,cy,r,'#FDFDFF','#B9C0D5')
 circle(cx,cy,2,'#9EA7BD')
 for dx,dy in pts:circle(cx+dx,cy+dy,2.8,pal[code][0])
 p(cx-70,base+88,title,w=140,size=9.4,bold=True,color=pal[code][0])
t=base+136
t=heading(t,'Synthetic measurement • corrected diameter')
t=table(t,['Quantity','Value'],[('Raw reading','2.48 cm'),('Zero reading when closed','+0.02 cm'),('Corrected d','2.46 cm = 0.0246 m'),('Given combined absolute uncertainty','±0.02 cm = ±0.0002 m')],[CW*.59,CW*.41])
t=block(t,'Worked example • area of a circular cross-section','A = πd²/4 = 4.7529 × 10⁻⁴ m². Conservative first-order fractional uncertainty: ΔA/A ≈ 2Δd/d = 2(0.02/2.46) = 0.0163. Absolute uncertainty ≈ 7.7 × 10⁻⁶ m². Report <b>(4.75 ± 0.08) × 10⁻⁴ m²</b>. Retain unrounded intermediate values.')
t=p(M,t,'Assumptions: circular cross-section, uncertainty supplied for corrected diameter, small relative uncertainty. A correction removes an estimated bias, not all remaining uncertainty. This bound is not a stated statistical confidence interval.',size=10.4,color=MUT)
end()
# 9702 p3
t=start('9702','AS & A LEVEL PHYSICS','CHAPTER 01 / DATA','A graph is an argument','A fitted line is a model of data, not a guaranteed law. Synthetic spring dataset for graphical analysis.')
xs=np.array([.01,.02,.03,.04,.05]);ys=np.array([.42,.78,1.23,1.58,2.01]); k,b=np.polyfit(xs,ys,1)
t=table(t,['Extension x / m','0.01','0.02','0.03','0.04','0.05'],[('Force F / N','0.42','0.78','1.23','1.58','2.01')],[CW*.30]+[CW*.14]*5,9.8)
t=p(M,t,'Given vertical uncertainty ±0.06 N for each point; x uncertainty omitted for this stated illustration only.',size=9.7,color=MUT)+20
base=t;box(M,base,CW,243,'#F5F5FA');gridplot(M+46,base+27,CW-90,167,xs,ys,.05,2.5,'x / m','F / N',err=.06,fit=(k,b),color=pal[code][0])
t=base+255
t=block(t,'Numerical model and interpretation',f'Free-intercept least-squares fit gives F ≈ ({k:.1f} N m⁻¹)x + ({b:.3f} N). The slope estimates the spring constant in a linear elastic region. This result is a computational illustration, not an official hand-drawn marking method. Check the error bars and residuals before adopting a model.')
t=tasks(t,[('AS • graph reasoning','Choose two widely separated points on your drawn best-fit line; determine gradient in N m⁻¹. Why should the gradient triangle not simply join two nearby measurements?'),
 ('A Level practical extension','When the relevant task requires worst acceptable line, evaluate the range of valid gradients from stated uncertainty conventions. A non-zero intercept may reflect offset or model limitations; it does not uniquely establish a cause.')])
t=p(M,t,'No real spring measurement claimed. Use approved data/simulation or teacher-supervised apparatus.',size=9.2,color=MUT)
end()
# 9702 p4
t=start('9702','AS & A LEVEL PHYSICS','CHAPTER 01 / PRACTICE','Can your result survive a check?','Original questions for AS foundation; graph-method extensions mapped separately for the full A Level route.')
t=tasks(t,[('1 • dimensional analysis [3]','Given E = ½mv², derive the SI base units. Explain why dimensional agreement is necessary but insufficient to validate a formula.'),
 ('2 • vectors [4]','Forces of 12.0 N east and 5.0 N north act on the same object. Resolve the resultant magnitude and direction, with a diagram.'),
 ('3 • CRO reading [3]','A synthetic trace shows 2.0 cycles across 8.0 cm at 5.0 ms cm⁻¹. Peak-to-peak height is 4.0 cm at 0.50 V cm⁻¹. Calculate frequency and amplitude.'),
 ('4 • uncertainty and critique [4]','A rectangular area uses l = (0.200 ± 0.002) m and w = (0.100 ± 0.001) m. Estimate A and conservative first-order absolute uncertainty. An AI suggests the absolute uncertainties simply add in metres. Explain the error.')])
t=heading(t,'Independent solution checks')
t=table(t,['Item','Expected result and reasoning'],[('1','kg m² s⁻². Units cannot determine dimensionless constants or domain.'),('2','13.0 N; 23° north of east. Head-to-tail diagram with labelled axes.'),('3','40 ms total /2 = 20 ms; f = 50 Hz. Peak-to-peak 2.0 V; amplitude 1.0 V.'),('4','A = 0.0200 m², fractional bound ≈ 0.01 + 0.01 = 0.02; ΔA ≈ 0.0004 m². Adding metre uncertainties does not give area uncertainty.')],[68,CW-68],10.1)
t=block(t,'Research transfer • model validation','Compare two candidate explanations for an instrument offset using provided calibration data. Declare the model, uncertainty convention, one potential confounder and a testable follow-up. Grade scientific reasoning, not agreement with a preferred explanation.')
end()
c.save()
print(OUT,page)

```
