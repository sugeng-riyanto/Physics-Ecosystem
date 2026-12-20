from PIL import Image,ImageDraw,ImageFont
import math
W,H=1280,720
C={'bg':'#0b1d22','card':'#122c32','border':'#25484b','axis':'#c6dedb','grid':'#2b5051','white':'#f2faf7','mint':'#83ffd7','gold':'#ffc67c','dim':'#b5cbc8'}
import os
font=os.environ.get('DEJAVU_FONT_BASE','/usr/share/fonts/truetype/dejavu/DejaVuSans')
def f(s,b=False):return ImageFont.truetype(font+('-Bold' if b else '')+'.ttf',s)
def write(d,text,x,y,size,c='white',b=False,anc=None):d.text((x,y),text,font=f(size,b),fill=C.get(c,c),anchor=anc)
g=9.81;u=15/math.sqrt(2);tmax=u/g;T=2*tmax;R=u*T;h=u*tmax-.5*g*tmax**2
assert abs(R-22.9357798)<1e-6 and abs(h-5.73394495)<1e-6
assert abs(u-g*tmax)<1e-9 and abs(u*T-.5*g*T*T)<1e-9
def graph(complete):
 im=Image.new('RGB',(W,H),C['bg']);d=ImageDraw.Draw(im)
 write(d,'PHYSICS ECOSYSTEM  •  MOTION',52,34,20,'mint',1);write(d,'The equations behind the kick',49,71,45,'white',1)
 write(d,'15 m s⁻¹ at 45°  •  g = 9.81 m s⁻²  •  Ignore air resistance',52,132,23,'dim')
 for xy in [(50,183,738,643),(759,183,1228,643)]:d.rounded_rectangle(xy,23,fill=C['card'],outline=C['border'],width=2)
 write(d,'Height above launch / m',90,200,21,'dim',1)
 x0,y0=105,546; sx,sy=24.0,46
 def point(x,y):return (x0+sx*x,y0-sy*y)
 for i in range(0,7,2):
  yy=point(0,i)[1];d.line((x0-4,yy,point(24,i)[0],yy),fill=C['grid'],width=1);write(d,str(i),92,yy,16,'dim',False,'rm')
 for i in range(0,25,4):
  xx=point(i,0)[0];d.line((xx,y0+4,xx,point(i,6)[1]),fill=C['grid'],width=1);write(d,str(i),xx,568,17,'dim',False,'mm')
 d.line((x0,y0,point(24,0)[0],y0),fill=C['axis'],width=2);d.line((x0,y0,*point(0,6.4)),fill=C['axis'],width=2)
 write(d,'Horizontal distance / m',386,609,21,'dim',1,'mm')
 pts=[point(R*j/180, R*j/180-g/225*(R*j/180)**2) for j in range(181)]
 d.line(pts,fill=C['mint'],width=5,joint='curve')
 p=point(R/2,h);d.line((p[0],p[1]+6,p[0],y0),fill=C['border'],width=3)
 for xy,c in [(point(0,0),'mint'),(p,'gold'),(point(R,0),'mint')]:
  x,y=xy;d.ellipse((x-6,y-6,x+6,y+6),fill=C[c],outline=C['bg'],width=1)
 write(d,'APEX · 5.73 m',p[0],p[1]-19,20,'gold',1,'ms')
 write(d,'LAUNCH',x0+27,y0-13,14,'dim',1,'ls')
 write(d,'LAND · 22.94 m',point(R,0)[0]-26,y0-13,16,'mint',1,'rs')
 write(d,'POSITION AT TIME t',786,211,17,'mint',1)
 write(d,'x = (15 cos 45°) t ≈ 10.61t',785,249,23,'white',1)
 write(d,'y = (15 sin 45°) t − ½gt²',785,286,24)
 write(d,'  ≈ 10.61t − 4.905t²',785,320,24)
 d.line((789,364,1200,364),fill=C['border'],width=2)
 if complete:
  write(d,'WHY THE PATH IS A PARABOLA',786,386,16,'mint',1)
  write(d,'y = x − 0.0436x²',787,425,35,'white',1)
  write(d,'Apex: t ≈ 1.08 s,  vᵧ = 0',787,491,23,'gold',1)
  write(d,'Landing: t ≈ 2.16 s,  y = 0',787,535,23,'dim')
 else:
  write(d,'Try it: substitute t = 1.08 s.',786,414,24,'gold',1)
  write(d,'What height do you get?',786,456,23,'dim')
 write(d,'Use metres for x and y, and seconds for t. Launch and landing are at the same height.',50,675,18,'dim')
 return im
graph(False).save('equations-a.png');graph(True).save('equations-b.png')
# Captioned equations during the existing 3D footage, out of the path and footer.
for name,txt in [('flight','x(t) ≈ 10.61t   |   y(t) ≈ 10.61t − 4.905t²'),('peak','vᵧ ≈ 10.61 − 9.81t = 0   →   t ≈ 1.08 s'),('reach','x ≈ 10.61 × 2.1624 ≈ 22.94 m')]:
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);length=f(23,1).getlength(txt)
 d.rounded_rectangle((50,75,82+length,122),10,fill=(7,30,31,226),outline=(69,135,115,255),width=1)
 write(d,txt,65,84,23,'mint',1)
 im.save(name+'.png')
