#!/bin/bash
# devam.sh : iki isci listesini bitirince kalan butun sahneler icin yeniden baslatir
cd /home/user/Filmler/kanal4/taiga1
for n in 1 2; do ( while pgrep -f "isci.py $n " >/dev/null; do sleep 5; done; TH=2 python3 isci.py 1$n >> /dev/shm/taiga/isci1$n.log 2>&1 ) & done; wait
