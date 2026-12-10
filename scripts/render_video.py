#!/usr/bin/env python3
"""Offline Creator Studio renderer. All inputs are a validated server-side draft snapshot."""
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import wave

from PIL import Image, ImageDraw, ImageFont

os.umask(0o077)
job = Path(sys.argv[1])
W, H = 1280, 720
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
palette = ["#6df0c8", "#9ac9ff", "#ffc96e", "#f3a6dc", "#a2dd95"]

def atomic(name, data):
    tmp = job / (name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    tmp.replace(job / name)

def state(stage, **fields):
    atomic("state.json", {"stage": stage, **fields})

def clean(text):
    return " ".join(re.sub(r"\[[^\]]*\]", " ", str(text or "")).split())

def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)

def wrap(text, draw, f, width):
    lines, line = [], ""
    # Prevent large imported strings with no spaces from overflowing.
    for word in text.split():
        while draw.textlength(word, font=f) > width:
            n = max(1, int(len(word) * width / draw.textlength(word, font=f)) - 1)
            if line:
                lines.append(line)
                line = ""
            lines.append(word[:n])
            word = word[n:]
        nxt = (line + " " + word).strip()
        if draw.textlength(nxt, font=f) > width:
            lines.append(line)
            line = word
        else:
            line = nxt
    if line:
        lines.append(line)
    return lines

