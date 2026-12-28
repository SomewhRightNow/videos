#!/bin/bash
# 28.12 "Ekipsiz film" araçları (X @nuannuan_share, 12 depo) — işe yarayan 4'ü, /dev/shm/film12 altına, istenince. Diskte yer kaplamaz; konteyner yenilenince tekrar çalıştır.
# bash setup_film12.sh moge | insan | hyper | hepsi     (moge ~40 sn, insan ~30 sn, hyper ~40 sn)
D=/home/user/Filmler; R=/dev/shm/film12; mkdir -p $R $R/tmp; export TMPDIR=$R/tmp PIP_CACHE_DIR=$R/tmp/pip npm_config_cache=$R/tmp/npm PIP_DISABLE_PIP_VERSION_CHECK=1
moge() { [ -x /home/user/.ttsvenv/bin/python ] || { echo "önce: bash $D/setup_tts.sh (torch)"; return 1; }
  [ -e $R/MoGe/moge ] || git clone -q --depth 1 --filter=blob:limit=400k https://github.com/microsoft/MoGe $R/MoGe
  [ -e $R/py/utils3d_moge ] || /home/user/.ttsvenv/bin/python -m pip install -q --target $R/py --no-deps "git+https://github.com/EasternJournalist/utils3d-moge.git@62f09d58509485564e24d5d9f6aac9ee9ebc0c37" opencv-python-headless trimesh
  [ -s $R/moge2.pt ] || curl -sL -o $R/moge2.pt https://huggingface.co/microsoft/moge-2-vits-normal/resolve/main/model.pt
  echo "moge hazır: /home/user/.ttsvenv/bin/python $D/_engine/tools/moge_move.py foto.jpg cikti.mp4 --move truck --shake investigation"; }
insan() { command -v blender >/dev/null || { echo "önce: bash $D/setup_blender.sh"; return 1; }
  [ -e $R/mpfb2/src ] || git clone -q --depth 1 https://github.com/makehumancommunity/mpfb2 $R/mpfb2
  python3 -c "import shutil; shutil.make_archive('$R/mpfb','zip','$R/mpfb2/src/mpfb')"
  BLENDER_USER_RESOURCES=$R/bl blender -b --command extension install-file -r user_default -e $R/mpfb.zip >/dev/null 2>&1
  echo "insan hazır: BLENDER_USER_RESOURCES=$R/bl blender -b --addons bl_ext.user_default.mpfb --python $D/_engine/tools/insan.py -- cikti.blend"; }
hyper() { mkdir -p $R/hyper; [ -x $R/hyper/node_modules/.bin/hyperframes ] || (cd $R/hyper && PUPPETEER_SKIP_DOWNLOAD=1 npm i --silent --no-fund --no-audit --ignore-scripts hyperframes@0.10.80)
  cat > $R/hf <<X
#!/bin/bash
# HeyGen'e kullanım bilgisi GİTMEZ (telemetri kapalı); 'events', 'share', 'publish' komutlarını KULLANMA.
export TMPDIR=$R/tmp HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium PUPPETEER_EXECUTABLE_PATH=/opt/pw-browsers/chromium
exec $R/hyper/node_modules/.bin/hyperframes "\$@"
X
  chmod +x $R/hf; [ -e $R/hyperframes/skills ] || git clone -q --depth 1 --filter=blob:limit=200k --sparse https://github.com/heygen-com/hyperframes $R/hyperframes && git -C $R/hyperframes sparse-checkout set skills registry >/dev/null 2>&1
  echo "hyper hazır: $R/hf render <klasör> -o cikti.mp4 ; kılavuz: $R/hyperframes/skills/hyperframes/SKILL.md"; }
case "${1:-hepsi}" in moge|insan|hyper) $1;; hepsi) moge & insan & hyper & wait;; *) echo "moge | insan | hyper | hepsi";; esac
