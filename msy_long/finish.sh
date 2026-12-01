#!/bin/bash
# Finish after GPU images/clips: clips -> VO EN/TR -> words -> stills -> render + TR m4a -> check. Resumable.
cd /home/user/Filmler/msy_long
for k in $(python3 -c "from scenes import M; print(' '.join(M))"); do
  [ $(ls clips/$k 2>/dev/null | wc -l) -gt 60 ] && continue; mkdir -p clips/$k; rm -f clips/$k/*.png
  ffmpeg -v error -y -i mot/$k.avi -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" clips/$k/f_%03d.png
  ffmpeg -v error -y -i mot/$k.avi -vf "select='not(mod(n,8))',scale=300:-1,tile=7x1" -frames:v 1 mot/${k}_sheet.jpg
done; echo CLIPSDONE > logs/finish.log
/home/user/.ttsvenv/bin/python vo.py en > logs/vo.log 2>&1; echo VOEN >> logs/finish.log
/home/user/.ttsvenv/bin/python vo.py tr >> logs/vo.log 2>&1; echo VOTR >> logs/finish.log
HF_HUB_OFFLINE=1 python3 vo.py words >> logs/vo.log 2>&1
python3 - <<'P'
import soundfile as sf, numpy as np, json
for i in range(len(json.load(open('lines.json')))):
    a, sr = sf.read(f'vo_tr/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; sf.write(f'vo_tr/{i}t.wav', a[max(0, nz[0] - 400): nz[-1] + 1200], sr)
P
python3 film.py stills > logs/film.log 2>&1; echo STILLS >> logs/finish.log
python3 film.py >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal - The Baby Messi Bathed.mp4" --platform youtube >> logs/film.log 2>&1
echo ALLDONE >> logs/finish.log
