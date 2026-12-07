# remove the source edits' centre caption: bright/near-white (or gold) glyph pixels inside the caption box -> mask -> cv2 inpaint (Telea)
import cv2, numpy as np
BOX = {'m2': (240, 860, 840, 1060), 'm3': (230, 650, 850, 790), 'm1': (130, 255, 446, 320)}  # x0,y0,x1,y1 in source px
def decap(img, src):
    x0, y0, x1, y1 = BOX[src]; roi = img[y0:y1, x0:x1].astype(np.int16)
    mx = roi.max(2); mn = roi.min(2)
    if src == 'm3': m = (mx > 200) & (roi[..., 2] > 170) & (roi[..., 1] > 150)   # gold/white text
    else: m = (mn > 195)                                                          # white text
    # keep only glyph-like components (thin), drop big bright areas (shirts, sky)
    m = m.astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for k in range(1, n):
        w, h, a = st[k, 2], st[k, 3], st[k, 4]
        if a < 4000 and h < (y1 - y0) * 0.9: keep[lab == k] = 1
    keep = cv2.dilate(keep, np.ones((7, 7), np.uint8), 2)
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = keep * 255
    return cv2.inpaint(img, full, 6, cv2.INPAINT_TELEA), full
if __name__ == '__main__':
    import sys, glob, os
    for p in sorted(glob.glob('logs/cap_*.png')):
        src = os.path.basename(p).split('_')[1]; im = cv2.imread(p); out, m = decap(im, src)
        x0, y0, x1, y1 = BOX[src]; pad = 40
        a = im[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]; b = out[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
        cv2.imwrite(p.replace('cap_', 'dc_'), np.vstack([a, b]))
