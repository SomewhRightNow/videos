#!/bin/bash
# Cloud motion (user 03.12 'hareketli klip olmalı'): Wan2.2 TI2V turbo, FULL wan2.2 VAE (taesd slid faces), 49 frames @16fps, NO minterpolate.
# start frame = 3D still; frames -> ESRGAN 2560x1472 -> hd/clips/<k>/ (film.py plays them raw at 16 fps, holds last frame)
cd /home/user/Filmler/wif2; W=/home/user/models/wan; mkdir -p mot hd/clips; L=logs/motion.log
until grep -q READY logs/run3d.log; do sleep 30; done
for k in $(python3 -c "from scenes import M; print(' '.join(M))"); do
  [ -d hd/clips/$k ] && [ $(ls hd/clips/$k | wc -l) -gt 10 ] && continue
  P=$(python3 -c "from scenes import M; print(M['$k'])")
  ffmpeg -v error -y -i img3d/$k.png -vf scale=832:480 mot/${k}_in.png
  T0=$(date +%s)
  /home/user/sdcpp/build/bin/sd-cli -M vid_gen --diffusion-model $W/ti2v5b-Q5_K_M.gguf --vae $W/wan2.2_vae.safetensors --t5xxl $W/umt5-Q3_K_S.gguf --lora-model-dir $W/lora \
    -i mot/${k}_in.png -p "cinematic 3D animated film, $P, slow smooth consistent motion, same characters, same faces, stable camera<lora:turbo:1>" \
    --cfg-scale 1.0 --sampling-method euler --flow-shift 5.0 --steps 4 -W 832 -H 480 --video-frames 49 -t 4 --seed 9 -o mot/$k.avi > mot/$k.log 2>&1 || { echo "FAIL $k" >> $L; continue; }
  T=/tmp/claude-0/w2m_$k; rm -rf $T ${T}_o; mkdir -p $T
  ffmpeg -v error -y -i mot/$k.avi $T/f_%03d.png
  ffmpeg -v error -y -i mot/$k.avi -vf "select='not(mod(n,8))',scale=416:-1,tile=7x1" -frames:v 1 mot/${k}_sheet.jpg
  /home/user/.ttsvenv/bin/python /home/user/models/esrgan/upscale.py $T ${T}_o 2560 1472 > mot/${k}_up.log 2>&1
  mkdir -p hd/clips/$k; rm -f hd/clips/$k/*; i=0
  for f in $(ls ${T}_o/*.png | sort); do i=$((i+1)); ffmpeg -v error -y -i $f -q:v 2 hd/clips/$k/$(printf 'f_%03d.jpg' $i); done
  rm -rf $T ${T}_o; echo "clip $k $(( $(date +%s) - T0 ))s" >> $L
done
echo MOTIONDONE >> $L
