#!/bin/bash
# ciz.sh <klasör> <en> [çekimler] : bütün çekimler, kaldığı yerden sürer
cd /home/user/Filmler/kanal4/swing1
python3 plan.py | while read a c f0 f1; do
 [[ -z "$3" || "$3" == *$a* ]] || continue
 EK=$(python3 -c "import plan;print(plan.EK)") CEK=$c T0=$f0 FPS=24 ORN=${ORN:-$([ $c = pov ] && echo 4 || echo 6)} EN=$2 BUL=${BUL:-1} nice -n 5 blender -b /dev/shm/sal/sahne.blend --python cek.py -- /dev/shm/sal/$1/$a $f0-$f1 </dev/null 2>&1 | grep -a --line-buffered "KARE\|rror:"
done; echo HEPSI
