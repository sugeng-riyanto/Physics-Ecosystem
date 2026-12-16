"""Build two branded Full HD bookends using approved audio, without network or uploading."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAL = {"navy": "#151252", "mint": "#72F3A5", "amber": "#FFBD54", "white": "#F9FAFF"}

def font(size, bold=True):
    names = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
    for name in names:
        for path in (Path("C:/Windows/Fonts") / name, Path("/usr/share/fonts/truetype/dejavu") / name, Path(name)):
            try:
                return ImageFont.truetype(str(path), size)
            except OSError:
                pass
    return ImageFont.load_default(size=size)

def draw_card(data, section, target):
    opening = section == "opening"
    im = Image.new("RGB", (1920,1080), PAL["navy"])
    d = ImageDraw.Draw(im)
    def label(x, y, value, size, color="white", width=1400, bold=True):
        f = font(size, bold)
        while d.textlength(value, font=f) > width and size > 26:
            size -= 2
            f = font(size, bold)
        if d.textlength(value, font=f) > width:
            raise ValueError("Text too long for card: " + value)
        d.text((x,y), value, fill=PAL.get(color,color), font=f)
    for x in range(35,1920,90):
        d.line((x,0,x,1080), fill="#1F1B61",width=2)
    for y in range(35,1080,90):
        d.line((0,y,1920,y), fill="#1F1B61",width=2)
    d.rounded_rectangle((86,58,830,124),24,fill="#2B266F")
    label(108,75,"PLAYLAB ECOSYSTEM  /  ROBLOX STUDIO",27,"mint",690)
    label(86,168,"LEARNING OBJECTIVES" if opening else "CHECK YOUR OBJECTIVES",31,"amber")
    label(86,217,data["title"] if opening else "What did we build?",72)
    rows=data["objectives" if opening else "answers"]
    for i,(heading,body) in enumerate(rows):
        y=350+143*i
        d.rounded_rectangle((86,y,1280,y+117),24,fill="#27236C")
        d.rounded_rectangle((111,y+21,186,y+95),18,fill=PAL["mint"])
        label(134,y+38,str(i+1),34,"navy")
        label(214,y+14,heading,42,width=1020)
        label(214,y+66,body,32,"#E2E3FF",1020,False)
    d.rounded_rectangle((1330,350,1835,779),27,fill="#211C67")
    for j,(x,y,c,shadow) in enumerate([(1385,632,"mint","#2A9673"),(1515,550,"amber","#B67925"),(1645,467,"mint","#2A9673")]):
        d.polygon([(x,y),(x+85,y-43),(x+176,y-8),(x+94,y+37)],fill=PAL[c])
        d.polygon([(x,y),(x+94,y+37),(x+94,y+72),(x,y+34)],fill=shadow)
        d.polygon([(x+94,y+37),(x+176,y-8),(x+176,y+23),(x+94,y+72)],fill=shadow)
    d.arc((1430,517,1642,673),196,302,fill=PAL["white"],width=6)
    footer=data.get("opening_prompt","Watch one step, try it, then playtest.") if opening else data.get("closing_prompt","Thanks for watching. Subscribe to PlayLab Ecosystem.")
    label(88,852,footer,40,"mint",1720)
    label(88,998,"PLAYLAB ECOSYSTEM  •  LEARN BY BUILDING",24,"#C9C9F5")
    im.save(target)

def src(folder, name):
    p=(folder/name).resolve()
    if not p.is_relative_to(folder) or not p.is_file():
        raise ValueError("Missing private input in the project folder: " + name)
    return p

def make(folder):
    data=json.loads(src(folder,"cards.json").read_text(encoding="utf-8-sig"))
    for key in ("objectives","answers"):
        rows=data[key]
        if not isinstance(rows,list) or len(rows)!=3 or any(not isinstance(x,list) or len(x)!=2 or not all(isinstance(y,str) for y in x) for x in rows):
            raise ValueError(f"{key} must contain three [heading, detail] pairs")
    if not all(shutil.which(c) for c in ("ffmpeg","ffprobe")):
        raise ValueError("FFmpeg and ffprobe must be on PATH.")
    for sec, output in (("opening","intro.mp4"),("closing","outro.mp4")):
        dest=folder/output
        if dest.exists():
            raise FileExistsError(f"{dest.name} already exists. Rename it before rendering again.")
    with tempfile.TemporaryDirectory() as tmp:
        jobs=[]
        for sec, output in (("opening","intro.mp4"),("closing","outro.mp4")):
            a=src(folder,data[sec+"_audio"])
            t=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1",str(a)],text=True).strip())
            if not 1<=t<=75:
                raise ValueError(f"{sec} narration must last 1 to 75 seconds.")
            img=Path(tmp)/(sec+".png")
            draw_card(data,sec,img)
            staged=Path(tmp)/output
            subprocess.run(["ffmpeg","-v","error","-xerror","-y","-loop","1","-framerate","30","-i",str(img),"-i",str(a),"-map","0:v:0","-map","1:a:0","-t",f"{t+0.65:.3f}","-af","apad","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-ac","2","-ar","48000","-b:a","160k","-movflags","+faststart",str(staged)],check=True)
            jobs.append((staged,folder/output))
        for staged,dest in jobs:
            with staged.open("rb") as f, dest.open("xb") as target:
                shutil.copyfileobj(f,target)
            print(dest)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project_folder",type=Path)
    a=p.parse_args()
    try:
        make(a.project_folder.resolve())
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as e:
        print("Cannot render cards:",e,file=sys.stderr)
        raise SystemExit(1)
