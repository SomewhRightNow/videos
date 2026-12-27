# covers: own 3D drained Atlantic (real depth data) + the crack opened wide for the picture + big type.   python3 thumb.py bg -> renders background + projection; python3 thumb.py -> cover A and cover B
import sys, os, numpy as np, cv2; P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, P); from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
O = '/dev/shm/rift/out'; os.makedirs(O, exist_ok=True); F = '/home/user/Filmler/fonts/'; f = lambda n, z: ImageFont.truetype(F + n, int(z)); TW, TH = 2560, 1440
def trace():                                                  # active crack (measured) + its old scar towards both coasts
    from scenes import crackline, ax, ay
    C = np.array([(p[0], p[1]) for p in crackline()]); w = np.array([(ax(-30.5), ay(-2.6)), (ax(-27), ay(-1.5))]); e = np.array([(ax(-12), ay(1.0)), (ax(-9), ay(1.9))]); return np.concatenate([w, C, e])
def bg(W, H):
    from scenes import L, ax, ay, pack, frame, tone, project
    d = L('atl'); lon, lat, z, tlon, tlat, foc = (float(q) for q in os.environ.get('CAM', '-20.5,-12.5,960,-20,.2,.64').split(','))
    im, dep, c = frame(d, [ax(lon), ay(lat), z], [ax(tlon), ay(tlat), -60], foc, W, H, pack(tm=2, wl=-88., R2=2758., zmax=45., tmax=3600., dens=.00008, amb=.62, key=2.7, lcol=(1.05, 1., .92), sunny=1., sea=.35, wclear=.16, clo=.0, kstep=.30, lt=(-.6, -.55, .58)))
    cv2.imwrite(f'{O}/thumb_bg.png', tone(im, 1.18, seed=1, grain=.002)[..., ::-1]); C = trace(); H0 = d['HM'][0]; o = []; cam = c[0]
    for x, y in C: g = np.hypot(x - cam[0], y - cam[1]); X, Y, Z = project([x, y, float(np.median(H0[int(y) - 40:int(y) + 40, int(x) - 6:int(x) + 6])) - g * g / (2 * 2758.)], *c, W, H); o.append((X / W, Y / H))
    np.save(f'{O}/thumb_trace.npy', np.array(o)); print('bg ok')
def gash(im, wide=165):
    T = np.load(f'{O}/thumb_trace.npy') * [TW, TH]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; n = 900; q = np.linspace(0, s[-1], n); x, y = np.interp(q, s, T[:, 0]), np.interp(q, s, T[:, 1]); k = q / s[-1]; r = np.random.default_rng(12)
    def jag(a, sc): o = np.zeros(n); [o.__iadd__(np.interp(k, np.linspace(0, 1, m), r.normal(0, 1, m)) * g) for m, g in ((9, .55), (26, .42), (70, .24), (190, .10))]; return o * a * sc
    y = cv2.GaussianBlur(y[:, None], (0, 0), 25)[:, 0] + jag(26, np.sin(np.pi * k) ** .4); pf = np.sin(np.pi * np.clip(k, .004, .996)) ** .85; up = y - wide * .52 * pf * (1 + jag(.36, 1)) - 2; dn = y + wide * .62 * pf * (1 + jag(.36, 1)) + 2
    poly = np.concatenate([np.stack([x, up], 1), np.stack([x, dn], 1)[::-1]]); m = Image.new('L', (TW, TH), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in poly], fill=255); M = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255; yy = np.arange(TH)[:, None]; U = np.interp(np.arange(TW), x, up); D_ = np.interp(np.arange(TW), x, dn); dep = np.clip((yy - U) / np.maximum(20, (D_ - U)), 0, 1)
    tx = cv2.resize(r.normal(0, 1, (12, 420)).astype(np.float32), (TW, TH), interpolation=cv2.INTER_CUBIC); wall = np.clip(1 - dep * 1.9, 0, 1) ** 1.6 * (1 + .45 * tx); A = np.asarray(im.convert('RGB'), np.float32); IN = np.stack([wall * 235, wall * 96, wall * 26], -1) + np.stack([dep * 0 + 4, dep * 0 + 3, dep * 0 + 6], -1); A = A * (1 - M[..., None]) + np.clip(IN, 0, 255) * M[..., None]
    e = Image.new('L', (TW, TH), 0); dr = ImageDraw.Draw(e); dr.line([tuple(p) for p in np.stack([x, up], 1)], fill=255, width=7, joint='curve'); dr.line([tuple(p) for p in np.stack([x, dn], 1)], fill=255, width=9, joint='curve'); e = np.asarray(e, np.float32) / 255; g = e * 1.0 + cv2.GaussianBlur(e, (0, 0), 12) * 1.6 + cv2.GaussianBlur(M * 1., (0, 0), 60) * .55 * (1 - M); A += g[..., None] * np.array([255, 130, 34], np.float32); return Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert('RGBA'), (x, up, dn)
