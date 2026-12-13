# Replace a garbled logo/sponsor in a stylised still with the REAL one from the kit composite (out/kc/<k>.png).
# The logo is keyed out of the composite by colour distance from the shirt colour, aligned to the generated logo by template
# matching, the generated (wrong) logo is inpainted away and the real one is drawn back with the generated image's shading.
# usage: python logo_fix.py <k> <src.png> <out.png> <x0> <y0> <x1> <y1> [search_px] [thr]
import sys, cv2, numpy as np
k, srcp, outp = sys.argv[1:4]; x0, y0, x1, y1 = map(int, sys.argv[4:8])
sr = int(sys.argv[8]) if len(sys.argv) > 8 else 40; thr = float(sys.argv[9]) if len(sys.argv) > 9 else 60
kc = cv2.imread(f'out/kc/{k}.png'); im = cv2.imread(srcp)
def key(img, box):
    a, b, c, d = box; r = img[b:d, a:c].astype(np.float32)
    ring = np.concatenate([r[:4].reshape(-1, 3), r[-4:].reshape(-1, 3), r[:, :4].reshape(-1, 3), r[:, -4:].reshape(-1, 3)])
    shirt = np.median(ring, 0); dist = np.linalg.norm(r - shirt, axis=2)
    return np.clip((dist - thr * 0.5) / thr, 0, 1), shirt
ka, kshirt = key(kc, (x0, y0, x1, y1))
# search window in the generated image
X0, Y0, X1, Y1 = max(0, x0 - sr), max(0, y0 - sr), min(im.shape[1], x1 + sr), min(im.shape[0], y1 + sr)
ga, gshirt = key(im, (X0, Y0, X1, Y1))
best = (-1, 1.0, 0, 0)
for s in (0.9, 0.95, 1.0, 1.05, 1.1):
    t = cv2.resize(ka, None, fx=s, fy=s)
    if t.shape[0] >= ga.shape[0] or t.shape[1] >= ga.shape[1]: continue
    r = cv2.matchTemplate(ga, t, cv2.TM_CCORR_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
    if mv > best[0]: best = (mv, s, ml[0], ml[1])
mv, s, mx, my = best; print('match', round(mv, 3), 'scale', s, 'at', X0 + mx, Y0 + my)
t = cv2.resize(ka, None, fx=s, fy=s); th, tw = t.shape; px, py = X0 + mx, Y0 + my
# 1) erase the generated logo inside the matched box (its own mask, dilated) by inpainting
reg = im[py:py + th, px:px + tw]
gm, _ = key(im, (px, py, px + tw, py + th)); gm = cv2.dilate((gm > 0.35).astype(np.uint8) * 255, np.ones((5, 5), np.uint8))
pad = 6; big = im[py - pad:py + th + pad, px - pad:px + tw + pad].copy(); bm = np.zeros(big.shape[:2], np.uint8); bm[pad:pad + th, pad:pad + tw] = gm
clean = cv2.inpaint(big, bm, 5, cv2.INPAINT_TELEA)
# 2) draw the real logo with the generated image's local shading
logo_col = cv2.resize(kc[y0:y1, x0:x1], (tw, th)).astype(np.float32)
# per-channel colour transfer: real logo pixels -> statistics of the generated logo pixels (keeps the CG look)
km = t > 0.5; gl = reg.astype(np.float32)[(key(im, (px, py, px + tw, py + th))[0] > 0.5)]
if km.sum() > 20 and len(gl) > 20:
    src = logo_col[km]; ms, ss = src.mean(0), src.std(0) + 1e-3; mg, sg = gl.mean(0), gl.std(0) + 1e-3
    logo_col = (logo_col - ms) / ss * np.minimum(sg, ss * 1.2) + mg
lum = cv2.GaussianBlur(cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 6)[pad:pad + th, pad:pad + tw]
shade = np.clip(lum / max(1, np.median(lum)), 0.75, 1.2)[..., None]
logo_col = np.clip(logo_col * shade, 0, 255)
a = cv2.GaussianBlur(np.clip((t - 0.3) / 0.45, 0, 1), (0, 0), 0.6)[..., None]
c = clean[pad:pad + th, pad:pad + tw].astype(np.float32)
clean[pad:pad + th, pad:pad + tw] = (c * (1 - a) + logo_col * a).astype(np.uint8)
out = im.copy(); out[py - pad:py + th + pad, px - pad:px + tw + pad] = clean
cv2.imwrite(outp, out); print('ok', outp)
