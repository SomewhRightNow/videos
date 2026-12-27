#!/bin/bash
# render all water1 shots: 4 single-thread workers over a job list "shot frames step"; resumable (existing frames are skipped)
cd /home/user/Filmler/kanal4/water1/bl; O=/dev/shm/water1/bl; mkdir -p $O
JOBS="${JOBS:-glass:180:3 jet2:120:1 press2:150:3 black:140:3 split:120:1 press:200:3 flood:130:3 jet:110:1 lock:140:1 sink:140:2 sink2:90:2 diamond:200:3 anvil:180:3 anvil2:110:3 super:110:2 super2:110:2 split2:100:1 shrink:140:2 bact:140:3 block:120:3 glass2:160:3}"
for j in $JOBS; do IFS=: read s n st <<< "$j"; c=$(( st*12 )); for ((a=0;a<=n;a+=c)); do echo "$s $a $(( a+c<n+st ? a+c : n+st )) $st"; done; done > $O/jobs.txt
export O; if [ -n "$REV" ]; then tac $O/jobs.txt > $O/run$REV.txt; else cp $O/jobs.txt $O/run.txt; fi
xargs -P ${NP:-4} -L 1 bash -c 'TH=1 nice -n 8 blender -b -P water.py -- $0 $O/$0 1280 720 6 $1 $2 $3 > $O/log_$0_$1.txt 2>&1 || echo "FAIL $0 $1" >> $O/fail.txt' < $O/run$REV.txt
echo ALL_DONE > $O/done.txt
