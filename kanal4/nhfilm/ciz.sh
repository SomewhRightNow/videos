#!/bin/bash
# ciz.sh <cekim> <sn> [t|-] [T1] [T2]
cd /home/user/Filmler/kanal4/nhfilm; case $1 in t[1-7]) K=tablo.js;; d[1-3]) K=defter.js;; *) K=kure.js;; esac; export NODE_PATH=/dev/shm/web3d/node_modules:/usr/local/lib/node_modules_global:/opt/node22/lib/node_modules; f=_c_$1_$3.js; (echo "import './_a_$1.js'"; cat $K)>$f; echo "globalThis.C='$1';globalThis.SURE=$2;globalThis.T1=${4:-1};globalThis.T2=${5:-2}">_a_$1.js
if [ -n "$3" ] && [ "$3" != - ]; then node /home/user/Filmler/_engine/tools/web3d/render.js $f /dev/shm/uf/k/$1_$3.png $3 24 960 540 1; else node /home/user/Filmler/_engine/tools/web3d/render.js $f /dev/shm/uf/v/$1.mp4 $2 24 1920 1080 2; rm -f _a_$1.js; fi; rm -f $f
