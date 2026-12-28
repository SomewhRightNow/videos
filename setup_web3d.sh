#!/bin/bash
# Ekran kartsiz web 3D (three.js + postprocessing + paper shaders + spark) -> /dev/shm/web3d (~15 sn). Kullanim: node _engine/tools/web3d/render.js sahne.js out.mp4 5
set -e; D=/dev/shm/web3d; mkdir -p $D; cd $D; export npm_config_cache=/dev/shm/npmc; [ -f package.json ] || npm init -y >/dev/null
npm i --silent --no-audit --no-fund --ignore-scripts three@0.180 postprocessing @paper-design/shaders @sparkjsdev/spark esbuild; echo WEB3D_OK $(ls node_modules | wc -l)
