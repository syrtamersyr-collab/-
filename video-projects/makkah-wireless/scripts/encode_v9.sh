#!/bin/bash
# frames -> clips. usage: encode_v9.sh <scratch>
S=$1; cd "$(dirname "$0")/.."; e(){ ffmpeg -v error -y -framerate 30 -start_number $2 -i $S/v9/f/f_%04d.jpg -frames:v $3 -c:v libx264 -crf 11 -preset medium -pix_fmt yuv420p media/v9_$1.mp4; }
e a 0 136 & e b 135 106 & e c 240 61 & e d 300 96 & wait; e f 480 362
