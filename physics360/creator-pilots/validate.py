"""Offline structural and ideal-model checks for the original draft experiments."""
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parent
data=json.loads((root/'experiments.json').read_text())
assert data['status']=='draft_for_scientific_review'
exps=data['experiments']
assert len(exps)==4 and len({e['id'] for e in exps})==4
for e in exps:
    for key in ('title','hook','objective','apparatus','safety','procedure','questions'):
        assert set(e[key])=={'en','id'} and all(e[key].values())
    assert len(e['procedure']['en'])==len(e['procedure']['id'])>=4
    assert len(e['questions']['en'])==len(e['questions']['id'])>=3
    assert set(e['levels'])=={'checkpoint_smp','igcse','as_a','ib_sl_hl','sma_osk'}
    assert e['virtual_lab']['data_label']=='modelled, not measured'
    assert 180<=e['video']['duration_seconds']<=600
    assert len(e['table_headers'])>=5
    assert all(e[k] for k in ('model','assumptions','uncertainty','evaluation'))
    svg=ET.parse(root/e['diagram']).getroot()
    assert svg.tag.endswith('svg') and 'viewBox' in svg.attrib
    assert not any(x.tag.endswith(('script','foreignObject')) for x in svg.iter())
    assert all('href' not in k for x in svg.iter() for k in x.attrib)
    d=e['virtual_lab']['model_example']
    if e['slug']=='pendulum': assert abs(d['T']-2*math.pi*math.sqrt(d['L']/d['g']))<0.001
    elif e['slug']=='hooke': assert math.isclose(d['x'],d['F']/d['k'])
    elif e['slug']=='moments': assert math.isclose(d['net'],d['F1']*d['d1']-d['F2']*d['d2'])
    elif e['slug']=='ohm': assert math.isclose(d['I'],d['V']/d['R'])
    print('PASS structural/ideal model:', e['id'],e['slug'])
print('4/4 draft experiments; human scientific, curriculum, safety and presentation approval still required.')

def rgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
def lum(h):
    v=[c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in rgb(h)]
    return sum(c*w for c,w in zip(v,(0.2126,0.7152,0.0722)))
def contrast(a,b):
    x,y=sorted((lum(a),lum(b)))
    return (y+0.05)/(x+0.05)
themes=json.loads((root/'themes.json').read_text())['themes']
assert len(themes)==12 and len({t['id'] for t in themes})==12
for t in themes:
    for role in ('foreground','accent'):
        assert contrast(t['background'],t[role])>=4.5,(t['id'],role)
print('12/12 theme foreground/accent contrast checks PASS (WCAG AA normal text); decorative colours require separate checks.')
