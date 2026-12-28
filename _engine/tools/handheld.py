"""GERÇEK el kamerası sarsıntısı (camera_shakify, Ian Hubert + Nathan Vegdahl; veri CC0) — 28.12.
from handheld import shake;  dx, dy, rot = shake(t, 'investigation', amt=1.0, W=1440)   # piksel, piksel, derece (t saniye, sorunsuz döngü)
Türler: investigation (ağır belgesel), the_closeup (yakın plan, en sakin), the_wedding, walk_to_the_store (yürüyüş), handycam_run (koşu), out_car_window, bike_on_gravel_2d, spaceship_shake_2d, the_zeek_2d
warp(img, t, ...) -> kare: sarsıntı + kenar boşluğu kadar büyütme (siyah kenar çıkmaz). Futbol kliplerinde KULLANMA (zoom yok kuralı); sadece foto/3D/animasyon sahneleri."""
import json, os, math, numpy as np
_D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shake_data.json')))
def _v(c, x):
    if not c: return 0.
    n = len(c); i = int(math.floor(x)); f = x - i; return c[i % n] * (1 - f) + c[(i + 1) % n] * f
_M = {}
def _s(k):  # tür başına normalizasyon: ortalama çıkar, yayılımı ölç
    if k not in _M:
        ch = _D[k]['ch']; g = lambda n: np.array(ch.get(n) or [0.])
        yaw = g('rotation_euler1') if np.ptp(g('rotation_euler1')) > 0 else g('location0'); pit = g('rotation_euler0') if np.ptp(g('rotation_euler0')) > 0 else g('location1'); rol = g('rotation_euler2')
        s = max(yaw.std(), pit.std(), 1e-6); _M[k] = ([list((a - a.mean()) / s) for a in (yaw, pit)] + [list(rol - rol.mean())], _D[k]['fps'])
    return _M[k]
def shake(t, kind='investigation', amt=1.0, W=1440, speed=1.0):
    (a, b, r), fps = _s(kind); x = t * fps * speed; k = amt * W * .0055
    return -_v(a, x) * k, _v(b, x) * k, max(-1.2, min(1.2, math.degrees(_v(r, x)) * .35 * amt))
def warp(img, t, kind='investigation', amt=1.0, speed=1.0):
    import cv2
    H, W = img.shape[:2]; dx, dy, rot = shake(t, kind, amt, W, speed); m = .0055 * 3.2 * amt * W
    dx, dy = max(-m, min(m, dx)), max(-m, min(m, dy)); z = 1 + 2 * (m + math.sin(math.radians(1.2 * min(1, amt))) * max(H, W) / 2 * .5) / min(H, W)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), rot, z); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
