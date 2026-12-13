# Real-kit composite inits: CC photo of the player (ref/<k>.jpg) framed to 736x1280 by face detection, then the REAL club shirt
# (official product photo, kitsrc/<club>/<nn>.jpg) segmented and laid over the torso. Output out/kc/<k>.png (+ qc_kc.jpg).
# usage: python kitcomp.py [keys...]
import sys, os, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
W, H = 736, 1280
REF = {'t8': 'ref/t8.jpg', 't7': 'ref/t7_full.jpg', 't6': 'ref/t6.jpg', 't5': 'ref/t5.jpg', 't4': 'ref/t4.jpg', 't3': 'ref/t3.jpg', 't2': 'ref/t2.jpg', 't1': 'ref/t1.jpg'}
KIT = {'t8': 'mun/01', 't7': 'mia/01', 't6': 'bar/01', 't5': 'psg/01', 't4': 'liv/01', 't3': 'rma/01', 't2': 'mci/01', 't1': 'psg/01'}
FW = 190; FCX, FCY = 368, 330      # face width / centre in the output frame
SWF = 3.4                          # shoulder width = SWF * face width
BGBLUR = {'t8', 't7', 't3'}   # blur everything except head + shirt (removes leftover old kit, extra people, ad boards)
ADJ = {'t3': dict(sw=3.6), 't7': dict(sw=4.0), 't4': dict(dy=-14, sw=3.65), 't1': dict(sw=3.65), 't8': dict(sw=3.95)}                            # per-key tweaks: {'k': dict(dx=, dy=, sw=, neck=)}

# face (skin, cheek to cheek) centre x, centre y, width in the ORIGINAL ref pixels (read off grid sheets)
FACE = {'t8': (865, 760, 535), 't7': (623, 713, 534), 't6': (956, 1072, 862), 't5': (905, 926, 494),
        't4': (532, 532, 338), 't3': (655, 640, 550), 't2': (884, 884, 535), 't1': (905, 946, 494)}
def face(im, k):
    cx, cy, w = FACE[k]; return (cx - w / 2, cy - w * 0.6, w, w * 1.2)

