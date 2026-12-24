#!/bin/bash
# frames -> clips. usage: encode_v8.sh <scratch>
S=$1; cd "$(dirname "$0")/.."; E="-c:v libx264 -crf 11 -preset medium -pix_fmt yuv420p"
e(){ ffmpeg -v error -y -framerate 30 -start_number $2 -i $S/v8/$1/f_%04d.jpg -frames:v $3 $E media/$4.mp4; }
e f 0 303 v8_space & e f 585 257 v8_out & e n 135 146 v8_night & wait