def txt(d, xy, s, z, col, anchor='mm', font='BigShoulders-Bold.ttf', sw=16): d.text(xy, s, font=f(font, z), fill=col + (255,), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 255))
def shadowed(im, t): sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .85))); im.alpha_composite(sh, (0, 12)); im.alpha_composite(t)
def A():
    im = Image.open(f'{O}/thumb_bg.png').convert('RGB').resize((TW, TH), Image.LANCZOS); im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.10); im, (x, up, dn) = gash(im); t = Image.new('RGBA', (TW, TH), (0, 0, 0, 0)); d = ImageDraw.Draw(t); z = 330
    while d.textlength("IT SHOULDN'T BE HERE", font=f('BigShoulders-Bold.ttf', z)) > 2360: z -= 4
    txt(d, (TW / 2, 190), "IT SHOULDN'T BE HERE", z, (255, 255, 255)); i = int(len(x) * .47); cx, cy = x[i], (up[i] + dn[i]) / 2
    bx, by = cx + 40, cy + 424; d.rounded_rectangle([bx - 320, by - 128, bx + 320, by + 128], 46, fill=(0, 0, 0, 236), outline=(255, 130, 30, 255), width=16); txt(d, (bx, by - 10), '???', 250, (255, 196, 40), font='Outfit-Bold.ttf', sw=0)
    p = [(cx - 34, by - 134), (cx - 34, cy + 130), (cx - 92, cy + 130), (cx, cy + 12), (cx + 92, cy + 130), (cx + 34, cy + 130), (cx + 34, by - 134)]; d.polygon(p, fill=(255, 196, 40, 255)); d.line(p + [p[0]], fill=(0, 0, 0, 255), width=12, joint='curve')
    txt(d, (30, 1010), 'BRAZIL', 104, (255, 255, 255), anchor='lm', font='Outfit-Bold.ttf', sw=11); txt(d, (1990, 470), 'AFRICA', 118, (255, 255, 255), font='Outfit-Bold.ttf', sw=11); shadowed(im, t); im.convert('RGB').resize((1280, 720), Image.LANCZOS).save(f'{O}/thumb_rift1_A.jpg', quality=94); print('A ok')
def grab(src, t, box):                                       # one frame of our own footage, cropped
    import subprocess; r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', src, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout; import io; im = Image.open(io.BytesIO(r)).convert('RGB'); w, h = im.size; x, y, k = box; ch = int(h * k); cw = int(ch * 640 / 1440); x = int(x * w - cw / 2); y = int(y * h - ch / 2); return im.crop((x, y, x + cw, y + ch)).resize((640, 1440), Image.LANCZOS)
def B():
    N_ = '/dev/shm/rift/noaa/'; im = Image.new('RGBA', (TW, TH), (0, 0, 0, 255)); cells = [(N_ + 'redj.mp4', 11.2, (.44, .50, .98)), (N_ + 'csq.mp4', 3.2, (.47, .44, .80)), (N_ + 'weird.mp4', 30, (.72, .55, .80))]
    for k, (s_, t, b) in enumerate(cells): im.paste(ImageEnhance.Contrast(ImageEnhance.Color(grab(s_, t, b)).enhance(1.25)).enhance(1.12), (k * 640, 0))
    y, x = np.mgrid[-1:1:TH * 1j, -1:1:640j]; g = np.exp(-((x * 1.2) ** 2 + ((y - .35) * 1.6) ** 2) * 2.2); im.paste(Image.fromarray(np.clip(np.stack([g * 10, g * 22, g * 42], -1), 0, 255).astype(np.uint8)), (1920, 0)); sh = np.zeros((TH, TW, 4), np.uint8); v = np.linspace(0, 1, TH); sh[..., 3] = (np.clip(1 - v / .36, 0, 1) ** .7 * 215)[:, None]; im.alpha_composite(Image.fromarray(sh)); t = Image.new('RGBA', (TW, TH), (0, 0, 0, 0)); d = ImageDraw.Draw(t); z = 330
    while d.textlength('THEN THE ROBOT STOPPED', font=f('BigShoulders-Bold.ttf', z)) > 2380: z -= 4
    txt(d, (TW / 2, 180), 'THEN THE ROBOT STOPPED', z, (255, 255, 255))
    for k, (a, col) in enumerate((('200 M', (150, 225, 255)), ('1,000 M', (255, 255, 255)), ('4,500 M', (255, 170, 60)), ('???', (255, 196, 40)))): txt(d, (k * 640 + 320, 1290 if k < 3 else 800), a, 138 if k < 3 else 330, col, font='Outfit-Bold.ttf', sw=13)
    for k in (1, 2): d.line([(k * 640, 0), (k * 640, TH)], fill=(0, 0, 0, 255), width=10)
    d.rounded_rectangle([1922, 340, 2550, 1428], 40, outline=(255, 130, 30, 255), width=18)
    for k in (0, 1, 2): X, Y = k * 640 + 640, 1080; d.polygon([(X - 70, Y - 24), (X + 10, Y - 24), (X + 10, Y - 72), (X + 92, Y), (X + 10, Y + 72), (X + 10, Y + 24), (X - 70, Y + 24)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=8)
    shadowed(im, t); im.convert('RGB').resize((1280, 720), Image.LANCZOS).save(f'{O}/thumb_rift1_B.jpg', quality=94); print('B ok')
if __name__ == '__main__': bg(*map(int, os.environ.get('SIZE', '960,540').split(','))) if 'bg' in sys.argv else (A(), B())
