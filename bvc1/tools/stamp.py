# m3 'MAN CITY' overlay -> remove the cyan text (tophat/cyan mask + shadow, Telea) and cover the translucent badge with the real City crest (ESPN 382)
import numpy as np, cv2, os
from PIL import Image, ImageFilter
_C = Image.open(os.path.join(os.path.dirname(__file__), '..', 'logs', 'city.png')).convert('RGBA'); _C.thumbnail((330, 330), Image.LANCZOS)
def stamp(img):
    x0, y0, x1, y1 = 330, 640, 760, 800
    roi = img[y0:y1, x0:x1]; g = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    b, gg, r = [roi[..., i].astype(int) for i in range(3)]
    m = ((th > 30) & (g > 120)) | ((b > 150) & (gg > 150) & (b - r > 40))
    m = cv2.dilate(m.astype(np.uint8) * 255, np.ones((5, 5), np.uint8), 3)
    full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    full = full | np.roll(np.roll(full, 10, 0), 8, 1)
    out = cv2.inpaint(img, full, 9, cv2.INPAINT_TELEA)
    pil = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)).convert('RGBA'); cr = _C
    sh = Image.new('RGBA', pil.size); s2 = Image.new('RGBA', cr.size, (0, 0, 0, 0)); s2.putalpha(cr.getchannel('A').point(lambda v: int(v * 0.55)))
    sh.alpha_composite(s2, (540 - cr.width // 2 + 8, 720 - cr.height // 2 + 12)); sh = sh.filter(ImageFilter.GaussianBlur(10))
    pil.alpha_composite(sh); pil.alpha_composite(cr, (540 - cr.width // 2, 720 - cr.height // 2))
    return cv2.cvtColor(np.asarray(pil.convert('RGB')), cv2.COLOR_RGB2BGR)
