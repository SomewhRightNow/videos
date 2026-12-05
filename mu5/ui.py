# Phone screen UI (brand-less, own fonts) + chroma-key compositor for the green phone screens of mu5.
# table(): real ESPN Premier League standings, scrolling; notif(): result notifications sliding in. No club/league logos.
import json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
F = '/home/user/Filmler/fonts/'
def fO(s): return ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
def fB(s): return ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s)
import os
_CM = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'crests/map.json')))
_CC = {}
def crest(team, size):
    k = (team, size)
    if k not in _CC:
        tid = _CM.get(team, {}).get('id'); p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'crests/{tid}.png')
        _CC[k] = Image.open(p).convert('RGBA').resize((size, size), Image.LANCZOS) if tid and os.path.exists(p) else None
    return _CC[k]
BG = (10, 12, 20); ROW = (22, 25, 38); TXT = (232, 234, 240); DIM = (140, 145, 160); RED = (214, 30, 40); ZONE = (90, 22, 30)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def table(rows, scroll, w=640, h=1320, hi='Man Utd', head='LEAGUE TABLE · MATCHDAY 13'):
    """scroll 0..1 = top..bottom. Portrait or landscape (w>h) layout; row height scales with screen height."""
    land = w > h
    rh = int(h / (7.2 if land else 11.5)); hh = int(rh * 1.25)
    im = Image.new('RGB', (w, h), BG); d = ImageDraw.Draw(im)
    fr = fO(int(rh * 0.42)); fs = fO(int(rh * 0.3))
    total = len(rows) * rh; view = h - hh; off = int(ease(scroll) * max(0, total - view))
    for i, r in enumerate(rows):
        y = hh + i * rh - off
        if y < hh - rh or y > h: continue
        me = r['team'] == hi; zone = r['r'] >= 18
        d.rectangle([0, y + 2, w, y + rh - 2], fill=RED if me else (ZONE if zone else ROW))
        c = (255, 255, 255) if me else TXT
        d.text((int(w * 0.07), y + rh / 2), str(r['r']), font=fr, fill=c, anchor='mm')
        cs = int(rh * 0.62); cr = crest(r['team'], cs)
        if cr: im.paste(cr, (int(w * 0.13), int(y + (rh - cs) / 2)), cr)
        d.text((int(w * 0.13) + cs + int(rh * 0.2), y + rh / 2), r['team'].upper(), font=fr, fill=c, anchor='lm')
        if land: d.text((int(w * 0.70), y + rh / 2), r['gp'], font=fr, fill=c if me else DIM, anchor='mm')
        d.text((int(w * 0.90), y + rh / 2), r['pts'], font=fr, fill=c, anchor='mm')
        if r['r'] == 17: d.line([0, y + rh - 1, w, y + rh - 1], fill=RED, width=max(2, rh // 18))
    d.rectangle([0, 0, w, hh], fill=(16, 18, 30))
    d.text((int(w * 0.07), hh * 0.45), head, font=fs, fill=TXT, anchor='lm')
    if land: d.text((int(w * 0.70), hh * 0.82), 'P', font=fs, fill=DIM, anchor='mm')
    d.text((int(w * 0.90), hh * 0.82), 'PTS', font=fs, fill=DIM, anchor='mm')
    return im

def notif(items, t, w=1320, h=640, clock='16:58'):
    """Lock screen with result cards; items = [(t_in, line1, line2)]; newest card on top, slides+fades in."""
    im = Image.new('RGB', (w, h), (14, 16, 28)); d = ImageDraw.Draw(im)
    for yy in range(h):  # soft gradient wallpaper
        c = int(14 + 22 * yy / h); d.line([0, yy, w, yy], fill=(c, c - 4, c + 18))
    land = w > h; u = h if land else w
    d.text((w / 2, u * 0.16), clock, font=fO(int(u * 0.17)), fill=(240, 242, 248), anchor='mm')
    shown = [it for it in items if t >= it[0]]
    ch = int(u * 0.2); cw = int(w * 0.86); x0 = (w - cw) // 2; y = int(u * 0.33)
    for k, it in enumerate(reversed(shown)):
        t0, a, b = it[:3]; hm, aw = (it[3], it[4]) if len(it) > 4 else (None, None)
        e = ease((t - t0) / 0.35) if k == 0 else 1.0
        yy = y + k * (ch + int(u * 0.03)) - int((1 - e) * ch * 0.6)
        if yy > h: break
        card = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([0, 0, cw, ch], int(ch * 0.22), fill=(245, 245, 250, int(235 * e)))
        r = int(ch * 0.28); cd.ellipse([int(ch * 0.2), ch / 2 - r, int(ch * 0.2) + 2 * r, ch / 2 + r], fill=(RED[0], RED[1], RED[2], int(255 * e)))
        cd.text((int(ch * 0.2) + r, ch / 2), 'FT', font=fO(int(r * 0.8)), fill=(255, 255, 255, int(255 * e)), anchor='mm')
        cs = int(ch * 0.5)
        for j, tm in enumerate([hm, aw]):
            cr = crest(tm, cs) if tm else None
            if cr: cr2 = cr.copy(); cr2.putalpha(Image.eval(cr.getchannel('A'), lambda v: int(v * e))); card.paste(cr2, (cw - int(ch * 0.2) - (2 - j) * cs - (1 - j) * int(ch * 0.08), int((ch - cs) / 2)), cr2)
        cd.text((int(ch * 0.2) + 2 * r + int(ch * 0.2), ch * 0.36), a, font=fO(int(ch * 0.26)), fill=(20, 20, 28, int(255 * e)), anchor='lm')
        cd.text((int(ch * 0.2) + 2 * r + int(ch * 0.2), ch * 0.7), b, font=fO(int(ch * 0.2)), fill=(90, 92, 105, int(255 * e)), anchor='lm')
        im.paste(card, (x0, yy), card)
    return im

class Screen:
    """Green-screen phone in a still or clip frame: finds the green quad once (or per frame), warps UI into it, keeps fingers."""
    def __init__(self, img_bgr):
        self.fit(img_bgr)
    def fit(self, img):
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        g = ((hsv[..., 0] > 40) & (hsv[..., 0] < 85) & (hsv[..., 1] > 90) & (hsv[..., 2] > 90)).astype(np.uint8) * 255
        n, lab, st, _ = cv2.connectedComponentsWithStats(g)
        i = max(range(1, n), key=lambda j: st[j, 4]); g = ((lab == i) * 255).astype(np.uint8)
        g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))  # fill tracking dots
        cs, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); c = max(cs, key=cv2.contourArea)
        hull = cv2.convexHull(c); rect = cv2.minAreaRect(hull); q = cv2.boxPoints(rect)
        # order corners TL, TR, BR, BL
        s = q.sum(1); df = np.diff(q, axis=1).ravel()
        self.q = np.float32([q[np.argmin(s)], q[np.argmin(df)], q[np.argmax(s)], q[np.argmax(df)]])
        self.hullmask = np.zeros(g.shape, np.uint8); cv2.fillConvexPoly(self.hullmask, hull, 255)
        self.w = int(np.linalg.norm(self.q[1] - self.q[0])); self.h = int(np.linalg.norm(self.q[3] - self.q[0]))
    def alpha(self, img):
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.int16)
        gr = np.clip((hsv[..., 1] - 70) / 60.0, 0, 1) * ((hsv[..., 0] > 38) & (hsv[..., 0] < 88))
        a = np.maximum(gr, 0).astype(np.float32)
        a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))  # dots -> screen
        a = np.minimum(a, self.hullmask / 255.0); return cv2.GaussianBlur(a, (0, 0), 1.2)[..., None]
    def put(self, img, ui_pil):
        """img: BGR uint8; ui_pil rendered at (self.w, self.h). Returns BGR with screen replaced; green spill removed on edges."""
        ui = cv2.cvtColor(np.asarray(ui_pil.convert('RGB').resize((self.w, self.h), Image.LANCZOS)), cv2.COLOR_RGB2BGR)
        src = np.float32([[0, 0], [self.w, 0], [self.w, self.h], [0, self.h]])
        M = cv2.getPerspectiveTransform(src, self.q)
        warped = cv2.warpPerspective(ui, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_CUBIC)
        a = self.alpha(img); out = img.astype(np.float32) * (1 - a) + warped.astype(np.float32) * a
        # despill: clamp green channel to max(r,b) near the screen
        ring = cv2.dilate(self.hullmask, np.ones((31, 31), np.uint8)) > 0
        o = out; gch = o[..., 1]; lim = np.maximum(o[..., 0], o[..., 2]); gch[ring] = np.minimum(gch[ring], lim[ring] * 1.05)
        return np.clip(o, 0, 255).astype(np.uint8)
