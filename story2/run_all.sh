#!/bin/bash
cd /home/user/Filmler/story2
/home/user/sdcpp/build/bin/sd-server --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 --listen-port 1234 > logs/server.log 2>&1 &
SP=$!
for i in $(seq 1 90); do curl -s -m 3 -o /dev/null http://127.0.0.1:1234/sdapi/v1/sd-models && break; sleep 5; done
python3 gen_srv.py s5 s6 >> logs/gen.log 2>&1
kill $SP; sleep 3
/home/user/.ttsvenv/bin/python vo.py > logs/vo.log 2>&1
HF_HUB_OFFLINE=1 python3 vo.py words >> logs/vo.log 2>&1
mkdir -p out && python3 film.py >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal Story.mp4" --platform youtube-shorts >> logs/film.log 2>&1
echo ALLDONE
