# Orthographic night globe with great-circle route (raster land mask from Natural Earth 110m, public domain)
import json, math, numpy as np, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
P = os.path.dirname(os.path.abspath(__file__))
FD = '/home/user/Filmler/fonts'
def land_mask(w=4096, h=2048):
    cache = f'{P}/build/landmask.npy'
    if os.path.exists(cache): return np.load(cache)
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    g = json.load(open(f'{P}/ref/land110.geojson'))
    for f in g['features']:
        geom = f['geometry']; polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poly in polys:
            for k, ring in enumerate(poly):
                pts = [((lo + 180) / 360 * w, (90 - la) / 180 * h) for lo, la in ring]
                d.polygon(pts, fill=255 if k == 0 else 0)
    m = np.array(im.filter(ImageFilter.GaussianBlur(1.2))) / 255.0
    np.save(cache, m); return m
M = None
def ll2v(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
def slerp(a, b, t):
    om = math.acos(max(-1, min(1, float(a @ b)))); return (math.sin((1 - t) * om) * a + math.sin(t * om) * b) / math.sin(om)
def v2ll(v):
    return math.degrees(math.asin(v[2])), math.degrees(math.atan2(v[1], v[0]))
def frame(W, H, clat, clon, R, cx, cy, routes=(), pins=(), tilt_glow=1.0):
    """routes: list of (pts_latlon_list, progress 0..1, color); pins: (lat, lon, label, side)"""
    global M
    if M is None: M = land_mask()
    mh, mw = M.shape
    img = np.zeros((H, W, 3), np.float32)
    # background: deep navy vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rr = np.hypot((xx - cx) / W, (yy - cy) / H)
    bg = np.clip(1 - rr * 1.2, 0, 1)[..., None] * np.array([10, 18, 34], np.float32) + np.array([3, 5, 10], np.float32)
    img[:] = bg
    E = int(R * 0.14); x0, x1, y0, y1 = max(0, int(cx - R - E)), min(W, int(cx + R + E)), max(0, int(cy - R - E)), min(H, int(cy + R + E))
    X = (xx[y0:y1, x0:x1] - cx) / R; Y = -(yy[y0:y1, x0:x1] - cy) / R
    r2 = X * X + Y * Y; inside = r2 <= 1
    Z = np.sqrt(np.clip(1 - r2, 0, 1))
    phi, lam = math.radians(clat), math.radians(clon)
    # inverse orthographic
    rho = np.sqrt(r2); c = np.arcsin(np.clip(rho, 0, 1))
    with np.errstate(invalid='ignore', divide='ignore'):
        lat = np.arcsin(np.clip(np.cos(c) * math.sin(phi) + np.where(rho > 0, Y * np.sin(c) * math.cos(phi) / rho, 0), -1, 1))
        lon = lam + np.arctan2(X * np.sin(c), rho * np.cos(c) * math.cos(phi) - Y * np.sin(c) * math.sin(phi))
    lon = (np.degrees(lon) + 180) % 360 - 180; lat = np.degrees(lat)
    li = np.clip(((90 - lat) / 180 * mh).astype(int), 0, mh - 1); lj = np.clip(((lon + 180) / 360 * mw).astype(int), 0, mw - 1)
    land = M[li, lj]
    shade = (0.35 + 0.65 * Z)[..., None]
    ocean = np.array([14, 32, 58], np.float32); landc = np.array([58, 74, 92], np.float32)
    col = (ocean * (1 - land[..., None]) + landc * land[..., None]) * shade
    # graticule
    g = ((np.abs(((lat + 90) % 15) - 7.5) > 7.32) | (np.abs(((lon + 180) % 15) - 7.5) > 7.32)) & inside
    col[g] += np.array([10, 16, 26]) * Z[g][..., None]
    rim = np.clip((r2 - 0.86) / 0.14, 0, 1)[..., None]
    col = col * (1 - 0.35 * rim) + np.array([60, 120, 190], np.float32) * 0.35 * rim
    sub = img[y0:y1, x0:x1]; sub[inside] = col[inside]
    # atmosphere glow
    d = np.sqrt(r2); glow = np.clip(1 - (d - 1) / 0.09, 0, 1) * (d > 1)
    sub += (glow ** 2)[..., None] * np.array([40, 90, 160], np.float32) * tilt_glow
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
    cv = ll2v(clat, clon)
    def proj(la, lo):
        la_, lo_ = math.radians(la), math.radians(lo)
        x = math.cos(la_) * math.sin(lo_ - lam)
        y = math.cos(phi) * math.sin(la_) - math.sin(phi) * math.cos(la_) * math.cos(lo_ - lam)
        z = math.sin(phi) * math.sin(la_) + math.cos(phi) * math.cos(la_) * math.cos(lo_ - lam)
        return cx + x * R, cy - y * R, z
    head = None
    for pts, prog, color in routes:
        n = max(2, int(len(pts) * prog)); seg = [proj(*p) for p in pts[:n]]
        for wdt, a in ((14, 50), (8, 110), (4, 255)):
            for (xa, ya, za), (xb, yb, zb) in zip(seg, seg[1:]):
                if za > 0 and zb > 0: dr.line([(xa, ya), (xb, yb)], fill=color + (a,), width=wdt)
        if 0 < prog < 1 and seg[-1][2] > 0: head = seg[-1]
    glowl = lay.filter(ImageFilter.GaussianBlur(6))
    im = Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'), glowl), lay)
    dr = ImageDraw.Draw(im)
    fl = ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', 34)
    for la, lo, label, side in pins:
        x, y, z = proj(la, lo)
        if z <= 0.05: continue
        dr.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(255, 255, 255, 255), outline=(255, 178, 32, 255), width=5)
        tw = dr.textlength(label, font=fl)
        tx = x + 26 if side == 'r' else x - 26 - tw
        dr.rounded_rectangle([tx - 14, y - 26, tx + tw + 14, y + 26], 8, fill=(6, 10, 18, 215))
        dr.text((tx, y - 19), label, font=fl, fill=(255, 255, 255, 255))
    if head:
        x, y, _ = head
        dr.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 178, 32, 255)); dr.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255, 255))
    return im.convert('RGB')
def gc(a, b, n=400):
    va, vb = ll2v(*a), ll2v(*b); return [v2ll(slerp(va, vb, t)) for t in np.linspace(0, 1, n)]
SIN, JFK, SYD, LHR = (1.36, 103.99), (40.64, -73.78), (-33.95, 151.18), (51.47, -0.45)
if __name__ == '__main__':
    r = gc(SIN, JFK); mid = r[len(r) // 2]
    frame(2560, 1440, 30, 150, 600, 1280, 760, [(r, 0.7, (255, 178, 32))],
          [(*SIN, 'SINGAPORE', 'r'), (*JFK, 'NEW YORK', 'l')]).save('/tmp/claude-0/s/785881050587/scratchpad/globe_test.jpg', quality=85)
    print(mid)
