#!/bin/bash
# vertical (720x1280) renders for the water1 Shorts; resumable. "shot first last step lens"
cd /home/user/Filmler/kanal4/water1/bl; O=/dev/shm/water1/blv; mkdir -p $O; export O
JOBS="${JOBS:-black:0:141:3:1 glass:30:150:3:1 glass2:0:102:3:1 press2:0:150:3:1 lock:60:141:2:1 anvil:60:183:3:1 black2:0:141:3:1 super:0:111:2:1 super2:0:111:2:1 split:40:121:2:1 shrink:0:141:2:1 bact:0:141:3:.66 block:0:120:3:.62}"
for j in $JOBS; do IFS=: read s a n st l <<< "$j"; c=$((st*12)); while ((a<n)); do echo "$s $a $((a+c<n?a+c:n)) $st $l"; a=$((a+c)); done; done > $O/run.txt
xargs -P ${NP:-4} -L 1 bash -c 'TH=1 LENS=$4 nice -n 8 blender -b -P water.py -- $0 $O/$0 720 1280 6 $1 $2 $3 > $O/log_$0_$1.txt 2>&1 || echo "FAIL $0 $1" >> $O/fail.txt' < $O/run.txt
echo ALL_DONE > $O/done.txt
