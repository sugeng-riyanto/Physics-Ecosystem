#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p public
for n in $(seq 1 132); do printf -v f 'frames/frame-%04d.png' "$n"; test -s "$f"; done
if [[ -s end-wide.png ]]; then
 for n in $(seq 114 132); do printf -v f 'frames/frame-%04d.png' "$n"; cp end-wide.png "$f"; done
fi
python3 overlay.py
ffmpeg -y -v error -framerate 12 -i frames/frame-%04d.png -i public/kick.png -i public/apex.png -i public/land.png -i public/fall.png -filter_complex "[0:v]hqdn3d=2.4:2.1:2:1.6,scale=960:540:flags=lanczos,fps=20[bg];[bg][1:v]overlay=enable='lt(t,4.10)'[s1];[s1][2:v]overlay=enable='between(t,4.10,6.24)'[s2];[s2][4:v]overlay=enable='between(t,6.25,9.34)'[s3];[s3][3:v]overlay=enable='gte(t,9.35)'[v]" -map '[v]' -t 11 -c:v libx264 -preset fast -threads 2 -crf 18 -pix_fmt yuv420p -movflags +faststart Football-Parabola-3D-Preview.mp4
ffmpeg -v error -xerror -i Football-Parabola-3D-Preview.mp4 -f null -
