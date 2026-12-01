#!/bin/bash
cd /home/user/Filmler/msy_long
/home/user/sdcpp/build/bin/sd-server --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 --listen-port 1234 > logs/server.log 2>&1 &
SP=$!
for i in $(seq 1 120); do curl -s -m 3 -o /dev/null http://127.0.0.1:1234/sdapi/v1/sd-models && break; sleep 5; done
python3 gen.py "$@" >> logs/gen.log 2>&1
kill $SP; sleep 3; echo IMGDONE >> logs/gen.log
