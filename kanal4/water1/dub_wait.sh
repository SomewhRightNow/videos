#!/bin/bash
# wait until the given languages are voiced, then mix + check each: dub_wait.sh tr es ...
cd /home/user/Filmler/kanal4/water1
for l in "$@"; do until [ $(ls voD/$l/??.wav 2>/dev/null | wc -l) -ge 29 ] || ! pgrep -x python >/dev/null; do sleep 4; done; [ $(ls voD/$l/??.wav | wc -l) -ge 29 ] || { echo "$l INCOMPLETE, workers stopped"; break; }; nice -n 3 python3 dub.py $l && nice -n 3 python3 dub_check.py $l; done
./dubs_status.sh
