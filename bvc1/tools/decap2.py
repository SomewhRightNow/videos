# v6 caption removal: glyph mask (top-hat) + its dark shadow ring -> LaMa (big-lama torchscript) on a crop around the caption
import cv2, numpy as np, torch
BOX = {'m2': (240, 860, 840, 1060)}
_M = torch.jit.load('/home/user/Filmler/_engine/tools/lama/big-lama.pt', map_location='cpu').eval()
def mask(img, src='m2'):
    x0, y0, x1, y1 = BOX[src]; roi = img[y0:y1, x0:x1]
    g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    sat = roi.max(2).astype(np.int16) - roi.min(2)
    m = ((th > 40) & (g > 135) & (sat < 70)).astype(np.uint8)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))  # glyph + drop shadow ring
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = m * 255
    return full
@torch.no_grad()
def lama(img, m, pad=64):
    ys, xs = np.where(m > 0)
    if len(ys) == 0: return img
    y0 = max(0, ys.min() - pad); y1 = min(img.shape[0], ys.max() + pad); x0 = max(0, xs.min() - pad); x1 = min(img.shape[1], xs.max() + pad)
    h, w = y1 - y0, x1 - x0; H8, W8 = (h + 7) // 8 * 8, (w + 7) // 8 * 8
    c = cv2.copyMakeBorder(img[y0:y1, x0:x1], 0, H8 - h, 0, W8 - w, cv2.BORDER_REFLECT); mm = cv2.copyMakeBorder(m[y0:y1, x0:x1], 0, H8 - h, 0, W8 - w, cv2.BORDER_CONSTANT, value=0)
    t = torch.from_numpy(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)).permute(2, 0, 1)[None].float() / 255; tm = torch.from_numpy((mm > 0).astype(np.float32))[None, None]
    o = _M(t, tm)[0].permute(1, 2, 0).numpy(); o = np.clip(o * 255, 0, 255).astype(np.uint8)[:h, :w]
    out = img.copy(); reg = out[y0:y1, x0:x1]; sel = m[y0:y1, x0:x1] > 0
    reg[sel] = cv2.cvtColor(o, cv2.COLOR_RGB2BGR)[sel]; return out
def decap2(img, src='m2'): return lama(img, mask(img, src))
if __name__ == '__main__':
    import sys, time
    for t in sys.argv[1:]:
        cap = cv2.VideoCapture('src/m2.mp4'); cap.set(cv2.CAP_PROP_POS_MSEC, float(t) * 1000); ok, f = cap.read()
        s = time.time(); o = decap2(f); print(t, round(time.time() - s, 2))
        cv2.imwrite(f'logs/l2_{t}.jpg', np.hstack([f[800:1120, 200:880], o[800:1120, 200:880]]))
