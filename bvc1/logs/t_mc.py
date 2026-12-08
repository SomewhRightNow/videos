import sys, cv2, numpy as np
sys.path.insert(0, 'tools'); from decap2 import lama
def mc_mask(img):
    x0, y0, x1, y1 = 300, 620, 790, 820; roi = img[y0:y1, x0:x1]
    g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    b, gg, r = [roi[..., i].astype(int) for i in range(3)]
    m = ((th > 25) & (g > 110)) | ((b > 140) & (gg > 140) & (b - r > 35))
    m = cv2.dilate(m.astype(np.uint8) * 255, np.ones((5, 5), np.uint8), 3)
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    cv2.circle(full, (540, 720), 88, 255, -1)          # translucent badge disc
    full = full | np.roll(np.roll(full, 10, 0), 8, 1)  # drop shadow
    return full
out = []
for t in (0.8, 3.6, 6.2, 8.0):
    cap = cv2.VideoCapture('src/m3.mp4'); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
    o = lama(f, mc_mask(f)); out.append(np.hstack([f[560:900, 250:850], o[560:900, 250:850]]))
cv2.imwrite('logs/mc.jpg', np.vstack(out))
