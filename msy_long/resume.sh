#!/bin/bash
# Resumable master: server up -> brand art (if missing) -> remaining scenes -> full chain. Safe to re-run after a container restart.
cd /home/user/Filmler/msy_long
/home/user/sdcpp/build/bin/sd-server --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 --listen-port 1234 > logs/server.log 2>&1 &
SP=$!
for i in $(seq 1 120); do curl -s -m 3 -o /dev/null http://127.0.0.1:1234/sdapi/v1/sd-models && break; sleep 5; done
cd ../brand; ls rm_*.png >/dev/null 2>&1 || python3 avatar_gen.py 7 10 >> gen.log 2>&1; ls bn_*.png >/dev/null 2>&1 || python3 banner_gen.py 5 >> gen.log 2>&1; echo BRANDDONE >> gen.log
cd ../msy_long; python3 gen.py >> logs/gen.log 2>&1
kill $SP; sleep 3; echo IMGDONE >> logs/gen.log
./all.sh > logs/all.log 2>&1
