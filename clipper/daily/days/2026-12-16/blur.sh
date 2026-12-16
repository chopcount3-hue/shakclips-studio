#!/bin/bash
# boxblur the burned-in chat panel (x1540-1920, y0-330) in a source clip; audio copied
f=$WORK/clips/$1.mp4; [ -f $f.orig.mp4 ] || cp $f $f.orig.mp4
$FFMPEG -v error -y -i $f.orig.mp4 -filter_complex "[0:v]crop=380:330:1540:0,boxblur=20:3[b];[0:v][b]overlay=1540:0" -c:v libx264 -preset veryfast -crf 16 -c:a copy $f
echo blurred $1
