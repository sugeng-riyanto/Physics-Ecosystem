"""Prepare overlapping front and back cuts from one continuous artwork.
Both cuts are mapped to the original print proof's shared artwork coordinates.
No seam is painted or synthesized independently.
"""
from PIL import Image, ImageOps
from pathlib import Path
import numpy as np, sys
R=Path('r4/art')
for code,source in zip(sys.argv[1::2],sys.argv[2::2]):
    # The original flat-wrap has 17.008 pt overlap (bleed). Preserve it.
    W=2400; H=round(W*(850.3937 if code=='9702' else 603.7795)/1207.559)
    im=ImageOps.fit(Image.open(source).convert('RGB'),(W,H),method=Image.Resampling.LANCZOS,centering=(.5,.5))
    if code=='9702':
        # Shift artwork upward by 6.5% to retain the whole optical bench and
        # caliper above the existing footer, without warping any object.
        canvas=Image.new('RGB',(W,H),(9,29,43));canvas.paste(im,(0,-round(.065*H)));im=canvas
    # Darken the type area across the complete panorama in linear light.
    a=np.asarray(im,dtype=np.float32)/255
    lin=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
    y=np.arange(H)/(H-1)
    if code=='9702':
        t=np.clip((y-.29)/.27,0,1)
    else:
        t=np.clip((y-.15)/.38,0,1)
    t=t*t*(3-2*t)
    navy=np.array([9,29,43] if code=='9702' else [5,46,47])/255
    navy=np.where(navy<=.04045,navy/12.92,((navy+.055)/1.055)**2.4)
    alpha=(1-t)*(.88 if code=='9702' else 1.0)
    lin=lin*(1-alpha[:,None,None])+navy[None,None,:]*alpha[:,None,None]
    rgb=np.where(lin<=.0031308,12.92*lin,1.055*lin**(1/2.4)-.055)
    im=Image.fromarray(np.clip(np.round(rgb*255),0,255).astype(np.uint8))
    im.save(R/f'{code}-panorama.png',optimize=True)
    # Use same pixel coordinates in both halves. 612.28/1207.56 = 0.50704.
    cut=round(W*612.2835/1207.559); start=W-cut
    left=im.crop((0,0,cut,H));right=im.crop((start,0,W,H))
    # Shared overlap is exactly equal before PDF insertion.
    assert np.array_equal(np.array(left)[:,start:,:],np.array(right)[:,:cut-start,:])
    left.save(R/f'{code}-1.png',optimize=True);right.save(R/f'{code}-0.png',optimize=True)
    print(code,im.size,left.size,right.size,'verified overlap pixels',cut-start)
