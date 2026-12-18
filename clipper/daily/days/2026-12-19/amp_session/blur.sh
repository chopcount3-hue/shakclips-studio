#!/bin/bash
# boxblur the burned-in chat panel in a source clip; audio copied. usage: blur.sh name x y w h
f=$WORK/clips/$1.mp4; [ -f $f.orig.mp4 ] || cp $f $f.orig.mp4
$FFMPEG -v error -y -i $f.orig.mp4 -filter_complex "[0:v]crop=$4:$5:$2:$3,boxblur=20:3[b];[0:v][b]overlay=$2:$3" -c:v libx264 -preset veryfast -crf 16 -c:a copy $f
echo blurred $1
