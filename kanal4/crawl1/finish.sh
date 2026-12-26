#!/bin/bash
# mux + all delivery checks in parallel. usage: finish.sh
B=/dev/shm/crawl1/L; O=/dev/shm/crawl1/out; mkdir -p $O; V=$O/crawl1.mp4; T=/home/user/Filmler/_engine/tools
ffmpeg -y -v error -i $B/ov_new.mp4 -i $B/mix14.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart -t 176.51 $V || exit 1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py $V --platform youtube > $O/check.txt 2>&1 &
python3 $T/motion_audit.py $V > $O/motion.txt 2>&1 &
ffmpeg -v info -i $V -vf "scale=640:-2,blackdetect=d=0.25:pix_th=0.06,freezedetect=n=0.0008:d=1.2" -an -f null - 2>&1 | grep -E "black_start|freeze_" > $O/black.txt &
wait
cat $O/check.txt | tail -24; echo ---; cat $O/motion.txt; echo --- black/freeze; cat $O/black.txt; ls -la $V | awk '{print $5}'; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 $V
