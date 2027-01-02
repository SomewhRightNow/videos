#!/bin/bash
# ek.sh : Yufflo'nun göründüğü üç bölümün son çizimi (a: 251 m arkadan, b: 609 m yandan, son: yüz). Kaldığı yerden sürer -> /dev/shm/swing2/ek
cd /home/user/Filmler/kanal4/swing2; O=/dev/shm/swing2/ek; mkdir -p $O; r(){ CEKIM=$1 EN=1440 ORN=4 nice -n 5 blender -b -t 2 /dev/shm/swing2/sahne.blend --python son_yuz.py -- $O $2 </dev/null 2>&1 | grep -aE --line-buffered "Error:|KARE|line [0-9]"; }
for t in 1 2; do for q in "a 214-215" "b 472-473" "son 962-963" "a 187-242" "b 442-503" "son 882-963"; do r $q; done; done; echo EKBITTI