def fit(draw, text, xy, width, height, size, color, bold=False):
    step = 0
    for sz in range(size, 22, -2):
        f = font(sz, bold)
        lines = wrap(text, draw, f, width)
        step = int(sz * 1.31)
        if len(lines) * step <= height:
            break
    else:
        max_rows = max(1, height // step)
        lines = lines[:max_rows]
        if lines:
            lines[-1] = lines[-1].rstrip() + " …"
    for i, line in enumerate(lines):
        draw.text((xy[0], xy[1] + i * step), line, font=f, fill=color)

def slide(path, title, label, body, n, total, thumbnail=False):
    im = Image.new("RGB", (W, H), "#101a32")
    d = ImageDraw.Draw(im)
    accent = palette[n % len(palette)]
    for x in range(740, W, 48):
        d.line((x, 0, x, H), fill="#1e3150", width=1)
    for y in range(0, H, 48):
        d.line((760, y, W, y), fill="#1e3150", width=1)
    # Abstract motif, not a quantitative graph.
    for radius in (79, 111, 143):
        d.arc((1000-radius, 190-radius, 1000+radius, 190+radius), 190, 500, fill=accent, width=2)
    d.rounded_rectangle((64, 70, 930 if thumbnail else 1215, 648), 28, fill="#142645", outline="#2d456a", width=2)
    d.rounded_rectangle((100, 104, 390, 151), 14, fill=accent)
    d.text((120, 115), "PHYSICS ECOSYSTEM", font=font(22, True), fill="#101a32")
    d.text((105, 177), label.upper(), font=font(27, True), fill=accent)
    fit(d, title, (105, 225), 710 if thumbnail else 1050, 250 if thumbnail else 118,
        72 if thumbnail else 55, "#f4f7ff", True)
    fit(d, body, (105, 505 if thumbnail else 365), 700 if thumbnail else 1040, 70 if thumbnail else 210,
        35 if thumbnail else 41, "#e2edff")
    d.rounded_rectangle((106, 600, 815, 610), 5, fill="#43587a")
    d.rounded_rectangle((106, 600, 106 + int(709 * (n + 1) / total), 610), 5, fill=accent)
    if not thumbnail:
        d.text((950, 580), f"{n+1:02d} / {total:02d}", font=font(23), fill=accent)
    im.save(path, optimize=True)

def run(args, data=None):
    return subprocess.run(args, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True, timeout=420).stdout

def dur(path):
    with wave.open(str(path)) as w:
        return w.getnframes() / w.getframerate()

def timecode(seconds, sep="."):
    ms = max(0, round(seconds * 1000))
    return f"{ms//3600000:02d}:{(ms//60000)%60:02d}:{(ms//1000)%60:02d}{sep}{ms%1000:03d}"

def bounded(text, limit):
    return text.encode("utf-8")[:limit].decode("utf-8", "ignore").strip()

def main():
    state("preparing")
    if not all(shutil.which(x) for x in ("ffmpeg", "ffprobe", "espeak-ng")):
        raise RuntimeError("missing_dependencies")
    data = json.loads((job / "snapshot.json").read_text())
    plan = data["plan"]
    draft, lesson, sheet = (plan[x] for x in ("narration_draft", "lesson_quality", "worksheet"))
    lang = data["language"]
    idn = lang == "id"
    topic = data["topic"]
    solved = sheet.get("kind") == "worked_example"
    labels = (["Pembuka · Tujuan", "Isi · Konsep", "Isi · Coba sendiri",
               "Isi · Pembahasan" if solved else "Isi · Cara memeriksa", "Penutup · Kesimpulan"]
              if idn else ["Introduction · Objective", "Main · Concept", "Main · Try it",
               "Main · Reasoning" if solved else "Main · How to check", "Closing · Takeaway"])
    chapter_labels = ["Pembuka", "Isi", "Penutup"] if idn else ["Introduction", "Main", "Closing"]
    descriptions = [clean(draft["learning_goal"]), clean(draft["main"]),
                    clean(lesson["video_practice_prompt"]), clean(lesson["teacher_answer_or_criteria"]),
                    clean(draft["closing"])]
    # Use the precise focus question and answer from the worksheet, not a new generic substitute.
    built_in = plan.get("brief", {}).get("narration", {})
    is_scaffold = not all(clean(built_in.get(k)) for k in ("introduction", "main", "closing"))
    second = clean(draft["main"])
    if not built_in.get("main", "").strip():
        second = clean(sheet["scenario"]) + " " + second
    bridges = (["Sekarang, kita lihat buktinya.", "Coba gunakan ide itu pada soal ini.", "Mari cek alasannya."]
               if idn else ["Now let's look at the evidence.", "Try applying that idea to this question.", "Let's check the reasoning."])
    order = ("remember", "understand", "apply", "analyze", "evaluate", "create")
    primary = draft.get("bloom")
    rank = order.index(primary) if primary in order else order.index("apply")
    supporting = [(x.get("bloom"), clean(x.get("goal"))) for x in draft.get("supporting_goals", [])]
    before = [goal for bloom, goal in supporting if goal and bloom in order and order.index(bloom) < rank]
    after = [goal for bloom, goal in supporting if goal and bloom in order and order.index(bloom) > rank]
    if before:
        second = ("Mulai dari sini. " if idn else "Start with this. ") + " ".join(before) + " " + second
    answer = descriptions[3]
    if after:
        answer += (" Sekarang perluas gagasannya. " if idn else " Now take that one step further. ") + " ".join(after)
    spoken = [clean(draft["introduction"]), bridges[0] + " " + second,
              bridges[1] + " " + descriptions[2], bridges[2] + " " + answer, descriptions[4]]
    spoken = [bounded(x, 4500) for x in spoken]
    part_seconds = []
    timeline = []
    captions = ["WEBVTT", ""]
    now = 0.0
    state("narration")
    for i, text in enumerate(spoken):
        snd = job / f"audio-{i}.wav"
        run(["espeak-ng", "-v", lang, "-s", str([142, 145, 136, 140, 137][i]), "-w", str(snd), "--stdin"], (text or " ").encode())
        length = dur(snd)
        if not math.isfinite(length) or length <= 0:
            raise RuntimeError("bad_audio")
        hold = int(lesson.get("reveal_after_pause_seconds", 8)) if i == 2 else [1.15, 0.75, 0, 1.15, 1.5][i]
        total = math.ceil((length + hold) * 24) / 24
        timeline.append((now, labels[i]))
        words = text.split()
        if words:
            chunks = [words[a:a+10] for a in range(0, len(words), 10)]
            past = 0
            for part in chunks:
                left = now + length * past / len(words)
                past += len(part)
                right = now + length * past / len(words)
                captions.extend([f"{timecode(left)} --> {timecode(right)}", " ".join(part).replace("-->", "→").replace("&","&amp;").replace("<","&lt;"), ""])
        part_seconds.append(total)
        now += total
    if not 1 < now < 1200:
        raise RuntimeError("preview_duration")
    state("slides")
    for i, label in enumerate(labels):
        body = descriptions[i]
        if i == 1 and not built_in.get("main", "").strip():
            body = clean(sheet["scenario"])
        slide(job/f"slide-{i}.png", topic, label, bounded(body, 740), i, len(labels))
    slide(job/"thumbnail.jpg", topic, "Fisika" if idn else "Physics lesson",
          bounded(clean(draft["learning_goal"]), 95), 0, 5, thumbnail=True)
    (job/"captions.vtt").write_text("\n".join(captions) + "\n", encoding="utf-8")
    state("encoding")
    for i, length in enumerate(part_seconds):
        run(["ffmpeg","-y","-v","error","-threads","2","-loop","1","-framerate","24","-i",str(job/f"slide-{i}.png"),
             "-i",str(job/f"audio-{i}.wav"),"-af","apad","-t",str(length),"-c:v","libx264","-threads","2",
             "-preset","ultrafast","-crf","26","-pix_fmt","yuv420p","-c:a","aac","-ac","2","-ar","48000",
             str(job/f"part-{i}.mp4")])
    (job/"concat.txt").write_text("".join(f"file part-{i}.mp4\n" for i in range(len(labels))),encoding="utf-8")
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","1","-i",str(job/"concat.txt"),
         "-c","copy","-movflags","+faststart",str(job/"preview.mp4")])
    state("verification")
    checked=json.loads(run(["ffprobe","-v","error","-show_format","-show_streams","-of","json",str(job/"preview.mp4")]))
    measured=float(checked["format"]["duration"])
    if abs(measured-now)>2 or not {"audio","video"} <= {x["codec_type"] for x in checked["streams"]}:
        raise RuntimeError("invalid_render")
    if (job/"preview.mp4").stat().st_size > 40 * 1024 * 1024:
        raise RuntimeError("preview_size")
    with Image.open(job/"thumbnail.jpg") as th:
        assert th.size==(W,H)
        th.verify()
    chapters = []
    chapter_times = [int(timeline[i][0]) for i in (0,1,4)]
    for offset, label in zip(chapter_times,chapter_labels):
        t = int(offset)
        chapters.append(f"{t//60:02d}:{t%60:02d} {label}")
    # Only include navigation chapters that meet the platform's minimum length.
    chapter_ok=min(chapter_times[1]-chapter_times[0],chapter_times[2]-chapter_times[1],int(measured)-chapter_times[2])>=10
    description=bounded("\n".join([
        clean(plan["packaging"]["description"]),
        ("Tujuan belajar: " if idn else "Learning goal: ")+clean(lesson["learning_goal"]),
        ("Lanjutkan dengan worksheet pendamping. " if idn else "Continue with the companion worksheet. "),
        "", *([("Bab video" if idn else "Video chapters"), *chapters] if chapter_ok else []),
        str(plan.get("references",{}).get("official") or ""),
        str(plan.get("book_chapter",{}).get("reading_url") or ""),
    ]), 4700)
    title = clean(plan["packaging"]["title"])
    # Planning presets are not promises about the resulting spoken duration.
    title = re.sub(r" (?:in|dalam) [0-9]+ (?:minutes?|menit)$", "", title, flags=re.IGNORECASE)
    title=bounded(title,100).replace("<","").replace(">","").strip()
    description=description.replace("<","").replace(">","")
    tags=["Physics Ecosystem","Physics",("Fisika" if idn else "Physics lesson"),bounded(topic,75)]
    meta={"title":title or bounded(topic,95).replace("<","").replace(">",""),"description":description,"tags":tags,
          "duration_seconds":round(measured,2),"target_seconds":lesson["duration_target_seconds"],
          "default_language":lang,"narration":"system_espeak","scaffold":is_scaffold,"chapters":chapters if chapter_ok else [],"parts":chapter_labels}
    for i in range(len(labels)):
        for suffix in (f"audio-{i}.wav",f"part-{i}.mp4",f"slide-{i}.png"):
            (job/suffix).unlink(missing_ok=True)
    (job/"concat.txt").unlink(missing_ok=True)
    atomic("metadata.json",meta)
    state("ready", verified=True, metadata=meta)

try:
    main()
except Exception as exc:
    safe = str(exc) if str(exc) in {"missing_dependencies","preview_duration","preview_size"} else "render_error"
    state("failed", error=safe)
    print(str(exc),file=sys.stderr)
    raise SystemExit(1)
