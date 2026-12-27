#!/bin/bash
# vertical (720x1280) renders for the water1 Shorts, frames on the real disk (survive a container restart); resumable. "shot first last step lens" ; A shots first, then B-only ones
cd /home/user/Filmler/kanal4/water1/bl; O=/home/user/Filmler/kanal4/water1/shorts/blv; mkdir -p $O; export O; rm -f $O/done*.txt $O/fail.txt
A="glass2:0:93:3:1 press2:0:150:3:.62 anvil:60:183:3:.7 black2:0:141:3:.86 super:0:111:2:1 super2:0:111:2:1 lock:60:141:3:.86 split:40:121:3:1 black:0:108:3:1 anvil2:34:76:3:1"
B="glass:30:123:3:1 shrink:0:117:3:1 bact:0:123:3:.66 block:0:90:3:.62"
go(){ for j in $1; do IFS=: read s a n st l <<< "$j"; c=$((st*12)); while ((a<n)); do e=$((a+c<n?a+c:n)); w=0; for ((f=a;f<e;f+=st)); do [ -s $O/$s/f_$(printf %04d $f).jpg ] || w=1; done; [ $w = 1 ] && echo "$s $a $e $st $l"; a=$((a+c)); done; done > $O/run.txt
xargs -P ${NP:-4} -L 1 bash -c 'TH=1 DP=FAST DQ=FAST MB=${MB:-5} LENS=$4 nice -n 8 blender -b -P water.py -- $0 $O/$0 720 1280 4 $1 $2 $3 > /dev/shm/w/log_$0_$1.txt 2>&1 || echo "FAIL $0 $1" >> $O/fail.txt' < $O/run.txt; echo OK > $O/done_$2.txt; }
case "$1" in A|"") go "$A" A;; esac; case "$1" in B|"") go "$B" B;; esac
cat $O/fail.txt 2>/dev/null; echo ALL_DONE
