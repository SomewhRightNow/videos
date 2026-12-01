#!/bin/bash
# Fast finish: clips (parallel) + EN VO -> words -> 4-way parallel render -> EN video FIRST; then TR dub m4a.
cd /home/user/Filmler/msy_long; L=logs/finish.log; echo start $(date +%H:%M) > $L
python3 -c "from scenes import M; print('\n'.join(M))" | xargs -P 3 -I{} bash -c '[ $(ls clips/{} 2>/dev/null | wc -l) -gt 60 ] && exit 0; mkdir -p clips/{}; rm -f clips/{}/*.png; ffmpeg -v error -y -i mot/{}.avi -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" clips/{}/f_%03d.png; ffmpeg -v error -y -i mot/{}.avi -vf "select=not(mod(n\,8)),scale=300:-1,tile=7x1" -frames:v 1 mot/{}_sheet.jpg' &
/home/user/.ttsvenv/bin/python vo.py en > logs/vo.log 2>&1; echo voen $(date +%H:%M) >> $L
wait; echo clips $(date +%H:%M) >> $L
HF_HUB_OFFLINE=1 python3 vo.py words >> logs/vo.log 2>&1
python3 film.py stills > logs/film.log 2>&1; echo stills $(date +%H:%M) >> $L
for i in 0 1 2 3; do python3 film.py part $i 4 >> logs/film.log 2>&1 & done; wait
python3 film.py concat 4 en >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal - The Baby Messi Bathed.mp4" --platform youtube >> logs/film.log 2>&1
echo ENDONE $(date +%H:%M) >> $L
/home/user/.ttsvenv/bin/python vo.py tr >> logs/vo.log 2>&1
python3 - <<'P'
import soundfile as sf, numpy as np, json
for i in range(len(json.load(open('lines.json')))):
    a, sr = sf.read(f'vo_tr/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; sf.write(f'vo_tr/{i}t.wav', a[max(0, nz[0] - 400): nz[-1] + 1200], sr)
P
python3 film.py mixonly >> logs/film.log 2>&1; echo TRDONE $(date +%H:%M) >> $L
