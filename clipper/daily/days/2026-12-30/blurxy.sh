#!/bin/bash
# blurxy.sh <clip> <x> <y> <w> <h> : boxblur a chat panel box anywhere; audio copied; source = .orig.mp4
f=$WORK/clips/$1.mp4; [ -f $f.orig.mp4 ] || cp $f $f.orig.mp4
$FFMPEG -v error -y -i $f.orig.mp4 -filter_complex "[0:v]crop=$4:$5:$2:$3,boxblur=20:3[b];[0:v][b]overlay=$2:$3" -c:v libx264 -preset ultrafast -crf 17 -c:a copy $f
echo blurred $1
