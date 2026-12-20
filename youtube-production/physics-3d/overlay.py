from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=960,540
import os
font=os.environ.get('DEJAVU_FONT_BASE','/usr/share/fonts/truetype/dejavu/DejaVuSans')
def face(s,b=False):
 return ImageFont.truetype(font+('-Bold' if b else '')+'.ttf',s)
def card(name,num,title,info):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 for y in range(H):
  a=round(max(0,1-y/135)*165+max(0,(y-367)/(H-367))*220)
  if a:d.line((0,y,W,y),fill=(6,20,19,a))
 d.text((39,29),'PHYSICS ECOSYSTEM',font=face(16,True),fill='#a4ffdf')
 d.text((920,30),'3D MODEL  •  SLOW MOTION',font=face(14,True),fill='#eafaf2',anchor='ra')
 d.text((40,427),num,font=face(14,True),fill='#a4ffdf')
 d.text((38,448),title,font=face(34,True),fill='white')
 d.text((40,493),info,font=face(19),fill='#edfbf4')
 im.save(Path('public')/(name+'.png'))
card('kick','01  /  THE KICK','What path will the ball follow?','Initial speed 15 m s⁻¹  •  Launch angle 45°')
card('apex','02  /  AT THE HIGHEST POINT','The ball is still moving forward.','Vertical speed = 0  •  Horizontal speed ≈ 10.6 m s⁻¹')
card('fall','03  /  THE DESCENT','Gravity changes vertical velocity.','Downward speed grows  •  Horizontal speed stays constant in this model')
card('land','04  /  FIRST CONTACT','About 22.9 m downfield','Flight time ≈ 2.16 s  •  Air resistance ignored')
