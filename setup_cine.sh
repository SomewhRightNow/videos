#!/bin/bash
# 13.12: sinematik/animasyon araçlarının modelleri (diğer hesabın 12.12'de eklediği araçlar her hesapta çalışsın).
# - depth_parallax.py  -> Depth Anything V2 Small ONNX (HF onnx-community/depth-anything-v2-small, Apache-2.0) -> /dev/shm/dav2/model.onnx
# - pose_video.py      -> rtmlib + DWPose ONNX (HF yzd-v/DWPose: yolox_l.onnx, dw-ll_ucoco_384.onnx) -> /dev/shm/dwp/
# /dev/shm konteyner yeniden başlayınca silinir; idempotent, tekrar çalıştırmak güvenli. Kullanım: bash setup_cine.sh
set -e
HF=https://huggingface.co
mkdir -p /dev/shm/dav2 /dev/shm/dwp
[ -s /dev/shm/dav2/model.onnx ] || curl -sfL -o /dev/shm/dav2/model.onnx "$HF/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx"
for f in yolox_l.onnx dw-ll_ucoco_384.onnx; do
  [ -s /dev/shm/dwp/$f ] || curl -sfL -o /dev/shm/dwp/$f "$HF/yzd-v/DWPose/resolve/main/$f"
done
python3 -c "import rtmlib" 2>/dev/null || pip install -q --break-system-packages rtmlib 2>/dev/null || pip install -q rtmlib
ls -la /dev/shm/dav2 /dev/shm/dwp | grep onnx
echo "setup_cine OK"
