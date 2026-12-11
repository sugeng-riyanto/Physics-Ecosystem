import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter
from matplotlib.patches import Polygon
from pathlib import Path
import argparse

PALETTES = {
    'motion': ('#F3F8FF', '#10284A', '#355883', '#ABE4F6', '#216B9E', '#B34D08'),
    'fluids': ('#F0FCF7', '#112F34', '#305953', '#A5E7D6', '#086B63', '#AD4B04'),
    'waves': ('#FAF5FF', '#2F214D', '#544376', '#DDD2FD', '#6346AB', '#A13660'),
    'thermal': ('#FFF8F0', '#3C251B', '#614735', '#FBDBC0', '#A34A29', '#17636B'),
    'circuits': ('#FFF9E7', '#262D38', '#425268', '#FCE397', '#27466E', '#983622'),
}
parser = argparse.ArgumentParser(description='Render the 12-second hydrostatics concept simulation.')
parser.add_argument('--theme', choices=PALETTES, default='fluids')
parser.add_argument('--output', type=Path, default=Path('SF-11-Simulasi-Tekanan.mp4'))
args = parser.parse_args()
bg, ink, secondary, fill, line_color, emphasis = PALETTES[args.theme]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':15,'text.color':ink,'axes.labelcolor':ink})
rho,g=1000,9.8
h=np.arange(5,21,5)/100
p=rho*g*h
assert np.allclose(p,[490,980,1470,1960])
f=plt.figure(figsize=(12.8,7.2),facecolor=bg)
f.text(.07,.91,'Tekanan hidrostatik: bentuk wadah atau kedalaman?',fontsize=22,weight='bold')
f.text(.07,.855,'FISIKA SMA FASE F  |  SF-11  •  Model air diam, kedua wadah terbuka',fontsize=12,color=secondary)
ax=f.add_axes([.07,.20,.42,.59]); bx=f.add_axes([.58,.20,.35,.57])
ax.set(xlim=(0,10),ylim=(4,29)); ax.axis('off')
for coords,name,center in [([(1,25),(1,6),(3.4,6),(3.4,25)],'A',2.2), ([(5.7,25),(6.8,6),(8.8,6),(9.8,25)],'B',7.75)]:
 ax.add_patch(Polygon(coords,closed=True,facecolor=fill,edgecolor=line_color,lw=2))
 ax.text(center,26.2,'Wadah '+name,ha='center',weight='bold')
ax.text(.2,25,'0',va='center'); ax.text(.05,7,'20 cm',va='center',fontsize=11)
d=ax.plot([1,9.8],[21,21],ls='--',color=line_color,lw=1.5)[0]
s=ax.scatter([2.2,7.75],[21,21],c=emphasis,s=110,zorder=5)
bx.set(xlim=(0,22),ylim=(0,2150),xlabel='Kedalaman h (cm)',ylabel='Tekanan relatif (Pa)')
bx.grid(alpha=.22)
line,=bx.plot([],[],color=line_color,lw=2)
dot=bx.scatter([],[],c=emphasis,s=55,zorder=5)
info=f.text(.08,.105,'',fontsize=17,weight='bold')
formula = f.text(.60,.10,'',fontsize=16,color=ink,weight='bold')
f.text(.08,.052,'Data simulasi, bukan pengukuran. Tekanan atmosfer tidak termasuk dalam angka di grafik.',fontsize=11,color=secondary)
def update(frame):
 j=min(frame//72,3)
 z=25-0.9*h[j]*100
 d.set_ydata([z,z]); s.set_offsets([[2.2,z],[7.75,z]])
 line.set_data(np.r_[0,h[:j+1]*100],np.r_[0,p[:j+1]])
 dot.set_offsets(np.column_stack((h[:j+1]*100,p[:j+1])))
 info.set_text(f'h = {h[j]*100:.0f} cm  •  A dan B masing-masing {p[j]:.0f} Pa')
 formula.set_text(r'$p-p_0=\rho gh=\mathrm{'+f'{p[j]:.0f}'+r'\ Pa}$')
 return d,s,line,dot,info,formula
anim=FuncAnimation(f,update,frames=288)
anim.save(args.output,writer=FFMpegWriter(fps=24,codec='libx264',extra_args=['-pix_fmt','yuv420p','-threads','2','-movflags','+faststart']),dpi=100)
