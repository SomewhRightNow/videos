#!/bin/bash
# one-line status per language + low scores
cd /home/user/Filmler/kanal4/water1/voD; for l in tr es pt hi id ar de fr; do n=$(ls $l/??.wav 2>/dev/null | wc -l); [ $n -gt 0 ] && echo "$l $n/29"; done
python3 - <<'PY'
import json,glob
for p in sorted(glob.glob('*/??.json')):
    d=json.load(open(p))
    if d['score']<.86 or d['len_slot']>1.15: print('LOW',p[:-5],d['score'],'match',d['match'],'len',d['len_slot'],d['heard'][:150])
PY
pgrep -fc "dub_vo.py /home"; date -u +%H:%M