THR = {'rma': 9, 'mia': 14}
NECKW = {'bar': 0.95, 'rma': 1.0, 'psg': 0.7}
NECKD = {'mun': 0.10, 'mia': 0.06, 'bar': 0.13, 'psg': 0.08, 'liv': 0.08, 'rma': 0.17, 'mci': 0.06}
def shirt(kit, thr=38, gray_bg=False):
    kh, kw = kit.shape[:2]; b = 12
    m = np.full((kh, kw), cv2.GC_PR_BGD, np.uint8); m[:b] = m[-b:] = cv2.GC_BGD; m[:, :b] = m[:, -b:] = cv2.GC_BGD
    m[int(kh * .3):int(kh * .85), int(kw * .3):int(kw * .7)] = cv2.GC_FGD
    bg = np.median(np.concatenate([kit[:b].reshape(-1, 3), kit[-b:].reshape(-1, 3), kit[:, :b].reshape(-1, 3)]), 0)
    far = np.linalg.norm(kit.astype(np.float32) - bg, axis=2) > thr
    m[(m == cv2.GC_PR_BGD) & far] = cv2.GC_PR_FGD
    if gray_bg:   # gradient grey studio backdrop: low-saturation mid-grey pixels are background for sure
        hsv = cv2.cvtColor(kit, cv2.COLOR_BGR2HSV)
        g = (hsv[..., 1] < 22) & (hsv[..., 2] > 90) & (hsv[..., 2] < 215)
        g = cv2.erode(g.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        m[g & (m != cv2.GC_FGD)] = cv2.GC_BGD
    cv2.grabCut(kit, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
    sm = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    sm = cv2.morphologyEx(sm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lbl, st, _ = cv2.connectedComponentsWithStats(sm); big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    sm = np.where(lbl == big, 255, 0).astype(np.uint8)
    cnts, _ = cv2.findContours(sm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); sm = np.zeros_like(sm); cv2.drawContours(sm, cnts, -1, 255, -1)
    return sm

def build(k):
    im = cv2.imread(REF[k]); f = face(im, k)
    if f is None: print(k, 'NO FACE'); return None
    x, y, w, h = f; a = ADJ.get(k, {})
    s = FW / w; M = np.float32([[s, 0, FCX - (x + w / 2) * s], [0, s, FCY - (y + h / 2) * s]])
    base = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
    inside = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), M, (W, H), flags=cv2.INTER_NEAREST)
    soft = cv2.GaussianBlur(base, (0, 0), 18); ia = cv2.GaussianBlur(inside, (0, 0), 10)[..., None].astype(np.float32) / 255
    base = (base * ia + soft * 0.8 * (1 - ia)).astype(np.uint8)   # outside the photo: blurred, dimmed fill (becomes bokeh)
    club = KIT[k].split('/')[0]; kit = cv2.imread(f'kitsrc/{KIT[k]}.jpg'); sm = shirt(kit, THR.get(club, 38), club == 'mia')
    ys, xs = np.nonzero(sm); y0, y1 = ys.min(), ys.max(); mid = int((xs.min() + xs.max()) / 2)
    col = np.nonzero(sm[:, mid - 3:mid + 4].max(1))[0]; k_cy = col.min()
    row = np.nonzero(sm[y0 + int((y1 - y0) * 0.10)])[0]; k_sw = row.max() - row.min()
    cx = FCX + a.get('dx', 0); cy = int(FCY + 0.78 * FW + a.get('dy', 0)); sw = a.get('sw', SWF) * FW
    ks = sw / k_sw; M2 = np.float32([[ks, 0, cx - mid * ks], [0, ks, cy - k_cy * ks]])
    wk = cv2.warpAffine(kit, M2, (W, H), flags=cv2.INTER_AREA); wm = cv2.warpAffine(sm, M2, (W, H)).astype(np.float32)
    # extend the shirt hem to the bottom of the frame (product shot ends at the hem; a mid-shot never shows it)
    hem = int(np.nonzero(wm.max(1) > 128)[0].max())
    if hem < H - 1:
        band = wk[hem - 40:hem - 20]; bm = wm[hem - 40:hem - 20]
        reps = int(np.ceil((H - hem + 40) / 20))
        ext = np.vstack([band] * reps)[:H - (hem - 20)]; extm = np.vstack([bm] * reps)[:H - (hem - 20)]
        wk[hem - 20:] = ext; wm[hem - 20:] = extm
    al = cv2.GaussianBlur(wm, (7, 7), 0) / 255
    # neck: photo neck shows through the collar opening; anything that is not skin between chin and collar
    # (the player's original jacket/polo collar) is painted over with the neck's own skin tone, shaded
    nw = a.get('neck', int(FW * NECKW.get(club, 0.62))); dep = int(NECKD.get(club, 0.08) * sw); chin = int(FCY + 0.6 * FW)
    sk = base[chin + int(0.06 * FW):chin + int(0.2 * FW), cx - int(0.1 * FW):cx + int(0.1 * FW)].reshape(-1, 3)
    skin = np.median(sk, 0).astype(np.float32)
    zone = np.zeros((H, W), np.uint8)
    cv2.fillPoly(zone, [np.array([(cx - int(0.30 * FW), chin + int(0.12 * FW)), (cx + int(0.30 * FW), chin + int(0.12 * FW)),
                                  (cx + nw // 2 + 30, cy + dep), (cx - nw // 2 - 30, cy + dep)], np.int32)], 255)
    dist = np.linalg.norm(base.astype(np.float32) - skin, axis=2)
    bad = ((zone > 0) & (dist > 70)).astype(np.uint8) * 255
    bad = cv2.dilate(bad, np.ones((5, 5), np.uint8))
    yy = np.arange(H, dtype=np.float32)[:, None]; shade = np.clip(1.0 - (yy - chin) / max(1, (cy + dep - chin)) * 0.45, 0.5, 1.0)
    fill = (skin[None, None, :] * shade[..., None]) * np.ones((H, W, 1), np.float32)
    ba = cv2.GaussianBlur(bad, (0, 0), 4)[..., None].astype(np.float32) / 255
    base = (base * (1 - ba) + fill * ba).astype(np.uint8)
    neck = np.zeros((H, W), np.uint8)
    cv2.ellipse(neck, (cx, cy), (nw // 2, dep), 0, 0, 360, 255, -1); neck[:cy] = np.where(zone[:cy] > 0, 255, neck[:cy])
    hole = cv2.GaussianBlur(neck, (0, 0), 2.5).astype(np.float32) / 255
    al = al * (1 - hole)
    # match the shirt's brightness to the photo's light a little (product shots are flat and bright)
    lum = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY).astype(np.float32)[al > 0.5].mean() / 255
    gain = 0.82 + 0.25 * lum
    if k in BGBLUR:
        keep = np.zeros((H, W), np.uint8)
        cv2.ellipse(keep, (FCX, int(FCY - 0.12 * FW)), (int(1.0 * FW), int(1.22 * FW)), 0, 0, 360, 255, -1)
        cv2.rectangle(keep, (cx - int(0.45 * FW), FCY), (cx + int(0.45 * FW), cy + 10), 255, -1)
        kf = cv2.GaussianBlur(keep, (0, 0), 9)[..., None].astype(np.float32) / 255
        bl = cv2.GaussianBlur(base, (0, 0), 22).astype(np.float32) * 0.85
        base = (base * kf + bl * (1 - kf)).astype(np.uint8)
    out = (base * (1 - al[..., None]) + np.clip(wk * gain, 0, 255) * al[..., None]).astype(np.uint8)
    os.makedirs('out/kc', exist_ok=True); cv2.imwrite(f'out/kc/{k}.png', out)
    return out

keys = sys.argv[1:] or list(REF)
t = []
for k in keys:
    o = build(k)
    if o is not None:
        o = cv2.resize(o, (276, 480)); cv2.putText(o, k, (6, 24), 0, 0.8, (0, 255, 255), 2); t.append(o)
cv2.imwrite('qc_kc.jpg', np.hstack(t)); print('ok', len(t))
