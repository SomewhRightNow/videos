#!/bin/bash
# VoxCPM2 (OpenBMB, Apache-2.0, 48 kHz, 30 dil, TR dahil) CPU kurulumu -> /dev/shm/vox (~5 GB RAM disk, ~3 dk; konteyner yeniden baslarsa tekrar). Onkosul: setup_tts.sh (/home/user/.ttsvenv)
set -e; D=/dev/shm/vox; mkdir -p $D/{model,tmp,out,mos}; cd $D; PY=/home/user/.ttsvenv/bin/python; export PIP_CACHE_DIR=$D/pipc TMPDIR=$D/tmp
[ -d pkgs/voxcpm ] || $PY -m pip install -q --no-deps --target pkgs voxcpm==2.0.3 inflect addict simplejson sortedcontainers argbind more_itertools typeguard docstring_parser wetext
for f in config.json special_tokens_map.json tokenization_voxcpm2.py tokenizer.json tokenizer_config.json audiovae.pth model.safetensors; do [ -s model/$f ] || curl -sfL --retry 3 -o model/$f https://huggingface.co/openbmb/VoxCPM2/resolve/main/$f; done
sed -i 's/"max_length": 8192/"max_length": 1024/' model/config.json   # KV cache: 8x smaller = much faster on CPU + ~2 GB less RAM, same output
for f in model_v8.onnx sig_bak_ovr.onnx; do [ -s mos/$f ] || curl -sfL -o mos/$f https://huggingface.co/anchor-flux/dnsmos-onnx/resolve/main/$f; done
cp /home/user/Filmler/_engine/voice/*.py $D/; cp /home/user/Filmler/kanal4/_voice/narrator_E3.wav $D/ref.wav; cp /home/user/Filmler/kanal4/_voice/narrator_E3.txt $D/ref.txt; rm -rf $D/pipc; echo VOX_OK
