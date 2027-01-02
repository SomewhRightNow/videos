#!/bin/bash
# onizle.sh <klasör> : tüm film 270p, bulanıklıksız (denetim için)
cd /home/user/Filmler/kanal4/swing2; N=$(python3 -c "import hareket as H;print(int(H.SON*H.FPS)/H.FPS)")
for i in 0 1; do FPS=24 ORN=2 EN=270 BUL=0 ISCI=$i/2 blender -b -t 2 /dev/shm/swing2/sahne.blend --python cek.py -- /dev/shm/swing2/$1/ 0-$N </dev/null 2>&1 | grep -a --line-buffered "KARE\|rror" & done; wait; echo HEPSI
