#!/bin/bash
# Qwen3-TTS 1.7B CustomVoice (Apache-2.0) CPU kurulumu -> /dev/shm/qw (~4,6 GB RAM disk, ~2 dk; konteyner yeniden baslarsa tekrar). Onkosul: setup_tts.sh (/home/user/.ttsvenv)
set -e; D=/dev/shm/qw; mkdir -p $D/{model/speech_tokenizer,tmp,out}; cd $D; export TMPDIR=$D/tmp PIP_CACHE_DIR=$D/tmp/pip; B=https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/resolve/main
[ -d pkgs/qwen_tts ] || /home/user/.ttsvenv/bin/python -m pip install -q --no-deps --target pkgs qwen-tts==0.1.1 transformers==4.57.3 "huggingface_hub<1.0" accelerate==1.12.0 sox
for f in config.json generation_config.json merges.txt preprocessor_config.json tokenizer_config.json vocab.json speech_tokenizer/{config.json,configuration.json,preprocessor_config.json,model.safetensors} model.safetensors; do [ -s model/$f ] || curl -sfL --retry 3 -o model/$f $B/$f; done
rm -rf $D/tmp/pip; echo QWEN_OK
