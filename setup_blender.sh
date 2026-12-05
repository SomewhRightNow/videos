#!/bin/bash
# Blender 5.2 LTS (headless) + Blender/animation skills. Idempotent. ~1 GB. Usage: bash setup_blender.sh
set -e; D=/home/user/Filmler
if ! command -v blender >/dev/null; then
  cd /home/user && curl -sL -o bl.tar.xz https://download.blender.org/release/Blender5.2/blender-5.2.5-linux-x64.tar.xz \
    && tar xJf bl.tar.xz && rm bl.tar.xz && mv blender-5.2.5-linux-x64 .blender && ln -sf /home/user/.blender/blender /usr/local/bin/blender
fi
bash $D/_sync/blender_skills.sh
blender -b --version | head -1
