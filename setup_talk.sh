#!/bin/bash
# KONUŞAN KARAKTER / DİYALOG hattı (bulut, CPU) — idempotent. Ağır üretim (InfiniteTalk) PC GPU'da: GPU_WORKER.md.
# Kurar: Rhubarb Lip Sync (ağız şekli zamanlaması), soundfile, referans depolar (sadece kod) -> _refs/talk.
# Gerekenler zaten varsa atlar: Chatterbox (setup_tts.sh), Kokoro (~/.cinecode/kokoro), faster-whisper.
set -e
F=/home/user/Filmler
mkdir -p $F/_tools $F/_refs/talk
if [ ! -x $F/_tools/rhubarb/rhubarb_bin ]; then
  cd $F/_tools && curl -sL -o rh.zip https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip
  unzip -q -o rh.zip && rm rh.zip && rm -rf rhubarb && mv Rhubarb-Lip-Sync-1.14.0-Linux rhubarb && mv rhubarb/rhubarb rhubarb/rhubarb_bin
fi
python3 -c "import soundfile" 2>/dev/null || python3 -m pip install -q soundfile
cd $F/_refs/talk
# sadece kod (2 MB üstü dosya ve medya yok). workflow_templates DEPOSUNU KLONLAMA (11 GB!) -> sadece gereken JSON'lar:
for r in MeiGen-AI/InfiniteTalk MeiGen-AI/MultiTalk meituan-longcat/LongCat-Video Lightricks/LTX-2 KwaiVGI/LivePortrait; do
  n=$(basename $r); [ -d $n ] && continue
  GIT_LFS_SKIP_SMUDGE=1 git clone -q --depth 1 --no-checkout https://github.com/$r $n
  (cd $n && git ls-tree -r -l HEAD | awk '$4<2000000{print $5}' | grep -v -E "\.(mp4|png|jpg|gif|webp|wav|mp3|jpeg)$" | xargs -r git checkout HEAD -- 2>/dev/null; rm -rf .git)
done
mkdir -p workflow_templates/templates
for t in video_wan2_1_infinitetalk video_wan2_2_14B_s2v video_ltx_2_audio_to_video video_ltx2_5_i2v video_ltx2_3_ia2v video_humo audio-chatterbox_tts_dialog video_wan2_2_14B_animate; do
  [ -f workflow_templates/templates/$t.json ] || curl -sL -o workflow_templates/templates/$t.json https://raw.githubusercontent.com/Comfy-Org/workflow_templates/main/templates/$t.json
done
echo "talk hattı hazır: $F/_tools/rhubarb/rhubarb_bin --version -> $($F/_tools/rhubarb/rhubarb_bin --version)"
