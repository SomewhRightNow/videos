#!/bin/bash
# full chain after images: motion -> ESRGAN stills -> VO EN/TR -> words -> film
cd /home/user/Filmler/msy_long
until grep -q IMGDONE logs/gen.log; do sleep 30; done
./motion.sh > logs/motion.log 2>&1
mkdir -p up; for f in img/*.png; do k=$(basename $f .png); [ -f up/$k.png ] || /home/user/.ttsvenv/bin/python -c "
import sys; sys.argv=['x','$f','/tmp/claude-0/esr_$k']; exec(open('/home/user/models/esrgan/upscale.py').read())" > /dev/null 2>&1 && mv /tmp/claude-0/esr_$k/f_0001.png up/$k.png; done
echo ESRDONE >> logs/motion.log
/home/user/.ttsvenv/bin/python vo.py en > logs/vo.log 2>&1
/home/user/.ttsvenv/bin/python vo.py tr >> logs/vo.log 2>&1
HF_HUB_OFFLINE=1 python3 vo.py words >> logs/vo.log 2>&1
python3 - <<'P'
import soundfile as sf, numpy as np, json
L = json.load(open('lines.json'))
for i in range(len(L)):
    a, sr = sf.read(f'vo_tr/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; sf.write(f'vo_tr/{i}t.wav', a[max(0, nz[0] - 400): nz[-1] + 1200], sr)
P
python3 film.py stills > logs/film.log 2>&1
python3 film.py >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal - The Baby Messi Bathed.mp4" --platform youtube >> logs/film.log 2>&1
echo ALLDONE >> logs/film.log
