#!/bin/bash
cd /home/user/Filmler/kanal4/flight1
ORDER="a05 a08 a09 a10 a01 a11 a13 a17 a14 a15 a16 a12"
for k in $ORDER; do
  [ -f img/$k.jpg ] && continue
  P=$(python3 -c "import sys;sys.path.insert(0,'.');import scenes as s;print(s.S['$k']+' '+open('style.txt').read().strip())")
  echo "$(date +%T) start $k"
  /home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf --vae /home/user/models/flux/ae.safetensors \
    -p "$P" --cfg-scale 1.0 --steps 7 -W 1280 -H 720 -s 11 -t 4 -o /dev/shm/f1img/$k.png 2>&1 | grep -iE "error" | tail -2
  [ -f /dev/shm/f1img/$k.png ] && python3 -c "from PIL import Image;Image.open('/dev/shm/f1img/$k.png').convert('RGB').save('img/$k.jpg',quality=95)" && echo "$(date +%T) done $k"
done
echo QUEUE_DONE
