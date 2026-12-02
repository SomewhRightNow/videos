#!/bin/bash
# QC fixes after all.sh: re-draw s06/s10 (bad first versions), trim s03 (face morph after f13) and s05 (trophy leaves frame after f12), re-render.
cd /home/user/Filmler/wif1; PY=/home/user/.ttsvenv/bin/python; E=/home/user/models/esrgan/upscale.py; L=logs/run.log
mkdir -p img_rej; for k in s06 s10; do [ -f img_rej/$k.png ] || mv img/$k.png img_rej/$k.png; done
for k in s06 s10; do
  [ -f img/$k.png ] && continue
  P=$(python3 -c "from scenes import S; print(S['$k'] + '. ' + open('style.txt').read().strip())")
  /home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 -p "$P" -W 480 -H 832 --steps 6 --cfg-scale 1.0 --seed 21 -o img/$k.png > logs/fix_$k.log 2>&1
done
rm -rf /tmp/claude-0/fx /tmp/claude-0/fx_o; mkdir -p /tmp/claude-0/fx; cp img/s06.png img/s10.png /tmp/claude-0/fx/; $PY $E /tmp/claude-0/fx /tmp/claude-0/fx_o 1708 2970 > /dev/null 2>&1
mv /tmp/claude-0/fx_o/f_0001.png up/s06.png; mv /tmp/claude-0/fx_o/f_0002.png up/s10.png
rm -rf clips/s06 mot/s06.avi
for kn in s03:13 s05:12; do k=${kn%:*}; n=${kn#*:}; T=/tmp/claude-0/ft_$k; rm -rf $T ${T}_o clips/$k; mkdir -p $T clips/$k
  ffmpeg -v error -y -i mot/$k.avi -vf "trim=end_frame=$n,setpts=PTS-STARTPTS" $T/f_%04d.png; $PY $E $T ${T}_o 960 1664 > /dev/null 2>&1
  ffmpeg -v error -y -framerate 16 -i ${T}_o/f_%04d.png -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -q:v 2 clips/$k/f_%03d.jpg; rm -rf $T ${T}_o; done
python3 film.py stills > logs/film.log 2>&1
for i in 0 1 2 3; do python3 film.py part $i 4 >> logs/film.log 2>&1 & done; wait
python3 film.py concat 4 en >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/What If Kolo Muani Scored.mp4" --platform youtube-shorts > logs/check.log 2>&1
echo FIXDONE $(date +%H:%M) >> $L
