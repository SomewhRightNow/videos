#!/bin/bash
cd /home/user/Filmler/wif1
/home/user/.ttsvenv/bin/python vo.py en > logs/vo2.log 2>&1
HF_HUB_OFFLINE=1 python3 vo.py words >> logs/vo2.log 2>&1
python3 -c "
import json;L=json.load(open('lines.json'))
for l in L: print(l['scene'],round(l['dur'],1),'|',l['heard'])" >> logs/vo2.log
./fix.sh
cd ../msy_long && python3 short.py stills && for i in 0 1 2 3; do python3 short.py part $i 4 & done; wait; python3 short.py mux 4 > logs/short.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal - Reels TikTok 60s.mp4" --platform youtube-shorts >> logs/short.log 2>&1
echo SHORTDONE >> logs/short.log
