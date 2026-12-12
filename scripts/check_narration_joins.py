#!/usr/bin/env python3
"""Fail if audio leaks into declared silent chapter joins.

Usage:
    python scripts/check_narration_joins.py narration-only.mp4 timeline.json

Timeline: a JSON array of contiguous objects with "title", "start", "end",
and "audio_length" (seconds of source narration, before padding). Audit the
exported cut when there is no music, otherwise audit the narration-only stem.
Never lower the threshold to pass a mix: intentional ambience belongs on a
different stem. A PASS is not a substitute for listening and caption review.

Assembler rule: trim the source to its true chapter length *before* adding
silence. Two output -t flags do not express both operations: the latter can
extend the source read into the next chapter instead of padding with silence.
Keep the unaffected video and captions when repairing only an audio join.
"""
import argparse
from array import array
import json
import math
from pathlib import Path
import subprocess
import sys


def audit(media, timeline, guard=0.15, minimum=0.4, limit_dbfs=-45.0):
    if not (math.isfinite(guard) and guard >= 0 and math.isfinite(minimum) and minimum >= 0.1
            and math.isfinite(limit_dbfs) and limit_dbfs < 0):
        raise ValueError("invalid guard, minimum window, or threshold")
    chapters = json.loads(Path(timeline).read_text(encoding="utf-8"))
    if not isinstance(chapters, list) or len(chapters) < 2:
        raise ValueError("timeline needs at least two chapters")
    sr = 8000
    raw = subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(media),
        "-map", "0:a:0", "-af", "highpass=f=120,lowpass=f=3000",
        "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"
    ], check=True, stdout=subprocess.PIPE).stdout
    data = array("f")
    data.frombytes(raw)
    if sys.byteorder != "little":
        data.byteswap()
    seconds = len(data) / sr
    ranges = []
    for chapter in chapters:
        start, end, audio_length = (float(chapter[k]) for k in ("start", "end", "audio_length"))
        if not (all(map(math.isfinite, (start, end, audio_length))) and
                0 <= start < start + audio_length <= end <= seconds + 0.05):
            raise ValueError(f"invalid chapter bounds: {chapter.get('title', '')}")
        if ranges and abs(start - ranges[-1][1]) > 0.05:
            raise ValueError("chapter windows must be contiguous")
        ranges.append((start, end, audio_length))
    result = []
    for i, ((start, _, audio_length), (next_start, _, _)) in enumerate(zip(ranges, ranges[1:]), 1):
        lo, hi = round((start + audio_length + guard) * sr), round((next_start - guard) * sr)
        label = chapters[i].get("title", f"chapter {i+1}")
        if hi - lo < math.ceil(minimum * sr):
            result.append({"before": label, "status": "INSUFFICIENT_WINDOW"})
            continue
        span = data[lo:hi]
        block = round(0.1 * sr)
        rms = max(math.sqrt(sum(v*v for v in span[j:j+block]) / len(span[j:j+block]))
                  for j in range(0, len(span), block) if len(span[j:j+block]) >= block // 2)
        db = 20 * math.log10(max(rms, 1e-12))
        result.append({"before": label, "window": [round(lo/sr, 3), round(hi/sr, 3)],
                       "max_100ms_dbfs": round(db, 1), "status": "PASS" if db <= limit_dbfs else "LEAK"})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("narration_only_media", type=Path)
    parser.add_argument("timeline_json", type=Path)
    parser.add_argument("--guard-seconds", type=float, default=0.15)
    parser.add_argument("--minimum-window", type=float, default=0.4)
    parser.add_argument("--limit-dbfs", type=float, default=-45)
    cfg = parser.parse_args()
    try:
        result = audit(cfg.narration_only_media, cfg.timeline_json, cfg.guard_seconds,
                       cfg.minimum_window, cfg.limit_dbfs)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"QA ERROR: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if all(row["status"] == "PASS" for row in result) else 1


if __name__ == "__main__":
    sys.exit(main())
