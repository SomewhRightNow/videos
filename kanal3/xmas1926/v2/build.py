#!/usr/bin/env python3
"""Christmas 1926, v2 'documentary' look (user 17.12: 'yapay zeka olduğu çok belli, Prof video olmalı, 3-5 dk yeter').
No pin board: every line is a full-screen archival photograph (Library of Congress), moved with depth parallax
(Depth Anything V2) or shown as a framed print over its own blurred enlargement; slow dissolves; film grain,
flicker, gate weave, vignette; serif lower-thirds. Same voice and timing as v1 (film/audio/timing.json).

  python3 build.py probe 3.0,40,120          # stills to /dev/shm/x2/probe
  python3 build.py part <i> <n>               # render part i of n to /dev/shm/x2/part_i.mp4 (silent)
"""
import json, math, os, re, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FILM = '/home/user/Filmler/kanal3/xmas1926/film'
HERE = os.path.dirname(os.path.abspath(__file__))
PH = f'{FILM}/assets/prep/photos'
OUT = '/dev/shm/x2'; os.makedirs(OUT, exist_ok=True)
W, H, FPS = 2560, 1440, 24
DIS = 0.6                                       # dissolve length

tim = json.load(open(f'{FILM}/audio/timing.json'))
SEG = {s['id']: s for s in tim['segments']}
DUR = tim['total_duration']
L = lambda i: SEG[i]['start']
E = lambda i: SEG[i]['end']


def Wd(i, word, nth=0):
    vo = SEG[i]['vo']; letters = re.sub(r'[^a-z]', '', vo.lower()); idx, st = -1, 0
    for _ in range(nth + 1):
        idx = vo.lower().find(word.lower(), st); st = idx + 1
    assert idx >= 0, (i, word)
    before = len(re.sub(r'[^a-z]', '', vo[:idx].lower()))
    return L(i) + (E(i) - L(i)) * before / max(1, len(letters))


def cut(i):                                     # boundary before line i
    if i <= 1: return 0.0
    if i > max(SEG): return DUR
    return (E(i - 1) + L(i)) / 2


# ------------------------------------------------------------------ shot list
# (t0, t1, photo, mode, params, move, texts)
# cover params: (fx, fy, zw) crop centre + crop width as fraction of image width; frame params: (zoom_from, zoom_to)
# texts: list of (kind, a, b, t_in, t_out)  kind: lower | title | card | chapter | stat
def S(a, b, photo, mode, params, move='dolly', amt=1.0, texts=(), t0=None, t1=None):
    return dict(t0=cut(a) if t0 is None else t0, t1=cut(b + 1) if t1 is None else t1, photo=photo, mode=mode,
                params=params, move=move, amt=amt, texts=list(texts))


