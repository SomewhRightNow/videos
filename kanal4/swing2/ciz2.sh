#!/bin/bash
# ciz2.sh <klasör> <en> : tek çekim, kaldığı yerden sürer; 200 karede bir Blender yenilenir
cd /home/user/Filmler/kanal4/swing2; N=$(python3 -c "import hareket as H;print(int(H.SON*H.FPS)/H.FPS)"); mkdir -p /dev/shm/swing2/$1
export UYAR=${UYAR:-0}; export GKAL=${GKAL:-BALANCED}
for a in 0 1 2 3 4; do r=$(python3 -c "N=$N;print('%.4f-%.4f'%(N*$a/5,N*($a+1)/5))"); FPS=24 ORN=${ORN:-3} EN=$2 BUL=${BUL:-0} nice -n 5 blender -b /dev/shm/swing2/sahne.blend --python cek.py -- /dev/shm/swing2/$1/ $r </dev/null 2>&1 | grep -a --line-buffered "KARE\|rror:"; done; echo HEPSI
