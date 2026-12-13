# Paste the real ESPN crest on the shirt (wearer's left chest) before motion, shaded by the shirt's own folds/light.
# usage: python crest_on.py <src.png> <crest> <cx> <cy> <size> <out.png> [tilt_deg]
import sys, cv2, numpy as np
src, cr, cx, cy, sz, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
tilt = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
im = cv2.imread(src).astype(np.float32)
c = cv2.imread(f'crest/{cr}.png', cv2.IMREAD_UNCHANGED); c = cv2.resize(c, (sz, sz), interpolation=cv2.INTER_AREA)
if tilt: c = cv2.warpAffine(c, cv2.getRotationMatrix2D((sz / 2, sz / 2), tilt, 1.0), (sz, sz), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
c = cv2.GaussianBlur(c, (0, 0), 0.7)
x0, y0 = cx - sz // 2, cy - sz // 2
roi = im[y0:y0 + sz, x0:x0 + sz]
L = cv2.GaussianBlur(cv2.cvtColor(roi.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)
shade = np.clip(L / max(L.mean(), 1e-3), 0.7, 1.25)[..., None] * 0.92          # folds + a touch darker (printed, not glowing)
a = (c[..., 3:4].astype(np.float32) / 255.0) * 0.96
im[y0:y0 + sz, x0:x0 + sz] = roi * (1 - a) + np.clip(c[..., :3] * shade, 0, 255) * a
cv2.imwrite(out, im.astype(np.uint8)); print('crest ok', out)
