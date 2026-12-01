#!/bin/bash
cd /home/user/Filmler/msy_long; L=logs/hd2.log; echo start $(date +%H:%M) > $L
rm -rf clips_hd; ls gpuhd/clips | xargs -P 3 -I{} bash -c 'mkdir -p clips_hd/{}; ffmpeg -v error -y -framerate 16 -i gpuhd/clips/{}/f_%04d.jpg -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -q:v 2 clips_hd/{}/f_%03d.jpg'
echo clips $(date +%H:%M) >> $L
[ -d clips_sd ] || mv clips clips_sd; rm -rf clips; mv clips_hd clips
for i in 0 1 2 3; do python3 film.py part $i 4 >> logs/film.log 2>&1 & done; wait
python3 film.py concat 4 en >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal - The Baby Messi Bathed.mp4" --platform youtube > logs/check.log 2>&1
echo ENHD $(date +%H:%M) >> $L
/home/user/.ttsvenv/bin/python vo.py tr >> logs/vo.log 2>&1
python3 - <<'P'
import soundfile as sf, numpy as np, json
for i in range(len(json.load(open('lines.json')))):
    a, sr = sf.read(f'vo_tr/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; sf.write(f'vo_tr/{i}t.wav', a[max(0, nz[0] - 400): nz[-1] + 1200], sr)
P
python3 film.py mixonly >> logs/film.log 2>&1; echo TRDONE $(date +%H:%M) >> $L
