#!/bin/bash
# bitir.sh : parcalari birlestir + ses
S=/dev/shm/uf/s; O=${1:-/dev/shm/uf/nhfilm_1440p.mp4}; for f in $S/[0-9][0-9]_*.mp4; do echo "file '$f'"; done > $S/l.txt; wc -l < $S/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $S/l.txt -i /dev/shm/uf/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $O && ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames,duration:format=duration,size -of compact $O
