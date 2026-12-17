#!/bin/bash
# after the main queue: redo s12 (first take showed a face behind the tinsel)
cd /home/user/Filmler/kanal3/xmas1926/v3
until grep -q QUEUE_DONE /dev/shm/v3queue.log; do sleep 60; done
P="extreme close-up macro of heavy silver lead tinsel strands hanging perfectly straight from a single fir branch, one candle flame reflected in the metal, dark empty background, still life, no people, no face, no hands $(cat /home/user/Filmler/kanal3/teeth1/style_period.txt)"
/home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf --vae /home/user/models/flux/ae.safetensors \
  -p "$P" --cfg-scale 1.0 --steps 6 -W 1280 -H 720 -s 34 -t 4 -o /dev/shm/v3img/s12b.png 2>&1 | grep -i error
python3 -c "from PIL import Image;Image.open('/dev/shm/v3img/s12b.png').convert('RGB').save('img/s12b.jpg',quality=95)" && echo S12B_DONE
