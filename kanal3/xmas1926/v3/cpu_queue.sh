#!/bin/bash
# Cloud-CPU fallback for v3 stills (user's PC not available 17.12). ~14 min/frame at 1280x720, 6 steps.
# Order = priority; already-done scenes are skipped. Outputs: v3/img/<scene>.jpg
cd /home/user/Filmler/kanal3/xmas1926/v3
ORDER="s03 s04 s05 s12 s16 s21 s34 s29 s28 s06 s14 s15 s20 s25 s40 s41 s02 s11 s13 s23 s32 s08 s09 s17 s18 s19 s22 s24 s33 s35 s01"
for k in $ORDER; do
  [ -f img/$k.jpg ] && continue
  P=$(python3 -c "import sys;sys.path.insert(0,'.');import scenes as s;p=s.S['$k'];p=p+(', pitch-dark night outside the windows' if p.startswith('night') else '');print(p+' '+open('/home/user/Filmler/kanal3/teeth1/style_period.txt').read().strip())")
  echo "$(date +%T) start $k"
  /home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf --vae /home/user/models/flux/ae.safetensors \
    -p "$P" --cfg-scale 1.0 --steps 6 -W 1280 -H 720 -s 31 -t 4 -o /dev/shm/v3img/$k.png 2>&1 | grep -iE "error" | tail -2
  [ -f /dev/shm/v3img/$k.png ] && python3 -c "from PIL import Image;Image.open('/dev/shm/v3img/$k.png').convert('RGB').save('img/$k.jpg',quality=95)" && echo "$(date +%T) done $k"
done
echo QUEUE_DONE
