#!/bin/bash
cd /home/user/Filmler/kanal4/nhfilm
while read a sn t1 t2; do [ -s /dev/shm/uf/v/$a.mp4 ] || bash ciz.sh $a $sn - $t1 $t2 </dev/null 2>&1 | grep -v "^$" | tail -n 1; echo "WEB $a $(date +%T)"; done