def shots():
    sh = []
    sh.append(S(1, 1, 'P01', 'cover', (0.5, 0.32, 0.98), 'dolly', 1.2,
                [('lower', 'CHRISTMAS EVE', '1926', L(1) + 0.8, E(1) - 0.1)]))
    sh.append(S(2, 2, 'P02', 'cover', (0.5, 0.33, 0.9), 'truck', 1.0))
    sh.append(S(3, 3, 'P26', 'cover', (0.5, 0.38, 0.95), 'dolly', 0.8,
                [('title', 'Christmas, 1926', 'FOUR GENERATIONS AGO', Wd(3, 'four') - 0.2, cut(4) + 0.2)]))
    sh.append(S(4, 4, 'P04', 'cover', (0.42, 0.5, 0.52), 'truck', 1.4,
                [('lower', 'CHRISTMAS MORNING', '"\u2019Twas the Night Before Christmas," 1925', L(4) + 0.5, E(4))]))
    sh.append(S(5, 5, 'P05', 'frame', (1.0, 1.07), 'dolly'))
    sh.append(S(6, 6, 'P27', 'frame', (1.02, 1.08), 'dolly',
                texts=[('lower', 'A SMALL LUXURY', 'The Orange Juice Palace, 1922', L(6) + 1.2, E(6))]))
    sh.append(S(7, 7, 'P06', 'frame', (1.06, 1.0), 'pull',
                texts=[('lower', 'SINCE 1908', 'Growers sold the orange as a Christmas gift', L(7) + 0.4, E(7))]))
    sh.append(S(8, 8, 'P07', 'frame', (1.0, 1.06), 'dolly',
                texts=[('lower', 'IN THE STOCKING', 'Nuts, candy, and maybe one small toy', L(8) + 0.6, E(8))]))
    sh.append(S(9, 9, 'P02', 'cover', (0.5, 0.42, 0.72), 'dolly', 1.3))
    sh.append(S(10, 10, 'P08', 'frame', (1.0, 1.06), 'dolly',
                texts=[('lower', '1919', 'General Electric\u2019s ready-made light strings', Wd(10, 'General') - 0.2, E(10))]))
    sh.append(S(11, 11, 'P09', 'cover', (0.5, 0.5, 0.92), 'orbit', 1.0,
                texts=[('lower', 'NO ELECTRICITY', 'A farmhouse kitchen, Massachusetts, c. 1925', Wd(11, 'farms') - 0.1, E(11))]))
    sh.append(S(12, 13, 'P02', 'cover', (0.56, 0.3, 0.62), 'dolly', 1.4,
                [('lower', 'TINSEL', 'Made of lead', Wd(12, 'lead') - 0.15, E(13) - 0.2)]))
    sh.append(S(14, 14, 'P10', 'cover', (0.53, 0.5, 0.92), 'truck', 1.0,
                [('lower', 'THE TOY DEPARTMENT', 'Washington, 1924', L(14) + 0.3, E(14))]))
    sh.append(S(15, 15, 'P11', 'cover', (0.45, 0.62, 0.8), 'dolly', 1.1,
                [('lower', 'TINKERTOY \u00b7 LINCOLN LOGS', 'The decade\u2019s favourite building sets', Wd(15, 'Tinkertoys') - 0.1, E(15))]))
    sh.append(S(16, 16, 'P26', 'cover', (0.5, 0.72, 0.72), 'truck', 1.0))
    sh.append(S(17, 19, 'P01', 'cover', (0.5, 0.78, 0.98), 'dolly', 1.0,
                [('lower', 'WINNIE-THE-POOH', 'A. A. Milne \u00b7 published October 14, 1926', Wd(18, 'called') - 0.2, E(18) + 0.2),
                 ('stat', '150,000', 'copies sold in America before the year was out', Wd(19, 'hundred') - 0.2, E(19) + 0.2)]))
    sh.append(S(20, 20, 'P12', 'frame', (1.0, 1.06), 'dolly'))
    sh.append(S(21, 21, 'P03', 'frame', (1.06, 1.0), 'pull',
                texts=[('lower', 'CHRISTMAS DINNER', 'A family table, Washington, 1921', L(21) + 0.6, E(21))]))
    sh.append(S(22, 22, 'P09', 'cover', (0.72, 0.55, 0.62), 'truck', 1.0))
    sh.append(S(23, 24, 'P03', 'card', None, 'dolly',
                texts=[('card', 'Plum pudding', 'with hard sauce: butter, sugar and a splash of brandy', Wd(23, 'plum') - 0.3, cut(25) + 0.2)]))
    sh.append(S(25, 25, 'P13', 'card', None, 'dolly',
                texts=[('chapter', 'PROHIBITION', '1920 \u2013 1933', Wd(25, 'strange') - 0.3, cut(26) + 0.3)]))
    sh.append(S(26, 26, 'P13', 'cover', (0.5, 0.5, 0.9), 'dolly', 1.0,
                [('lower', 'PROHIBITION', 'The law of the land since January 1920', L(26) + 1.2, E(26))]))
    sh.append(S(27, 27, 'P14', 'cover', (0.5, 0.52, 0.88), 'truck', 1.0,
                [('lower', 'NEW YORK, 1921', 'Agents pour seized liquor into a sewer', L(27) + 0.5, E(27))]))
    sh.append(S(28, 28, 'P15', 'cover', (0.55, 0.55, 0.85), 'dolly', 1.0))
    sh.append(S(29, 29, 'P18', 'frame', (1.0, 1.07), 'dolly',
                texts=[('lower', 'A MOONSHINE STILL', '1926', L(29) + 0.5, E(29))]))
    sh.append(S(30, 30, 'P16', 'frame', (1.0, 1.08), 'dolly',
                texts=[('lower', 'POISONED ALCOHOL', 'Seized bottles, Chicago Health Department, 1924', Wd(30, 'industrial') - 0.2, E(30))]))
    sh.append(S(31, 32, 'P17', 'cover', (0.5, 0.62, 0.86), 'dolly', 1.2,
                [('lower', 'BELLEVUE HOSPITAL', 'New York \u00b7 Christmas Eve, 1926', Wd(31, 'Bellevue') - 0.4, E(31) + 0.1),
                 ('stat', 'Dozens dead', 'within a week', Wd(32, 'death') - 0.2, E(32) + 0.4)]))
    sh.append(S(33, 33, 'P19', 'cover', (0.5, 0.55, 0.9), 'dolly', 1.0))
    sh.append(S(34, 34, 'P20', 'cover', (0.5, 0.55, 0.88), 'truck', 1.0,
                [('lower', 'THE RADIO', 'Listening in, c. 1925', Wd(34, 'radio') - 0.3, E(34))]))
    sh.append(S(35, 35, 'P21', 'cover', (0.55, 0.5, 0.9), 'orbit', 1.0))
    sh.append(S(36, 36, 'P22', 'frame', (1.0, 1.06), 'dolly',
                texts=[('lower', 'THE NATIONAL CHRISTMAS TREE', 'Washington, D.C.', L(36) + 0.6, E(36))]))
    sh.append(S(37, 37, 'P23', 'cover', (0.5, 0.66, 0.98), 'dolly', 1.0,
                [('lower', 'PRESIDENT CALVIN COOLIDGE', 'December 24, 1923', Wd(37, 'Coolidge') - 0.2, E(37))]))
    sh.append(S(38, 38, 'P24', 'frame', (1.0, 1.07), 'dolly',
                texts=[('lower', '2,500 ELECTRIC BULBS', 'A 48-foot fir from Vermont', Wd(38, 'twenty') - 0.2, E(38))]))
    # 39: the day in four quick images, cut on the words
    w = [cut(39), Wd(39, 'Candles') - 0.1, Wd(39, 'Lead') - 0.1, Wd(39, 'Poison') - 0.1, cut(40)]
    for k, (ph, mode, par) in enumerate((('P05', 'frame', (1.02, 1.08)), ('P01', 'cover', (0.45, 0.3, 0.7)),
                                         ('P02', 'cover', (0.56, 0.28, 0.6)), ('P16', 'frame', (1.02, 1.1)))):
        sh.append(S(39, 39, ph, mode, par, 'dolly', 1.4, t0=w[k], t1=w[k + 1]))
    sh.append(S(40, 40, 'P02', 'cover', (0.5, 0.55, 0.98), 'pull', 1.0))
    sh.append(S(41, 41, 'P01', 'frame', (1.0, 1.05), 'dolly',
                texts=[('title', 'Four Generations Ago', 'WHAT WOULD YOU MISS MOST?', L(41) + 0.2, DUR + 1)]))
    return sh


