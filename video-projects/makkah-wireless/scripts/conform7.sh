#!/bin/bash
# Upscale (Real-ESRGAN general v3) + conform the generated shots. 24 fps source frames are played 1:1 at 30 fps, so motion stays judder-free.
S=$1; ONLY=" ${*:2} "; PY=$S/mg/bin/python; cd "$(dirname "$0")/.."
up(){ [[ "$ONLY" != "  " && "$ONLY" != *" $1 "* ]] && return; ffmpeg -v error -y -ss $3 -i media/ai/$2_src.mp4 -frames:v $4 -an -c:v libx264 -crf 8 $S/esr/s_$1.mp4
  $PY -I $S/esr/scripts/up.py $S/esr/s_$1.mp4 $S/esr/u_$1.mp4 $S/esr/gv3.pth | tail -1
  ffmpeg -v error -y -i $S/esr/u_$1.mp4 -vf "setpts=N/30/TB,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,$5format=yuv420p" -r 30 -c:v libx264 -crf 12 -preset medium media/v7_$1.mp4; echo "ok $1"; }
up wrench h10 0.2 36 "eq=gamma=1.08,"
up router h7 1.6 20 "eq=gamma=1.12,"
up gran h6 0.3 34 "eq=gamma=1.08,"
up family h2 2.0 34 "eq=gamma=1.10,"
