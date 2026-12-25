# The World Amazes — photoreal Earth logo + banner from NASA Blue Marble / Earth-at-night textures.
# Textures (public domain, NASA Visible Earth, via turban/webgl-earth + three.js examples): tex/2_no_clouds_4k.jpg,
# tex/fair_clouds_4k.png, tex/earth_lights_2048.png.   python3 earth.py
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/home/user/Filmler/kanal4/brand'; F = '/home/user/Filmler/fonts'; os.makedirs(f'{D}/out', exist_ok=True)
ld = lambda f, m='RGB': np.asarray(Image.open(f'{D}/tex/{f}').convert(m), dtype=np.float32) / 255.0
DAY, NIGHT, CLOUD = ld('2_no_clouds_4k.jpg'), ld('earth_lights_2048.png'), ld('fair_clouds_4k.png', 'RGBA')[..., 3] * 0.8
GREEN = (46, 229, 157)

def sample(tex, lat, lon):
    h, w = tex.shape[:2]; u = (lon / (2 * np.pi) + 0.5) % 1.0 * (w - 1); v = (0.5 - lat / np.pi) * (h - 1)
    x0 = np.floor(u).astype(int); y0 = np.clip(np.floor(v).astype(int), 0, h - 2); fx = u - x0; fy = v - y0; x1 = (x0 + 1) % w
    if tex.ndim == 2: tex = tex[..., None]; fx, fy = fx[..., None], fy[..., None]
    else: fx, fy = fx[..., None], fy[..., None]
    out = (tex[y0, x0] * (1 - fx) + tex[y0, x1] * fx) * (1 - fy) + (tex[y0 + 1, x0] * (1 - fx) + tex[y0 + 1, x1] * fx) * fy
    return out[..., 0] if out.shape[-1] == 1 else out

def rot(lat0, lon0, roll=0.0):
    """Camera basis: forward looks at (lat0, lon0) from outside; returns 3x3 (rows = right, up, toward-viewer) in world."""
    la, lo = math.radians(lat0), math.radians(lon0)
    z = np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])   # toward viewer
    x = np.cross([0, 1, 0], z); x /= np.linalg.norm(x); y = np.cross(z, x)
    r = math.radians(roll); x, y = x * math.cos(r) + y * math.sin(r), -x * math.sin(r) + y * math.cos(r)
    return np.stack([x, y, z])

def render(W, H, cx, cy, R, lat0, lon0, sun, roll=0.0, ss=2, lights=1.6, atmo=0.06, exposure=1.0):
    """Orthographic Earth. sun = direction in CAMERA space (x right, y up, z toward viewer). Returns RGB float."""
    Ws, Hs = W * ss, H * ss; yy, xx = np.mgrid[0:Hs, 0:Ws].astype(np.float32)
    px = (xx / ss - cx) / R; py = -(yy / ss - cy) / R; rr = px * px + py * py
    inside = rr < 1.0; pz = np.sqrt(np.clip(1 - rr, 0, 1))
    M = rot(lat0, lon0, roll); s = np.asarray(sun, np.float32); s /= np.linalg.norm(s)
    img = np.zeros((Hs, Ws, 3), np.float32)
    nx, ny, nz = px[inside], py[inside], pz[inside]
    wv = np.stack([nx, ny, nz], -1) @ M                       # world vector
    lat = np.arcsin(np.clip(wv[:, 1], -1, 1)); lon = np.arctan2(wv[:, 0], wv[:, 2])
    day = sample(DAY, lat, lon); cl = sample(CLOUD, lat, lon); nl = sample(NIGHT, lat, lon)
    ndl = nx * s[0] + ny * s[1] + nz * s[2]
    lit = np.clip(ndl, 0, 1)[:, None]
    twilight = np.clip((ndl + 0.12) / 0.24, 0, 1)[:, None]    # soft terminator
    dayc = day ** 1.1 * 1.15; dayc = dayc * (1 - cl[:, None] * 0.85) + cl[:, None] * 0.95
    ocean = np.clip((day[:, 2] - day[:, 0]) * 3, 0, 1)
    hv = s + np.array([0, 0, 1], np.float32); hv /= np.linalg.norm(hv)
    spec = np.clip(nx * hv[0] + ny * hv[1] + nz * hv[2], 0, 1) ** 60 * ocean * (1 - cl) * 0.55
    col = dayc * (0.04 + 0.96 * lit) * twilight + spec[:, None] * np.array([1.0, 0.95, 0.85]) * twilight
    city = (nl ** 1.4) * np.array([1.0, 0.78, 0.45]) * lights * (1 - twilight) * (1 - cl[:, None] * 0.6)
    col = col + city
    fres = (1 - nz) ** 3; sky = np.array([0.30, 0.55, 1.0])
    col = col + fres[:, None] * sky * (0.15 + 0.85 * np.clip(ndl + 0.25, 0, 1))[:, None] * 0.9
    img[inside] = col
    # atmosphere outside the disc
    d = np.sqrt(rr) - 1.0; out = (~inside) & (d < 0.25)
    if out.any():
        ox, oy = px[out] / np.sqrt(rr[out]), py[out] / np.sqrt(rr[out])
        sl = np.clip(ox * s[0] + oy * s[1] + 0.35, 0, 1.35)
        g = np.exp(-d[out] / atmo)
        warm = np.clip(ox * s[0] + oy * s[1], 0, 1) ** 6
        c = (sky * (1 - warm[:, None]) + np.array([1.0, 0.6, 0.3]) * warm[:, None]) * (g * sl)[:, None]
        img[out] = c
    img = 1 - np.exp(-img * exposure * 1.6)                    # filmic tone map
    im = Image.fromarray((np.clip(img, 0, 1) ** (1 / 1.05) * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    return im

def stars(W, H, n, seed=3):
    im = Image.new('RGB', (W, H), (2, 4, 10)); d = ImageDraw.Draw(im); random.seed(seed)
    for _ in range(n):
        x, y = random.randrange(W), random.randrange(H); b = int(random.random() ** 3 * 200) + 30; s = random.choice((1, 1, 1, 2))
        d.ellipse([x, y, x + s - 1, y + s - 1], fill=(b, b, min(255, b + 15)))
    return im

def screen(a, b): return Image.fromarray((255 - (255 - np.asarray(a, np.float32)) * (255 - np.asarray(b, np.float32)) / 255).astype(np.uint8))

