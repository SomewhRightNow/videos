# prova.sh <parca> <toplam> [ad...] : her sahneden 4 kucuk kare -> /dev/shm/ball/k/pr_<ad>_<0-3>.png
cd /home/user/Filmler/kanal4/ball1; export PROVA=1 RF=8 BLENDER_USER_RESOURCES=/dev/shm/film12/bl; i=$1; n=$2; shift 2
python3 -c "
from plan import cekim
import sys; A=sys.argv[1:]
for c in cekim():
    if c['tur']=='s' and (not A or c['ad'] in A): print(c['ad'],round(c['b']-c['a']+.1,2))" "$@" | awk -v n=$n -v i=$i 'NR%n==i' | while read a t; do timeout 60 blender -b $([ $a = h3 ] && echo "--addons bl_ext.user_default.mpfb") --python sahne.py -- $a deneme $t </dev/null 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW | sed "s/^/$a /"; echo "PROVA $a"; done
