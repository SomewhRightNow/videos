#!/bin/bash
# usage: gen.sh <scene> <seed> [w h steps]
cd /home/user/Filmler/kanal3/teeth1
k=$1; seed=$2; W=${3:-864}; H=${4:-1536}; ST=${5:-8}
P=$(python3 -c "import sys;sys.path.insert(0,'.');from scenes import S;print(S['$k']+' '+open('style_period.txt').read().strip())")
/home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf --vae /home/user/models/flux/ae.safetensors \
 -p "$P" --cfg-scale 1.0 --steps $ST -W $W -H $H -s $seed -t 4 -o img/${k}_$seed.png 2>&1 | grep -iE "error|completed|generate|taken" | tail -3
