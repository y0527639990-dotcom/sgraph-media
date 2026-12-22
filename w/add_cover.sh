#!/bin/bash
# שימוש: add_cover.sh <video.mp4> <cover.jpg> <out.mp4>
V="$1"; C="$2"; O="$3"
read W H R <<<$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$V" | tr ',' ' ')
HASA=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$V" | head -1)
if [ -n "$HASA" ]; then
ffmpeg -v error -y -loop 1 -framerate "$R" -t 0.6 -i "$C" -f lavfi -t 0.6 -i anullsrc=r=44100:cl=stereo -i "$V" -filter_complex "[0:v]scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,setsar=1,format=yuv420p[c];[2:v]setsar=1,format=yuv420p[m];[2:a]aresample=44100,aformat=channel_layouts=stereo[ma];[c][1:a][m][ma]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -movflags +faststart "$O"
else
ffmpeg -v error -y -loop 1 -framerate "$R" -t 0.6 -i "$C" -i "$V" -filter_complex "[0:v]scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,setsar=1,format=yuv420p[c];[1:v]setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0[v]" -map "[v]" -c:v libx264 -preset veryfast -crf 20 -movflags +faststart "$O"
fi
