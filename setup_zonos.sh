#!/bin/bash
# ZONOS3-Mini (Zyphra, Apache-2.0, 43 dil, 44.1 kHz) CPU kurulumu -> /dev/shm/ses/zon (~2,5 GB, ~1 dk; konteyner yeniden baslarsa tekrar). Onkosul: setup_tts.sh (/home/user/.ttsvenv)
# full : tam cozucu (4 GB, daha temiz ses) da insin -> bash setup_zonos.sh full
set -e; D=/dev/shm/ses/zon; mkdir -p $D/{model/voices,zac,tmp}; cd $D; export TMPDIR=$D/tmp PIP_CACHE_DIR=$D/tmp/pip; PY=/home/user/.ttsvenv/bin/python; H=https://huggingface.co/Zyphra
[ -d pkgs/transformers ] || { $PY -m pip install -q --no-deps --target pkgs "git+https://github.com/huggingface/transformers" zyphra-textnorm accelerate "huggingface_hub>=2.4,<3"; $PY -m pip install -q --target pkgs --upgrade "httpx2>=2,<3" "tokenizers>=0.23.1,<0.24" "click>=8.4.2" "hf-xet>=1.8" regex "kernels>=0.19.1,<0.20" typer 2>/dev/null; }
get(){ [ -s "$1" ] || curl -sfL --retry 3 -o "$1" "$2"; }
for f in chat_template.jinja config.json generation_config.json processor_config.json tokenizer.json tokenizer_config.json voices/voices.json model.safetensors; do get model/$f $H/ZONOS3-Mini/resolve/main/$f & done
for v in Wyatt Rupert Cillian Jett Savannah Imogen Thaddeus; do get model/voices/$v.safetensors $H/ZONOS3-Mini/resolve/main/voices/$v.safetensors & done
get zac/dec_keep2.safetensors $H/ZAC-1/resolve/main/zac-1-decoder-keep2_plain.safetensors & [ "$1" = full ] && get zac/dec_full.safetensors $H/ZAC-1/resolve/main/zac-1-decoder-full_mr.safetensors & wait
[ -d zac/repo ] || git clone -q --depth 1 https://github.com/Zyphra/ZAC-1 zac/repo; rm -rf $D/tmp/pip; echo ZONOS_OK
