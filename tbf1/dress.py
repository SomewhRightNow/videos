# Dress a generated character in a REAL kit (product photo, kitsrc/<club>/<nn>.jpg): segment the shirt from its plain background,
# scale/align it to the character's collar + shoulders, keep the character's head/neck/arms on top, and write an init for a light img2img.
# usage: python dress.py <char.png> <kit.jpg> <collar_x> <collar_y> <shoulder_w> <out.png> [neck_w]
import sys, cv2, numpy as np
ch_p, kit_p, cx, cy, sw, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
neck_w = int(sys.argv[7]) if len(sys.argv) > 7 else 150
ch = cv2.imread(ch_p); H, W = ch.shape[:2]
kit = cv2.imread(kit_p); kh, kw = kit.shape[:2]
# 1) shirt mask: grabcut seeded by "background = border band", "foreground = centre column"
m = np.full((kh, kw), cv2.GC_PR_BGD, np.uint8)
b = 12; m[:b] = m[-b:] = cv2.GC_BGD; m[:, :b] = m[:, -b:] = cv2.GC_BGD
m[int(kh * .35):int(kh * .8), int(kw * .42):int(kw * .58)] = cv2.GC_FGD
bg = np.median(np.concatenate([kit[:b].reshape(-1, 3), kit[-b:].reshape(-1, 3)]), 0)
far = np.linalg.norm(kit.astype(np.float32) - bg, axis=2) > 40
m[(m == cv2.GC_PR_BGD) & far] = cv2.GC_PR_FGD
cv2.grabCut(kit, m, None, np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64), 4, cv2.GC_INIT_WITH_MASK)
sm = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
n, lbl, st, _ = cv2.connectedComponentsWithStats(sm); big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); sm = np.where(lbl == big, 255, 0).astype(np.uint8)
ys, xs = np.nonzero(sm); y0, y1 = ys.min(), ys.max()
# 2) kit reference points: collar centre = top of the mask near the centre column; shoulder width at 9% of the shirt height
mid = int(np.median(xs)); col = np.nonzero(sm[:, mid - 3:mid + 4].max(1))[0]; k_cy = col.min()
row = np.nonzero(sm[y0 + int((y1 - y0) * 0.09)])[0]; k_sw = row.max() - row.min()
s = sw / k_sw; M = np.float32([[s, 0, cx - mid * s], [0, s, cy - k_cy * s]])
wk = cv2.warpAffine(kit, M, (W, H), flags=cv2.INTER_AREA); wm = cv2.warpAffine(sm, M, (W, H), flags=cv2.INTER_LINEAR)
# 3) neck stays in front of the collar opening; arms/skin outside the shirt stay from the character
a = cv2.GaussianBlur(wm, (5, 5), 0).astype(np.float32) / 255
neck = np.zeros((H, W), np.uint8); cv2.ellipse(neck, (cx, cy - 6), (neck_w // 2, int(neck_w * 0.30)), 0, 0, 360, 255, -1)
neck[:cy - 6] = 255; a[cv2.GaussianBlur(neck, (9, 9), 0) > 128] = 0
a = a[..., None]
res = (ch * (1 - a) + wk * a).astype(np.uint8)
cv2.imwrite(out, res); cv2.imwrite(out.replace('.png', '_m.png'), (a[..., 0] * 255).astype(np.uint8))
print('dress ok', out, 'scale', round(s, 3))
