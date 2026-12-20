#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for tool in blender ffmpeg ffprobe python3; do command -v "$tool" >/dev/null || { echo "Missing: $tool" >&2; exit 2; }; done
python3 -c 'import PIL'
export SOCCER_OUT="$PWD" XDG_CACHE_HOME="${XDG_CACHE_HOME:-$PWD/.cache}"
mkdir -p frames public "$XDG_CACHE_HOME"
if [[ "${1:-}" == --smoke ]]; then
 SOCCER_TEST=1 blender -b -t "${BLENDER_THREADS:-6}" -P field.py
 python3 equations.py
 test -s test.png && test -s equations-b.png
 exit
fi
if [[ "${1:-}" != --frames-ready ]]; then
 blender -b -t "${BLENDER_THREADS:-6}" -P field.py
fi
bash finish-local.sh
python3 equations.py
ffmpeg -y -v error -i Football-Parabola-3D-Preview.mp4 -i flight.png -i peak.png -i reach.png -filter_complex "[0:v]scale=1280:720:flags=lanczos,unsharp=5:5:.38:5:5:0[b];[b][1:v]overlay=enable='between(t,1.0,4.09)'[a];[a][2:v]overlay=enable='between(t,4.1,6.24)'[c];[c][3:v]overlay=enable='gte(t,9.35)'[v]" -map '[v]' -r 24 -c:v libx264 -threads 2 -crf 18 -pix_fmt yuv420p revised-3d.mp4
for i in a b; do
 duration=3; [[ "$i" == b ]] && duration=6
 ffmpeg -y -v error -loop 1 -i equations-$i.png -t "$duration" -r 24 -c:v libx264 -threads 2 -crf 18 -pix_fmt yuv420p chapter-$i.mp4
done
printf "file '%s'\nfile '%s'\nfile '%s'\n" revised-3d.mp4 chapter-a.mp4 chapter-b.mp4 > join-list
ffmpeg -y -v error -f concat -safe 0 -i join-list -c copy -movflags +faststart Football-Parabola-3D-Equations.mp4
ffmpeg -v error -xerror -i Football-Parabola-3D-Equations.mp4 -f null -
ffprobe -v error -show_entries format=duration:stream=width,height -of compact Football-Parabola-3D-Equations.mp4
