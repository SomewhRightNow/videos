#!/bin/bash
# mix + mux + delivery checks for one Short. usage: finish_short.sh A|B|C [gap]
K=$1; B=/dev/shm/crawl1/S/$K; O=/dev/shm/crawl1/S/out; mkdir -p $O; T=/home/user/Filmler/_engine/tools; V=$O/crawl_short_$K.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $B/ov.mp4)
python3 $T/vo_mix.py --vo $B/vo.wav --music $B/bed.wav --dur $D --out $B/mix.wav --gap ${2:-13} > $O/mix_$K.txt 2>&1; echo "$K mix exit $?" >> $O/mix_$K.txt
L=$(ffmpeg -hide_banner -nostats -i $B/mix.wav -af ebur128=framelog=quiet -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
ffmpeg -y -v error -i $B/mix.wav -af "aresample=192000,volume=$(python3 -c "print(max(0,-13.8-($L)))")dB,alimiter=limit=0.82:attack=3:release=60:level=false,aresample=48000" $B/mix14.wav
ffmpeg -y -v error -i $B/ov.mp4 -i $B/mix14.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart -t $D $V || exit 1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py $V --platform youtube-shorts > $O/check_$K.txt 2>&1 &
ffmpeg -v info -i $V -vf "scale=360:-2,blackdetect=d=0.2:pix_th=0.06,freezedetect=n=0.0008:d=1.0" -an -f null - 2>&1 | grep -E "black_start|freeze_" > $O/black_$K.txt &
python3 $T/motion_audit.py $V > $O/motion_$K.txt 2>&1 &
python3 - $B > $O/cuts_$K.txt <<'PY' &
import subprocess, re, json, sys
B = sys.argv[1]; c = json.load(open(B + '/cuts.json')); r = subprocess.run(['ffmpeg', '-v', 'info', '-i', B + '/base.mp4', '-vf', "scale=202:-2,select='gt(scene,0.16)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
t = [float(x) for x in re.findall(r'pts_time:([\d.]+)', r)]; bad = [(x, round(min(abs(x - q) for q in c), 2)) for x in t if min(abs(x - q) for q in c) > 0.05]; print('peaks', len(t), 'planned', len(c) - 1, 'unplanned', bad)
PY
wait; echo "== $K"; tail -4 $O/mix_$K.txt; grep -iE "fail|warn|LUFS|peak|summary|pass" $O/check_$K.txt | head -14; tail -5 $O/motion_$K.txt; cat $O/black_$K.txt $O/cuts_$K.txt; ls -la $V | awk '{print $5}'
