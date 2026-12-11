# SPDX-License-Identifier: CC0-1.0
# Physics Ecosystem - "Lab Lift". Original procedural notes, no external samples.
import math,sys,wave
import numpy as np
sr=48000
out=sys.argv[1]
length=float(sys.argv[2]) if len(sys.argv)>2 else 16.0
mix=np.zeros(round(length*sr))
beat=60/110
def note(start, pitch, dur, a, tone='pl'):
 i=round(start*sr); n=min(round(dur*sr),len(mix)-i)
 if n<=0:return
 t=np.arange(n)/sr; base=2*np.pi*(440*2**((pitch-69)/12))*t
 attack=np.minimum(1,t/(.014 if tone=='pl' else .045)); release=np.minimum(1,np.maximum(0,dur-t)/.08)
 env=attack*release
 if tone=='pl': sig=(np.sin(base)+.22*np.sin(2*base)+.062*np.sin(3*base))*np.exp(-t*5)
 elif tone=='bass':sig=np.sin(base)+.13*np.sin(base*2);env*=np.exp(-t*2.9)
 else:sig=.75*np.sin(base)+.18*np.sin(base*2);env*=np.minimum(1,np.maximum(0,dur-t)/.22)
 mix[i:i+n]+=a*sig*env
def puff(start,seed,a,kick=False):
 i=round(start*sr);n=min(round(.11*sr),len(mix)-i)
 if n<=0:return
 t=np.arange(n)/sr
 if kick: s=np.sin(2*np.pi*(65*t+(1-np.exp(-38*t))*.85))*np.exp(-t*32)
 else:
  x=np.random.default_rng(seed).normal(0,.45,n)
  s=(x-np.r_[0,x[:-1]])*np.exp(-t*59)
 mix[i:i+n]+=a*s*np.minimum(1,t/.004)
chords=[(48,(60,64,67,74)),(45,(57,60,64,71)),(41,(57,60,65,69)),(43,(59,62,67,69))]
for b in range(int(length/(4*beat))+1):
 root,c=chords[b%4]; x=b*4*beat
 for key in c[:3]:note(x,key,3.7*beat,.024,'pad')
 for j in (0,2):note(x+j*beat,root,.70*beat,.17,'bass');puff(x+j*beat,b*10+j,.095,True)
 for j in (1,3):puff(x+j*beat,b*10+j,.028)
 for j,p in enumerate((c[0],c[2],c[1],c[3],c[2],c[1],c[2],c[3])):
  if j<7:note(x+(j*.5+.035*(j%2))*beat,p+12,.46*beat,.11 if j in (0,4) else .073)
t=np.arange(len(mix))/sr
mix*=np.minimum(1,t/.14)*np.minimum(1,np.maximum(0,length-t)/.58)
mix*=.48/max(1e-6,np.max(np.abs(mix)))
with wave.open(out,'wb') as o:
 o.setparams((1,2,sr,0,'NONE','not compressed'));o.writeframes((mix*32767).astype('<i2').tobytes())

