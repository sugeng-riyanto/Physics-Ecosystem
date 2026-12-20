#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p public frames .cache
export HOME="$PWD" XDG_CACHE_HOME="$PWD/.cache" npm_config_cache="$PWD/.npm"
export SOCCER_OUT="$PWD"
blender -b -t 7 -P field.py >blender.log 2>&1
ffmpeg -y -v error -framerate 12 -i frames/frame-%04d.png -vf 'hqdn3d=2.4:2.1:2:1.6,scale=960:540:flags=lanczos,fps=20' -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p public/field.mp4
./node_modules/.bin/remotion render index.tsx FootballParabola Football-Parabola-3D.mp4 --concurrency=2 >remotion.log 2>&1
ffmpeg -v error -xerror -i Football-Parabola-3D.mp4 -f null -
