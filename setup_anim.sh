#!/bin/bash
# ANIMATION PLATFORM setup for a fresh cloud container (any account): sd.cpp (CPU) + Z-Image Turbo + Wan2.2 TI2V Turbo + ESRGAN.
# ~12 GB download on the cloud side (fast; NOT the user's internet). Idempotent. Usage: bash setup_anim.sh
set -e
M=/home/user/models; mkdir -p $M/zimg $M/flux $M/wan/lora $M/esrgan
dl(){ [ -s "$1" ] && return 0; for i in 1 2 3 4 5; do curl -sL -o "$1.part" "$2" && [ $(stat -c %s "$1.part") -gt 1000000 ] && mv "$1.part" "$1" && echo "OK $1" && return 0; echo "retry $1"; sleep 60; done; return 1; }
if [ ! -x /home/user/sdcpp/build/bin/sd-cli ]; then
  git clone --recursive https://github.com/leejet/stable-diffusion.cpp /home/user/sdcpp
  cd /home/user/sdcpp && git checkout b3319c0 && git submodule update --init --recursive
  mkdir -p build && cd build && cmake .. -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON > /dev/null && cmake --build . --config Release -j4 | tail -1
fi
dl $M/zimg/zimage-Q4_K.gguf https://huggingface.co/leejet/Z-Image-Turbo-GGUF/resolve/main/z_image_turbo-Q4_K.gguf
dl $M/zimg/qwen3-4b-Q4_K_M.gguf https://huggingface.co/unsloth/Qwen3-4B-GGUF/resolve/main/Qwen3-4B-Q4_K_M.gguf
dl $M/flux/ae.safetensors https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/vae/ae.safetensors
dl $M/wan/ti2v5b-Q5_K_M.gguf https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF/resolve/main/Wan2.2-TI2V-5B-Q5_K_M.gguf
dl $M/wan/umt5-Q3_K_S.gguf https://huggingface.co/city96/umt5-xxl-encoder-gguf/resolve/main/umt5-xxl-encoder-Q3_K_S.gguf
dl $M/wan/taew2_2.safetensors https://raw.githubusercontent.com/madebyollin/taehv/main/safetensors/taew2_2.safetensors
dl $M/wan/lora/turbo.safetensors https://huggingface.co/hum-ma/Wan2.2-TI2V-5B-Turbo-GGUF/resolve/main/Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors
dl $M/esrgan/animevideov3.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-animevideov3.pth
[ -f $M/esrgan/upscale.py ] || cp /home/user/Filmler/_engine/tools/esrgan_upscale.py $M/esrgan/upscale.py
df -h /home/user | tail -1; echo ANIM_READY
