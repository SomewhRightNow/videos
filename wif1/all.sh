#!/bin/bash
# Full resumable chain: images/clips/upscale (run.sh) -> VO -> words -> 4-way render -> check. Re-run any time.
cd /home/user/Filmler/wif1
./run.sh
[ $(ls vo/*.wav 2>/dev/null | grep -vc t.wav) -lt 13 ] && /home/user/.ttsvenv/bin/python vo.py en > logs/vo.log 2>&1
[ -f lines.json ] || HF_HUB_OFFLINE=1 python3 vo.py words >> logs/vo.log 2>&1
python3 film.py stills > logs/film.log 2>&1
for i in 0 1 2 3; do python3 film.py part $i 4 >> logs/film.log 2>&1 & done; wait
python3 film.py concat 4 en >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/What If Kolo Muani Scored.mp4" --platform youtube-shorts > logs/check.log 2>&1
echo ALLDONE $(date +%H:%M) >> logs/run.log
