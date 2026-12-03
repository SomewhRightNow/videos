#!/bin/bash
# Cloud (no PC) stills for wif2: Z-Image Q4 832x480 -> ESRGAN -> hd/up/<k>.jpg (2560x1472). Resumable. No cloud motion (faces slide).
cd /home/user/Filmler/wif2; mkdir -p logs; L=logs/run.log; echo start $(date +%H:%M) >> $L
if [ $(ls img/*.png 2>/dev/null | wc -l) -lt 16 ]; then
  /home/user/sdcpp/build/bin/sd-server --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 --listen-port 1234 > logs/server.log 2>&1 &
  SP=$!; for i in $(seq 1 120); do curl -s -m 3 -o /dev/null http://127.0.0.1:1234/sdapi/v1/sd-models && break; sleep 5; done
  python3 gen.py >> logs/gen.log 2>&1; kill $SP; sleep 3
fi; echo imgs $(date +%H:%M) >> $L
PY=/home/user/.ttsvenv/bin/python; E=/home/user/models/esrgan/upscale.py; T=/tmp/claude-0/w2st
rm -rf $T ${T}_o; mkdir -p $T; cp img/*.png $T/; $PY $E $T ${T}_o 2560 1472 > logs/up.log 2>&1
i=0; for f in $(ls $T/*.png | sort); do i=$((i+1)); ffmpeg -v error -y -i ${T}_o/$(printf 'f_%04d.png' $i) -q:v 2 hd/up/$(basename $f .png).jpg; done; rm -rf $T ${T}_o
echo READY $(date +%H:%M) >> $L
