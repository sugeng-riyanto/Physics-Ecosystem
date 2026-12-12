#!/usr/bin/env python3
"""Identical non-voice MP4 assembly smoke for Windows/WSL and cloud."""
import array
import json
import math
import pathlib
import re
import subprocess as sp
import sys
import wave

cmd = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "render-parity-output").resolve()
cmd.mkdir(parents=True, exist_ok=True)
def run(*args):
    return sp.check_output([str(a) for a in args], cwd=cmd)
width, height, rate = 1920, 1080, 48000
colors = [(16, 35, 62), (0, 124, 131), (246, 162, 60), (244, 250, 252)]
for name, reverse in (("opening", False), ("answer", True)):
    swatches = colors[::-1] if reverse else colors
    line = b"".join(bytes(c) * (width // 4) for c in swatches)
    (cmd / (name + ".ppm")).write_bytes(f"P6\n{width} {height}\n255\n".encode() + line * height)
with wave.open(str(cmd / "cue.wav"), "wb") as f:
    f.setparams((1, 2, rate, 0, "NONE", ""))
    samples = array.array("h", (int(8270 * math.sin(2 * math.pi * 440 * n / rate))
                               if 0.12 <= n/rate <= 0.72 or 1.2 <= n/rate <= 1.8 else 0
                               for n in range(rate * 2)))
    if sys.byteorder != "little":
        samples.byteswap()
    f.writeframes(samples.tobytes())
(cmd / "cue.srt").write_bytes(b"1\n00:00:00,150 --> 00:00:00,750\nPREDICT\n\n2\n00:00:01,200 --> 00:00:01,800\nREVEAL\n")
(cmd / "shots.txt").write_bytes(b"file opening.ppm\nduration 1\nfile answer.ppm\nduration 1\nfile answer.ppm\n")
run("ffmpeg", "-nostdin", "-hide_banner", "-v", "error", "-y",
    "-loop", "1", "-framerate", "30", "-t", "1", "-i", "opening.ppm",
    "-loop", "1", "-framerate", "30", "-t", "1", "-i", "answer.ppm", "-i", "cue.wav", "-i", "cue.srt",
    "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
    "-map", "[v]", "-map", "2:a", "-map", "3:s", "-t", "2",
    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-r", "30", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-ar", str(rate), "-ac", "1", "-b:a", "128k", "-c:s", "mov_text",
    "-metadata:s:s:0", "language=eng", "-movflags", "+faststart", "fixture.mp4")
meta = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", "fixture.mp4"))
streams = {s["codec_type"]: s for s in meta["streams"]}
vi, au, su = (streams[k] for k in ("video", "audio", "subtitle"))
checks = {
    "media": (vi["codec_name"], vi["width"], vi["height"], vi["avg_frame_rate"], vi["pix_fmt"],
              au["codec_name"], au["sample_rate"], su["codec_name"]) ==
             ("h264",width,height,"30/1","yuv420p","aac",str(rate),"mov_text"),
    "duration": abs(float(meta["format"]["duration"]) - 2) <= .05 and abs(float(vi["duration"]) - 2) <= .05,
}
run("ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", "fixture.mp4", "-f", "null", "-")
checks["full_decode"] = True
max_error = 0
for at, swatches in ((".25", colors), ("1.25", colors[::-1])):
    rgb = run("ffmpeg","-nostdin","-v","error","-ss","0" + at if at.startswith(".") else at,
              "-i","fixture.mp4","-frames:v","1","-pix_fmt","rgb24","-f","rawvideo","-")
    if len(rgb) != width * height * 3:
        raise RuntimeError(f"Missing decoded video frame at {at}s")
    for i, expected in enumerate(swatches):
        p = (height // 2 * width + (2*i+1) * width//8) * 3
        max_error = max(max_error, *(abs(a-b) for a,b in zip(rgb[p:p+3], expected)))
checks["visual"] = max_error <= 6
pcm = array.array("h")
pcm.frombytes(run("ffmpeg","-nostdin","-v","error","-i","fixture.mp4","-vn","-f","s16le","-"))
if sys.byteorder != "little":
    pcm.byteswap()
def db(start,end):
    s=pcm[int(rate*start):int(rate*end)]
    return round(20*math.log10(max(1, math.sqrt(sum(n*n for n in s)/len(s)))/32768),2)
tone, pause = db(.25,.55), db(.85,1.05)
checks["audio_and_pause"] = -16 <= tone <= -14 and pause < -55
srt = run("ffmpeg","-nostdin","-v","error","-i","fixture.mp4","-map","0:s:0","-f","srt","-").decode()
checks["caption"] = re.findall(r"(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})\s+(\w+)",srt) == [
    ("00:00:00,150","00:00:00,750","PREDICT"),("00:00:01,200","00:00:01,800","REVEAL")]
result = {"checks": checks, "ffmpeg": run("ffmpeg","-version").decode().splitlines()[0].split()[2],
          "duration": float(meta["format"]["duration"]), "max_rgb_delta": max_error,
          "cue_dbfs": tone, "pause_dbfs": pause}
(cmd / "result.json").write_text(json.dumps(result,indent=2) + "\n")
print(json.dumps(result))
sys.exit(not all(checks.values()))
