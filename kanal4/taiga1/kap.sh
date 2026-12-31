#!/bin/bash
# kap.sh ad [spp] [kucuk=1] : film disi tek kare (kapak) -> /dev/shm/taiga/d/<ad>.png
D=s; [ -n "$DIK" ] && D=sd
cd /home/user/Filmler/kanal4/taiga1; ad=$1; [ "${3:-1}" = 1 ] && export KUC=1; [ -e /dev/shm/taiga/$D/$ad ] && rm -rf /dev/shm/taiga/$D/$ad
RF=2 INCE=1 TEK=${TK:-0} SPP=${2:-5} SIC=3 TH=${TH:-1} ./bl.sh ana.py $ad ${SU:-1} 2>&1 | grep -v cycles | grep -E "^KARE|Error|line [0-9]+, in|YOK" | tail -4 | cut -c1-220; python3 pus.py /dev/shm/taiga/$D/$ad; mv $(ls /dev/shm/taiga/$D/$ad/*.png | head -1) /dev/shm/taiga/d/${CIK:-$ad}.png; rm -rf /dev/shm/taiga/$D/$ad
