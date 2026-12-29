source /home/claude/gtaday/env.sh
cd /home/claude/gtaday
$FFMPEG -v error -y -i clips/agentw_2110.mp4 -ss 15 -i clips/agentw_2225.mp4 -filter_complex "[0:v]fps=60,format=yuv420p[v0];[1:v]fps=60,format=yuv420p,setpts=PTS-STARTPTS[v1];[1:a]asetpts=PTS-STARTPTS[a1];[v0][0:a][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset ultrafast -crf 18 -c:a aac -b:a 192k clips/agentdk_tmp.mp4 && mv clips/agentdk_tmp.mp4 clips/agentdk.mp4 && echo CONCATDONE
export WORK FFMPEG
bash blurw.sh agentdk 1430 490 240 && echo BLURDONE
