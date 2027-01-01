#!/bin/bash
# onizle.sh <klasör> : tüm film 270p, bulanıklıksız (denetim için)
cd /home/user/Filmler/kanal4/swing1; N=$(python3 -c "import hareket as H;print(int(H.SON*H.FPS)/H.FPS)")
for i in 0 1; do FPS=24 ORN=2 EN=270 BUL=0 ISCI=$i/2 blender -b -t 2 /dev/shm/sal/sahne.blend --python cek3.py -- /dev/shm/sal/$1/ 0-$N </dev/null 2>&1 | grep -a --line-buffered "KARE\|rror" & done; wait; echo HEPSI
