#!/bin/bash
# dene.sh ad:t[,t] ... : kucuk deneme kareleri (640x360), sirayla; cikti /dev/shm/taiga/d/<ad>_<kare>.png
mkdir -p /dev/shm/taiga/d; cd /home/user/Filmler/kanal4/taiga1
for x in "$@"; do ad=${x%%:*}; t=${x#*:}; s=$(python3 -c "from plan import cekim;c=[c for c in cekim() if c['ad']=='$ad'][0];print(round(c['b']-c['a']+.12,2),c['rf'])"); set -- $s; rm -rf /dev/shm/taiga/s/$ad; [ -z "$BUY" ] && export KUC=1; RF=$2 INCE=1 TEK=$t SPP=${SPP:-5} SIC=${SIC:-3} TH=${TH:-2} ./bl.sh ana.py $ad $1 2>&1 | grep -v cycles | grep -E "^KARE|Error|line [0-9]+, in|YOK" | tail -4 | cut -c1-220; python3 pus.py /dev/shm/taiga/s/$ad; for f in /dev/shm/taiga/s/$ad/*.png; do mv $f /dev/shm/taiga/d/${ad}_$(basename $f); done 2>/dev/null; rm -rf /dev/shm/taiga/s/$ad; done
