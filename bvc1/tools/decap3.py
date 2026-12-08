# v8: remove ONLY 'No problem' (m2 centre) + bottom watermarks (m2 'Arpanx', m3 '2026 AMAN ALL RIGHTS RESERVED') with LaMa; rest untouched
import cv2, numpy as np
from decap2 import lama, mask as cap_mask
def _glyph(img, box, k=21, th_=35, g_=120, dil=9):
    x0, y0, x1, y1 = box; roi = img[y0:y1, x0:x1]; g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    b, gg, r = [roi[..., i].astype(int) for i in range(3)]
    m = ((th > th_) & (g > g_)) | ((b > 170) & (gg > 170) & (b - r > 30))
    m = cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (dil, dil)))
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = m * 255; return full
def _rect(img, box):
    m = np.zeros(img.shape[:2], np.uint8); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = 255; return m
def clean(img, src, a):
    if src == 'm2':
        img = lama(img, cap_mask(img, 'm2'))            # '8 December' / 'No problem'
        img = lama(img, _rect(img, (465, 1500, 610, 1588)))              # Arpanx
    if src == 'm3':
        img = lama(img, _rect(img, (285, 1266, 795, 1322)))  # AMAN line
    return img
