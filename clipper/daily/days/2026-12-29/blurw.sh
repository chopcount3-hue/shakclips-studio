#!/bin/bash
# usage: blurw.sh <clip> <x> <w> <h> : boxblur a burned-in chat panel at top-right (x..x+w, 0..h); audio copied
f=$WORK/clips/$1.mp4; [ -f $f.orig.mp4 ] || cp $f $f.orig.mp4
$FFMPEG -v error -y -i $f.orig.mp4 -filter_complex "[0:v]crop=$3:$4:$2:0,boxblur=20:3[b];[0:v][b]overlay=$2:0" -c:v libx264 -preset ultrafast -crf 17 -c:a copy $f
echo blurred $1
