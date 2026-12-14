#!/bin/bash
# ACE-Step 1.5 (MIT) - kendi ürettiğimiz özgün müzik (14.12). TERCİH: PC GPU (RX 9070 XT, ROCm: start_gradio_ui_rocm.sh). Bulut CPU: 2B turbo, LM kapalı, yavaş. HENÜZ DENENMEDİ.
set -e; D=/home/user/Filmler/_refs/repos1412/ACE-Step-1.5
[ -d $D ] || bash /home/user/Filmler/_sync/blender_skills.sh
cd $D; command -v uv >/dev/null || pip install -q uv
uv sync 2>&1 | tail -2   # modeller ilk üretimde HF'den iner (2B turbo ~5 GB)
echo "Kullanım: cd $D && uv run python cli.py  (sihirbaz -> text2music, instrumental, config .toml kaydet) ; sonra: uv run python cli.py --config x.toml"
