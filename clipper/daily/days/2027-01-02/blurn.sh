#!/bin/bash
# blurn.sh <clip> "x:y:w:h" ["x:y:w:h" ...] : boxblur several chat boxes in one pass; audio copied; source = .orig.mp4
source /home/claude/gtaday/env.sh
f=$WORK/clips/$1.mp4; [ -f $f.orig.mp4 ] || cp $f $f.orig.mp4; shift
fc=""; last="0:v"; i=0
for b in "$@"; do IFS=: read x y w h <<< "$b"
  fc="$fc[0:v]crop=$w:$h:$x:$y,boxblur=12:2[b$i];[$last][b$i]overlay=$x:$y[o$i];"; last="o$i"; i=$((i+1)); done
$FFMPEG -v error -y -i $f.orig.mp4 -filter_complex "${fc%;}" -map "[$last]" -map 0:a -c:v libx264 -preset ultrafast -crf 17 -c:a copy $f && echo blurred $(basename $f)
