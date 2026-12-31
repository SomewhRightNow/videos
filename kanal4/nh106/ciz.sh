#!/bin/bash
# ciz.sh <cekim> <sn> [tek kare t] [T1] [T2] : kure cekimi -> /dev/shm/hb/v/<cekim>.mp4 ya da k/<cekim>_<t>.png
cd /home/user/Filmler/kanal4/nh106; case $1 in t[1-4]) KAYNAK=tablo.js;; esac; export NODE_PATH=/dev/shm/web3d/node_modules:/usr/local/lib/node_modules_global:/opt/node22/lib/node_modules; f=_c_$1.js; (echo "import './_a_$1.js'"; cat ${KAYNAK:-kure.js})>$f; echo "globalThis.C='$1';globalThis.SURE=$2;globalThis.T1=${4:-1};globalThis.T2=${5:-2}">_a_$1.js
if [ -n "$3" ] && [ "$3" != - ]; then node /home/user/Filmler/_engine/tools/web3d/render.js $f /dev/shm/hb/k/$1_$3.png $3 24 720 1280 1; else node /home/user/Filmler/_engine/tools/web3d/render.js $f /dev/shm/hb/v/$1.mp4 $2 24 1080 1920 2; fi; rm -f $f _a_$1.js
