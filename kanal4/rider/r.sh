#!/bin/bash
# r.sh <ad> <en> <boy> <sn> <KAM> <GUN> : tek kare, 2 iş parçacığı (son çizim sürerken bellek taşmasın, aynı anda BİR tane)
EN=$2 BOY=$3 KAM="$5" GUN="$6" BAK="${7:-0,0,0}" ORN=${ORN:-4} timeout 900 blender -b -t 2 /dev/shm/swing2/sahne.blend --python /home/user/Filmler/kanal4/rider/poz.py -- /dev/shm/swing2/$1 $4 </dev/null 2>&1 | grep -aE "Error:|KARE|CANTA|line [0-9]"