# ------------------------------------------------------------------ type
FD = f'{HERE}/fonts'
def font(name, size, weight=None):
    f = ImageFont.truetype(f'{FD}/{name}', size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f
CREAM, GOLD = (243, 233, 214), (214, 176, 104)


def glow_text(size, draw_fn, blur=14, alpha=170):
    """RGBA layer: text drawn by draw_fn(draw, colour) over a soft dark glow for legibility."""
    im = Image.new('RGBA', size, (0, 0, 0, 0)); sh = Image.new('L', size, 0)
    draw_fn(ImageDraw.Draw(sh), 255)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    shadow = Image.new('RGBA', size, (8, 5, 2, 0)); shadow.putalpha(sh.point(lambda v: int(v * alpha / 255)))
    im = Image.alpha_composite(im, shadow)
    d = ImageDraw.Draw(im); draw_fn(d, None)
    return im


def spaced(d, xy, txt, f, fill, track, anchor_left=True):
    x, y = xy
    for ch in txt:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + track
    return x


def spaced_w(txt, f, track):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    return sum(d.textlength(c, font=f) + track for c in txt) - track


def text_layer(kind, a, b):
    if kind == 'lower':
        fa, fb = font('Cinzel[wght].ttf', 66, 600), font('CormorantGaramond-Italic[wght].ttf', 58, 500)
        x0, y0 = 170, 1150
        def fn(d, c):
            d.line([(x0, y0 - 26), (x0 + 150, y0 - 26)], fill=c if c is not None else GOLD + (255,), width=4)
            spaced(d, (x0, y0), a, fa, c if c is not None else CREAM + (255,), 7)
            d.text((x0, y0 + 92), b, font=fb, fill=c if c is not None else (226, 214, 190, 255))
        return glow_text((W, H), fn)
    if kind in ('title', 'card'):
        fa = font('CormorantGaramond-Italic[wght].ttf', 230 if kind == 'title' else 200, 500)
        fb = font('Cinzel[wght].ttf', 56, 600) if kind == 'title' else font('CormorantGaramond-Italic[wght].ttf', 72, 500)
        def fn(d, c):
            d.text((W // 2, H // 2 - 40), a, font=fa, fill=c if c is not None else CREAM + (255,), anchor='mm')
            if kind == 'title':
                tw = spaced_w(b, fb, 14)
                spaced(d, (W // 2 - tw / 2, H // 2 + 120), b, fb, c if c is not None else GOLD + (255,), 14)
                d.line([(W // 2 - 520, H // 2 + 100), (W // 2 - tw / 2 - 40, H // 2 + 100)], fill=c if c is not None else GOLD + (200,), width=3)
            else:
                d.text((W // 2, H // 2 + 130), b, font=fb, fill=c if c is not None else (226, 214, 190, 255), anchor='mm')
        return glow_text((W, H), fn, blur=22, alpha=200)
    if kind == 'chapter':
        fa, fb = font('Cinzel[wght].ttf', 170, 600), font('CormorantGaramond-Italic[wght].ttf', 80, 500)
        def fn(d, c):
            tw = spaced_w(a, fa, 30)
            spaced(d, (W // 2 - tw / 2, H // 2 - 130), a, fa, c if c is not None else CREAM + (255,), 30)
            d.text((W // 2, H // 2 + 120), b, font=fb, fill=c if c is not None else GOLD + (255,), anchor='mm')
        return glow_text((W, H), fn, blur=22, alpha=200)
    if kind == 'stat':
        fa, fb = font('CormorantGaramond[wght].ttf', 200, 600), font('CormorantGaramond-Italic[wght].ttf', 66, 500)
        x0, y0 = W - 170, 980
        def fn(d, c):
            d.text((x0, y0), a, font=fa, fill=c if c is not None else CREAM + (255,), anchor='rs')
            d.text((x0, y0 + 90), b, font=fb, fill=c if c is not None else (226, 214, 190, 255), anchor='rs')
        return glow_text((W, H), fn, blur=20, alpha=190)
    raise ValueError(kind)


# ------------------------------------------------------------------ images
_depth = None
def depth_of(img):
    global _depth
    import onnxruntime as ort
    if _depth is None:
        _depth = ort.InferenceSession('/dev/shm/dav2/model.onnx', providers=['CPUExecutionProvider'])
    h0, w0 = img.shape[:2]; ta = w0 / h0
    ih, iw = (518, int(round(518 * ta / 14)) * 14) if ta >= 1 else (int(round(518 / ta / 14)) * 14, 518)
    x = cv2.resize(img, (iw, ih))[:, :, ::-1].astype(np.float32) / 255
    x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
    d = _depth.run(None, {_depth.get_inputs()[0].name: x})[0].squeeze()
    d = cv2.resize(d, (w0, h0), interpolation=cv2.INTER_CUBIC)
    d = (d - np.percentile(d, 2)) / (np.percentile(d, 98) - np.percentile(d, 2) + 1e-6)
    return cv2.GaussianBlur(np.clip(d, 0, 1).astype(np.float32), (0, 0), w0 / 200)


def load(photo):
    return cv2.imread(f'{PH}/{photo}.jpg', cv2.IMREAD_COLOR)


def soften_upscale(img, w, h):
    """Upscale old photos gently: Lanczos, then a light unsharp so they don't look plastic."""
    up = cv2.resize(img, (w, h), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(up, (0, 0), 2.0)
    return cv2.addWeighted(up, 1.25, bl, -0.25, 0)


def prep_shot(s):
    img = load(s['photo']); h0, w0 = img.shape[:2]
    if s['mode'] == 'cover':
        fx, fy, zw = s['params']
        cw = w0 * zw; ch = cw * H / W
        if ch > h0: ch = h0; cw = ch * W / H
        x0 = min(max(fx * w0 - cw / 2, 0), w0 - cw); y0 = min(max(fy * h0 - ch / 2, 0), h0 - ch)
        crop = img[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]
        base = soften_upscale(crop, W, H)
        s['base'] = base; s['depth'] = cv2.resize(depth_of(crop), (W, H))
    else:
        # framed print over its own blurred, darkened enlargement
        bg = cv2.resize(img, (W, int(W * h0 / w0))) if w0 / h0 < W / H else cv2.resize(img, (int(H * w0 / h0), H))
        bh, bw = bg.shape[:2]; bg = bg[(bh - H) // 2:(bh - H) // 2 + H, (bw - W) // 2:(bw - W) // 2 + W]
        bg = cv2.GaussianBlur(bg, (0, 0), 38); bg = (bg.astype(np.float32) * 0.34).astype(np.uint8)
        if s['mode'] == 'card':
            s['base'] = (bg.astype(np.float32) * 0.8).astype(np.uint8); return s
        ph_h = 1120; sc = ph_h / h0
        if w0 * sc > 2050: sc = 2050 / w0
        pw, phh = int(w0 * sc), int(h0 * sc)
        pr = soften_upscale(img, pw, phh)
        brd = max(10, int(min(pw, phh) * 0.018))
        framed = cv2.copyMakeBorder(pr, brd, brd, brd, brd, cv2.BORDER_CONSTANT, value=(214, 226, 236))
        fh, fw = framed.shape[:2]; X, Y = (W - fw) // 2, (H - fh) // 2 - 20
        # soft shadow
        m = np.zeros((H, W), np.float32); m[Y + 22:Y + fh + 22, X + 14:X + fw + 14] = 1
        m = cv2.GaussianBlur(m, (0, 0), 28)
        bgf = bg.astype(np.float32) * (1 - 0.7 * m[..., None])
        bgf[Y:Y + fh, X:X + fw] = framed
        s['base'] = bgf.clip(0, 255).astype(np.uint8)
    return s


YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
CX, CY = W / 2, H / 2


def shot_frame(s, t, weave):
    u = (t - s['t0']) / max(1e-3, s['t1'] - s['t0']); u = min(max(u, 0), 1)
    e = u * u * (3 - 2 * u) * 0.75 + u * 0.25            # mostly eased, never fully still
    dx, dy = weave
    if s['mode'] == 'cover':
        d, a = s['depth'], s['amt']
        if s['move'] in ('dolly', 'pull'):
            ee = e if s['move'] == 'dolly' else 1 - e
            z = 1.045 + a * ee * (0.03 + 0.07 * d)
            mx = CX + (XX - CX) / z + dx; my = CY + (YY - CY) / z + dy
        elif s['move'] == 'truck':
            z = 1.07; shx = a * (e - 0.5) * W * 0.03 * (0.35 + d)
            mx = CX + (XX - CX) / z - shx + dx; my = CY + (YY - CY) / z + dy
        else:
            z = 1.06 + 0.035 * a * e * d; shx = a * math.sin((e - 0.5) * math.pi) * W * 0.025 * (d - 0.5)
            mx = CX + (XX - CX) / z - shx + dx; my = CY + (YY - CY) / z + dy
        return cv2.remap(s['base'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    z0, z1 = s['params'] if s['params'] else (1.0, 1.05)
    z = z0 + (z1 - z0) * e
    M = np.float32([[z, 0, CX - z * CX - dx], [0, z, CY - z * CY - dy]])
    return cv2.warpAffine(s['base'], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ------------------------------------------------------------------ finish
rng = np.random.default_rng(7)
GRAIN = [cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 0.6) for _ in range(6)]
VIG = (1 - 0.42 * np.clip(((XX - CX) / (W * 0.62)) ** 2 + ((YY - CY) / (H * 0.70)) ** 2, 0, 1.4) ** 1.6).astype(np.float32)[..., None]


def finish(fr, t, k):
    f = fr.astype(np.float32)
    flick = 1 + 0.012 * math.sin(t * 13.1) + 0.008 * math.sin(t * 31.7 + 1.3) + 0.006 * math.sin(t * 7.3)
    f *= VIG * flick
    g = cv2.resize(GRAIN[k % len(GRAIN)], (W, H), interpolation=cv2.INTER_LINEAR)
    lum = f.mean(axis=2, keepdims=True) / 255
    f += (g * (7.5 + 6 * (1 - np.abs(lum - 0.45) * 2).clip(0, 1)[..., 0]))[..., None]
    # faint warm lift in the blacks (print, not digital black)
    f = f * 0.965 + np.array([10, 13, 16], np.float32)
    return f.clip(0, 255).astype(np.uint8)


def alpha_of(t, t_in, t_out, fade=0.45):
    return min(max((t - t_in) / fade, 0), 1) * min(max((t_out - t) / fade, 0), 1)


class Film:
    def __init__(self):
        self.sh = shots(); self.cache = {}

    def get(self, k):
        if k not in self.cache:
            s = prep_shot(dict(self.sh[k]))
            s['layers'] = [(text_layer(kind, a, b), ti, to) for kind, a, b, ti, to in s['texts']]
            s['layers'] = [(np.asarray(im).astype(np.float32), ti, to) for im, ti, to in s['layers']]
            self.cache[k] = s
            for old in [j for j in self.cache if j < k - 1]: del self.cache[old]
        return self.cache[k]

    def frame(self, t, n):
        weave = (0.9 * math.sin(t * 2.7) + 0.5 * math.sin(t * 7.9), 0.7 * math.sin(t * 3.3 + 1) + 0.4 * math.sin(t * 9.1))
        act = [k for k, s in enumerate(self.sh) if s['t0'] - DIS / 2 <= t < s['t1'] + DIS / 2]
        out = None; tot = 0
        for k in act:
            s = self.get(k)
            wgt = min(1.0, (t - (s['t0'] - DIS / 2)) / DIS) if k > 0 else 1.0
            wgt = min(wgt, 1.0 if k == len(self.sh) - 1 else min(1.0, (s['t1'] + DIS / 2 - t) / DIS))
            # short dissolves inside the 39 montage
            fr = shot_frame(s, t, weave).astype(np.float32)
            for im, ti, to in s['layers']:
                al = alpha_of(t, ti, to)
                if al > 0:
                    a = im[..., 3:4] / 255 * al
                    fr = fr * (1 - a) + im[..., :3][..., ::-1] * a
            out = fr * wgt if out is None else out + fr * wgt; tot += wgt
        fr = (out / max(tot, 1e-6)).clip(0, 255).astype(np.uint8)
        fr = finish(fr, t, n)
        # fade from / to black
        k = min(1.0, t / 0.8) * min(1.0, max(0.0, (DUR - t) / 2.2))
        return (fr.astype(np.float32) * k).astype(np.uint8) if k < 1 else fr


def main():
    film = Film()
    if sys.argv[1] == 'probe':
        os.makedirs(f'{OUT}/probe', exist_ok=True)
        for x in sys.argv[2].split(','):
            t = float(x); fr = film.frame(t, int(t * FPS))
            cv2.imwrite(f'{OUT}/probe/p{t:07.2f}.jpg', cv2.resize(fr, (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])
            print('probe', t, flush=True)
        return
    i, n = int(sys.argv[2]), int(sys.argv[3])
    N = int(DUR * FPS); a, b = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-tune', 'grain', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'{OUT}/part_{i}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b):
        p.stdin.write(film.frame(f / FPS, f).tobytes())
        if f % 240 == 0: print(i, f, b, flush=True)
    p.stdin.close(); p.wait(); print('done', i)


if __name__ == '__main__':
    main()
