#!/bin/bash
# Resumable cloud pipeline (no PC): images -> Wan clips -> ESRGAN stills + clip frames -> interpolate -> (film after QC). Re-run after a container restart.
cd /home/user/Filmler/wif1; L=logs/run.log; echo start $(date +%H:%M) >> $L
if [ $(ls img/*.png 2>/dev/null | wc -l) -lt 13 ]; then
  /home/user/sdcpp/build/bin/sd-server --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 --listen-port 1234 > logs/server.log 2>&1 &
  SP=$!; for i in $(seq 1 120); do curl -s -m 3 -o /dev/null http://127.0.0.1:1234/sdapi/v1/sd-models && break; sleep 5; done
  python3 gen.py >> logs/gen.log 2>&1; kill $SP; sleep 3
fi; echo imgs $(date +%H:%M) >> $L
W=/home/user/models/wan
for k in $(python3 -c "from scenes import M; print(' '.join(M))"); do
  [ -f mot/$k.avi ] && continue; P=$(python3 -c "from scenes import M; print(M['$k'])")
  /home/user/sdcpp/build/bin/sd-cli -M vid_gen --diffusion-model $W/ti2v5b-Q5_K_M.gguf --taesd $W/taew2_2.safetensors --t5xxl $W/umt5-Q3_K_S.gguf --lora-model-dir $W/lora \
    -i img/$k.png -p "2D cartoon animation, $P, smooth consistent motion, same characters, same art style<lora:turbo:1>" \
    --cfg-scale 1.0 --sampling-method euler --flow-shift 5.0 --steps 4 -W 480 -H 832 --video-frames 33 -t 4 --seed 9 -o mot/$k.avi > mot/$k.log 2>&1
  ffmpeg -v error -y -i mot/$k.avi -vf "select='not(mod(n,5))',scale=160:-1,tile=7x1" -frames:v 1 mot/${k}_sheet.jpg; echo mot $k $(date +%H:%M) >> $L
done
PY=/home/user/.ttsvenv/bin/python; E=/home/user/models/esrgan/upscale.py; mkdir -p up
if [ $(ls up/*.png 2>/dev/null | wc -l) -lt 13 ]; then
  rm -rf /tmp/claude-0/wst*; mkdir -p /tmp/claude-0/wst; cp img/*.png /tmp/claude-0/wst/; $PY $E /tmp/claude-0/wst /tmp/claude-0/wst_o 1708 2970 > /dev/null 2>&1
  i=0; for f in $(ls /tmp/claude-0/wst/*.png | sort); do i=$((i+1)); mv /tmp/claude-0/wst_o/$(printf 'f_%04d.png' $i) up/$(basename $f); done
fi; echo up $(date +%H:%M) >> $L
for k in $(python3 -c "from scenes import M; print(' '.join(M))"); do
  [ $(ls clips/$k 2>/dev/null | wc -l) -gt 60 ] && continue; T=/tmp/claude-0/wc_$k; rm -rf $T ${T}_o; mkdir -p $T clips/$k
  ffmpeg -v error -y -i mot/$k.avi $T/f_%04d.png; $PY $E $T ${T}_o 960 1664 > /dev/null 2>&1
  ffmpeg -v error -y -framerate 16 -i ${T}_o/f_%04d.png -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -q:v 2 clips/$k/f_%03d.jpg; rm -rf $T ${T}_o
  echo clip $k $(date +%H:%M) >> $L
done
echo READY $(date +%H:%M) >> $L
