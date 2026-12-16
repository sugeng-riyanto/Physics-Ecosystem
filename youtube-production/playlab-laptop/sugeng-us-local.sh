#!/usr/bin/env bash
set -euo pipefail
PIN=ab55923c27757c90cfcc407baa57dc25a7d25217
BASE="${SUGENG_RUNTIME:-$HOME/.local/share/sugeng-us-local}"
[[ "$BASE" = /* ]] || { echo 'SUGENG_RUNTIME must be an absolute path' >&2; exit 2; }
case "${1:-}" in
setup)
  command -v git >/dev/null; command -v ffmpeg >/dev/null
  mkdir -p "$BASE"
  [[ -d "$BASE/src/.git" ]] || git clone https://github.com/resemble-ai/chatterbox.git "$BASE/src"
  git -C "$BASE/src" checkout --detach "$PIN"
  [[ -z "$(git -C "$BASE/src" status --porcelain)" ]] || { echo 'Upstream checkout has local modifications' >&2; exit 2; }
  if ! [[ -x "$BASE/venv/bin/python" ]]; then
    if command -v python3.11 >/dev/null; then
      python3.11 -m venv "$BASE/venv"
    elif command -v uv >/dev/null; then
      uv python install 3.11
      uv venv --seed --python 3.11 "$BASE/venv"
    else
      echo 'Install Python 3.11 with venv, or uv, in WSL and run setup again.' >&2; exit 2
    fi
  fi
  "$BASE/venv/bin/python" -m pip install "$BASE/src"
  "$BASE/venv/bin/python" - "$BASE/nano" <<'PY'
from huggingface_hub import snapshot_download
import sys
snapshot_download(repo_id="ResembleAI/chatterbox-nano", revision="71ccd1d",
                  local_dir=sys.argv[1], allow_patterns=[
    "ve.safetensors", "s3gen_meanflow.safetensors", "t3_nano_v1.safetensors",
    "added_tokens.json", "merges.txt", "special_tokens_map.json",
    "tokenizer_config.json", "vocab.json"])
PY
  ;;
render)
  [[ $# -eq 4 ]] || { echo 'Usage: bash sugeng-us-local.sh render math|physics|playlab script.txt output.wav'; exit 2; }
  : "${SUGENG_REFERENCE:?Set to the approved personal reference outside the repository}"
  root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
  case "$(realpath "$SUGENG_REFERENCE")" in "$root"/*) echo 'Reference must be outside this checkout'; exit 2;; esac
  case "$(realpath -m "$4")" in "$root"/*) echo "Output must be outside this checkout"; exit 2;; esac
  [[ "$(git -C "$BASE/src" rev-parse HEAD)" == "$PIN" ]] && [[ -z "$(git -C "$BASE/src" status --porcelain)" ]] || { echo 'Unexpected upstream checkout'; exit 2; }
  export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_DATASETS_OFFLINE=1
  "$BASE/venv/bin/python" - "$BASE/nano" "$SUGENG_REFERENCE" "$2" "$3" "$4" <<'PY'
import os, random, sys, tempfile, subprocess, wave
from pathlib import Path
import numpy as np
import torch
from chatterbox.tts_turbo import ChatterboxTurboTTS
ckpt, reference, style, script, target = sys.argv[1:]
if style not in {"math", "physics", "playlab"}: raise SystemExit("Choose math, physics, or playlab; English only.")
out = Path(target)
if out.suffix.lower() != ".wav" or out.exists(): raise SystemExit("Choose a new .wav output path.")
lines = [x.strip() for x in Path(script).read_text(encoding="utf-8-sig").splitlines() if x.strip()]
if not lines or any(len(x.split()) > 45 for x in lines): raise SystemExit("Use one short English cue (up to 45 words) per line.")
torch.set_num_threads(4)
torch.set_num_interop_threads(1)
rate=24000
def ff(*args, **kwargs): return subprocess.run(["ffmpeg", "-hide_banner", "-v", "error", *map(str,args)],check=True,**kwargs)
with tempfile.TemporaryDirectory() as tmp:
    temp=Path(tmp)
    prompt=temp/"reference.wav"
    ff("-ss",1.1,"-i",reference,"-t",14,"-ac",1,"-ar",rate,"-c:a","pcm_s16le",prompt)
    with wave.open(str(prompt),"rb") as w:
        if w.getnframes() < 6 * rate: raise SystemExit("Approved recording segment too short.")
    model=ChatterboxTurboTTS.from_local(ckpt,"cpu",nano=True)
    model.prepare_conditionals(str(prompt))
    with wave.open(str(temp/"out.wav"),"wb") as output:
        output.setparams((1,2,rate,0,"NONE","not compressed"))
        for i,line in enumerate(lines):
            for seed in (709,662,756):
                torch.manual_seed(seed);random.seed(seed)
                with torch.inference_mode(): y=model.generate(line,temperature=.55).cpu().numpy().reshape(-1).astype(np.float32)
                if not y.size or not np.isfinite(y).all(): continue
                active=np.flatnonzero(np.abs(y)>max(.005,float(np.max(np.abs(y)))*.027))
                if len(active)<6000: continue
                y=y[max(0,active[0]-1900):min(len(y),active[-1]+2700)]
                sec=len(y)/rate;words=len(line.split())
                if not 81<words*60/sec<210: continue
                # Approved voice stays the same. Math pacing is the default across all branded tracks.
                speed=max(.89,min(1.04,sec/(words*60/134)))
                y=ff("-f","f32le","-ar",rate,"-ac",1,"-i","pipe:0","-af",f"atempo={speed:.5f},highpass=f=72,loudnorm=I=-17.3:TP=-2:LRA=7","-ar",rate,"-ac",1,"-f","s16le","pipe:1",input=y.tobytes(),stdout=subprocess.PIPE).stdout
                if not y: continue
                if i: output.writeframes(b"\0"*int(.4*rate)*2)
                output.writeframes(y); break
            else: raise SystemExit(f"Cue {i+1}: no suitable take; shorten the line and rerun.")
    with out.open("xb") as o:
        o.write((temp/"out.wav").read_bytes())
print("Local preview rendered. Listen and check pronunciation, identity, and timing before video QC.")
PY
  ;;
*) echo 'Usage: bash sugeng-us-local.sh setup | render math|physics|playlab script.txt output.wav'; exit 2;;
esac
