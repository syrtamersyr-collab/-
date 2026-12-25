#!/bin/bash
# usage: five_qa.sh <reel> <frames_dir> <cover_seconds>   -> builds full + light files, cover and checks both
set -e; cd "$(dirname "$0")/.."; v=$1; f=$2; o=renders/five/makkah_$v.mp4; n=$(ls $f/f_*.jpg | wc -l); [ $n = 840 ] || { echo "frames $n"; exit 1; }
python3 scripts/five_music.py $v $f $o
c=$(printf %04d $(python3 -c "print(round($3*30))")); cp $f/f_$c.jpg renders/five/makkah_${v}_cover.jpg
for q in $o ${o%.mp4}_light.mp4; do ffprobe -v error -select_streams v -show_entries stream=codec_name,profile,pix_fmt,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 $q; ffmpeg -hide_banner -nostats -i $q -vf "scale=270:-2,blackdetect=d=0.05:pix_th=0.04:pic_th=0.995,freezedetect=n=0.0002:d=1.2" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_(start|end)|^ +I:|Peak:" | tr -s ' ' | sed "s/^/  /"; done
