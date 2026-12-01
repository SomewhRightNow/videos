#!/bin/bash
# Wan2.2 TI2V Turbo, 16:9 832x480, 33 frames; then 48 fps interpolation -> clips/<k>/ + QC sheet
cd /home/user/Filmler/msy_long; W=/home/user/models/wan
for k in $(python3 -c "from scenes import M; print(' '.join(M))"); do
  [ -f mot/$k.avi ] && continue
  P=$(python3 -c "from scenes import M; print(M['$k'])")
  /home/user/sdcpp/build/bin/sd-cli -M vid_gen --diffusion-model $W/ti2v5b-Q5_K_M.gguf --taesd $W/taew2_2.safetensors --t5xxl $W/umt5-Q3_K_S.gguf --lora-model-dir $W/lora \
    -i img/$k.png -p "2D cartoon animation, $P, smooth consistent motion, same characters, same art style<lora:turbo:1>" \
    --cfg-scale 1.0 --sampling-method euler --flow-shift 5.0 --steps 4 -W 832 -H 480 --video-frames 33 -t 4 --seed 9 -o mot/$k.avi > mot/$k.log 2>&1
  mkdir -p clips/$k; rm -f clips/$k/*.png
  ffmpeg -v error -y -i mot/$k.avi -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" clips/$k/f_%03d.png
  ffmpeg -v error -y -i mot/$k.avi -vf "select='not(mod(n,6))',scale=320:-1,tile=6x1" -frames:v 1 mot/${k}_sheet.jpg
  echo "done $k $(date +%H:%M)"
done
echo MOTIONDONE
