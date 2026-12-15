#!/bin/bash
cd /home/user/Filmler/kanal3/teeth1
while pgrep -f "sd-cli.*s03_21" >/dev/null; do sleep 20; done
echo "$(date +%H:%M) s03 done"
for k in s01 s12 s07 s02 s04 s05 s06 s08 s09 s10 s11; do
  [ -s img/${k}_21.png ] && continue
  ./gen.sh $k 21; echo "$(date +%H:%M) $k $(ls img/${k}_21.png 2>/dev/null)"
done
echo ALLDONE
