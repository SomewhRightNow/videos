#!/bin/bash
# Wan2.2 TI2V Turbo: animate each scene image (2 s, 33 frames) -> clips/<k>/ frames + QC sheet
cd /home/user/Filmler/story2; W=/home/user/models/wan; mkdir -p clips mot
declare -A P
P[s1_fast]="the young man gently splashes water over the laughing baby, the baby kicks its legs and splashes water, bubbles fly"
P[s2]="the mother gently bounces the smiling baby in her arms, the photographer raises the camera and the flash fires"
P[s3]="the young footballer walks slowly forward out of the tunnel towards the camera, the crowd behind waves arms and cheers"
P[s4]="the two footballers stand still facing each other breathing, the golden trophy glints, camera flashes sparkle in the crowd, slow camera push in"
P[s5]="the ball shakes the net which ripples, the goalkeeper falls to the ground, the players in red jump and raise their arms"
P[s6]="the young footballer jumps up with both arms raised celebrating, golden confetti falls, teammates hug and jump around him"
for k in s1_fast s2 s3 s4 s5 s6; do
  [ -f mot/$k.avi ] && continue
  /home/user/sdcpp/build/bin/sd-cli -M vid_gen --diffusion-model $W/ti2v5b-Q5_K_M.gguf --taesd $W/taew2_2.safetensors --t5xxl $W/umt5-Q3_K_S.gguf --lora-model-dir $W/lora \
    -i img/$k.png -p "2D cartoon animation, ${P[$k]}, smooth consistent motion, same characters, same art style<lora:turbo:1>" \
    --cfg-scale 1.0 --sampling-method euler --flow-shift 5.0 --steps 4 -W 480 -H 832 --video-frames 33 -t 4 --seed 9 -o mot/$k.avi > mot/$k.log 2>&1
  n=${k%_fast}; mkdir -p clips/$n; rm -f clips/$n/*.png; ffmpeg -v error -y -i mot/$k.avi clips/$n/f_%03d.png
  ffmpeg -v error -y -i mot/$k.avi -vf "select='not(mod(n,4))',scale=120:-1,tile=9x1" -frames:v 1 mot/${n}_sheet.jpg
  echo "done $k $(date +%H:%M)"
done
echo MOTIONDONE
