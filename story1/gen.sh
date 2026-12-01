#!/bin/bash
cd /home/user/Filmler/story1; STYLE="$(cat style.txt)"
for k in s1 s4 s5 s2 s6 s7 s8 s9; do
  [ -f img/$k.png ] && continue
  P=$(python3 -c "import scenes;print(scenes.S['$k'])")
  /home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf --cfg-scale 1.0 --steps 8 -W 576 -H 1024 -t 4 --seed 11 -o img/$k.png -p "$P. $STYLE" > logs/$k.log 2>&1
  echo "done $k $(date +%H:%M)"
done
