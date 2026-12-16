"""Assemble three approved local PlayLab clips into a full-HD review video."""
import argparse, json, shutil, subprocess, sys, tempfile
from fractions import Fraction
from pathlib import Path

def ff(*args, capture=False):
    return subprocess.run([str(x) for x in args], check=True, capture_output=capture, text=True).stdout

def probe(p):
    return json.loads(ff('ffprobe','-v','error','-show_streams','-show_format','-of','json',p,capture=True))

def verify(info, name):
    v=next((s for s in info['streams'] if s['codec_type']=='video'),None)
    a=next((s for s in info['streams'] if s['codec_type']=='audio'),None)
    if not v or not a or int(a.get('channels',0))<1:
        raise ValueError(f'{name}: video and audio tracks required.')
    if (v['width'],v['height'])!=(1920,1080) or Fraction(v['avg_frame_rate'])!=30:
        raise ValueError(f'{name}: native 1920x1080 at 30 fps required.')
    if any(s.get('rotation',0)%360 for s in v.get('side_data_list',[])) or v.get('sample_aspect_ratio','1:1') not in ('1:1','0:1','N/A'):
        raise ValueError(f'{name}: unrotated square pixels required.')
    seconds=float(v.get('duration') or info['format']['duration'])
    if not 0<seconds<86400: raise ValueError(f'{name}: invalid duration.')
    return seconds

def path_inside(root,name,suffix,read=True):
    p=Path(name)
    if p.is_absolute() or p.anchor or '..' in p.parts: raise ValueError(f'Unsafe project path: {name}')
    p=(root/p).resolve()
    if root not in p.parents or p.suffix.lower()!=suffix: raise ValueError(f'Expected {suffix} in project: {name}')
    if read and not p.is_file(): raise FileNotFoundError(p)
    return p

def render(manifest):
    root=manifest.resolve().parent
    spec=json.loads(manifest.read_text(encoding='utf-8-sig'))
    clips=[path_inside(root,spec[k],'.mp4') for k in ('intro','lesson','outro')]
    caps=path_inside(root,spec['captions'],'.srt') if spec.get('captions') else None
    out=path_inside(root,spec['output'],'.mp4',False)
    if out.exists(): raise FileExistsError(f'Output already exists: {out}')
    for tool in ('ffmpeg','ffprobe'):
        if not shutil.which(tool): raise FileNotFoundError(f'{tool} is missing from PATH.')
    durations=[verify(probe(p),p.name) for p in clips]
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.playlab-',dir=out.parent) as directory:
        tmp=Path(directory)/'preview.mp4'
        cmd=['ffmpeg','-v','error','-xerror','-nostdin','-y']
        for p in clips: cmd += ['-noautorotate','-i',p]
        if caps: cmd += ['-i',caps]
        filters=[]
        for i,duration in enumerate(durations):
            filters += [f'[{i}:v:0]setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p[v{i}]',f'[{i}:a:0]asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=duration={duration:.9f},asetpts=N/SR/TB[a{i}]']
        filters += ['[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]']
        cmd += ['-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-preset','fast','-crf','17','-c:a','aac','-b:a','192k','-movflags','+faststart','-map_metadata','-1']
        if caps: cmd += ['-map','3:s:0','-c:s','mov_text','-metadata:s:s:0','language=eng']
        ff(*cmd,tmp)
        info=probe(tmp)
        seconds=verify(info,'output')
        if abs(sum(durations)-seconds)>0.12: raise ValueError('Output duration differs from source timeline.')
        if caps and not any(s['codec_type']=='subtitle' for s in info['streams']): raise ValueError('Missing embedded captions.')
        ff('ffmpeg','-v','error','-xerror','-nostdin','-i',tmp,'-map','0:v:0','-map','0:a:0','-f','null','-')
        with tmp.open('rb') as src,out.open('xb') as dst:
            try: shutil.copyfileobj(src,dst)
            except BaseException:
                dst.close();out.unlink(missing_ok=True);raise
    print(f'PASS: 1920x1080, 30 fps, {seconds:.2f}s. Saved: {out}')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path)
    try: render(parser.parse_args().manifest)
    except (OSError,TypeError,ValueError,KeyError,ZeroDivisionError,subprocess.CalledProcessError) as exc:
        print(f'Render stopped: {exc}',file=sys.stderr);sys.exit(1)
