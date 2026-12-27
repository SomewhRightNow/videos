#!/bin/bash
# remaining dub languages one after another (resumable): dub_queue.sh es pt hi id ar de fr
cd /dev/shm/vox; W=/home/user/Filmler/kanal4; export TH=${TH:-4} ACC=.88 STY='(A curious friend telling something unbelievable, lively natural conversational delivery)'
while pgrep -f "lines.py .*voD/tr" > /dev/null; do sleep 3; done
for l in "$@"; do c=$l; ${PIN:-} /home/user/.ttsvenv/bin/python lines.py $W/_voice/${REF:-aiden_ref}.wav $W/_voice/${REF:-aiden_ref}.txt $W/water1/lines_${l}2.json $W/water1/voD/$l $c > d_$l.log 2>&1; echo "$l exit $? $(date -u +%H:%M)" >> d_queue.log; done
