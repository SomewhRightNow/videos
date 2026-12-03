#!/bin/bash
# 3D cinematic stills for wif2 (user 03.12: no cartoon). Resumable. -> img3d/ -> ESRGAN -> hd/up/<k>.jpg
cd /home/user/Filmler/wif2; L=logs/run3d.log; echo start $(date +%H:%M) >> $L
if [ $(ls img3d/*.png 2>/dev/null | wc -l) -lt 16 ]; then
  /home/user/sdcpp/build/bin/sd-server --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 --listen-port 1234 > logs/server3d.log 2>&1 &
  SP=$!; for i in $(seq 1 120); do curl -s -m 3 -o /dev/null http://127.0.0.1:1234/sdapi/v1/sd-models && break; sleep 5; done
  STY=style_3d.txt OUT=img3d python3 gen3d.py >> logs/gen3d.log 2>&1; kill $SP; sleep 3
fi; echo imgs $(date +%H:%M) >> $L
PY=/home/user/.ttsvenv/bin/python; E=/home/user/models/esrgan/upscale.py; T=/tmp/claude-0/w2st3
rm -rf $T ${T}_o; mkdir -p $T hd/up; cp img3d/*.png $T/; $PY $E $T ${T}_o 2560 1472 > logs/up3d.log 2>&1
i=0; for f in $(ls $T/*.png | sort); do i=$((i+1)); ffmpeg -v error -y -i ${T}_o/$(printf 'f_%04d.png' $i) -q:v 2 hd/up/$(basename $f .png).jpg; done; rm -rf $T ${T}_o
echo READY $(date +%H:%M) >> $L
