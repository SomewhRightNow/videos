# remove the source edits' centre caption: bright/near-white (or gold) glyph pixels inside the caption box -> mask -> cv2 inpaint (Telea)
import cv2, numpy as np
BOX = {'m2': (240, 860, 840, 1060), 'm3': (230, 650, 850, 790), 'm1': (130, 255, 446, 320)}  # x0,y0,x1,y1 in source px
def decap(img, src):
    x0, y0, x1, y1 = BOX[src]; roi = img[y0:y1, x0:x1]
    g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    k = 21 if src == 'm2' else 13
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    sat = roi.max(2).astype(np.int16) - roi.min(2)
    m = ((th > 45) & (g > 140) & (sat < 60)).astype(np.uint8)
    if src == 'm3': m = ((th > 40) & (g > 140)).astype(np.uint8)
    keep = cv2.dilate(m, np.ones((5, 5), np.uint8), 2 if src == 'm1' else 3)
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = keep * 255
    return cv2.inpaint(img, full, 9, cv2.INPAINT_TELEA), full
if __name__ == '__main__':
    import sys, glob, os
    for p in sorted(glob.glob('logs/cap_*.png')):
        src = os.path.basename(p).split('_')[1]; im = cv2.imread(p); out, m = decap(im, src)
        x0, y0, x1, y1 = BOX[src]; pad = 40
        a = im[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]; b = out[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
        cv2.imwrite(p.replace('cap_', 'dc_'), np.vstack([a, b]))
