# Finance Riddle Shorts v2 (user 10.12: 'shorts ekrana sığmamış' -> 'shorts boyutuna uygun olsun ama ekrana sığsın'):
# 1440x2560, the FULL 16:9 picture (no side crop) in the middle, blurred dark fill of the same frame behind it,
# title plate on top (hook text first 2.4 s), number cards above the picture, big captions below, end card.
# usage: python3 shorts2.py audio | <clip_id> [<clip_id> ...]
import os, sys, subprocess, json
os.environ['CLEAN'] = '1'
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__))
g = {'__file__': f'{here}/film.py'}
exec(open(f'{here}/film.py').read().split('if __name__')[0], g)
L, SC, CAP, CARD, card_img, frame = g['L'], g['SC'], g['CAP'], g['CARD'], g['card_img'], g['frame']


def blend(base, ov, x, y):
    Hb, Wb = base.shape[:2]; h, w = ov.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, Wb), min(y + h, Hb)
    if x1 <= x0 or y1 <= y0:
        return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]
    a = o[:, :, 3:4].astype(np.float32) / 255
    base[y0:y1, x0:x1] = (base[y0:y1, x0:x1].astype(np.float32) * (1 - a) + o[:, :, 2::-1].astype(np.float32) * a).astype(np.uint8)
OUT = g['OUT']
W, H, FPS = 1440, 2560, 30
VW, VH, VY = 1440, 810, 900
F = '/home/user/Filmler/fonts/'
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
YEL = (255, 214, 0)
CLIPS = {
    'money_from_nothing': ([(0.4, 11.2), (101.6, 141.4)], ('YOUR BANK JUST', 'CREATED MONEY?'), 'MONEY FROM NOTHING?'),
    'goldsmith_trick': ([(39.5, 86.0)], ('THE TRICK BEHIND', 'EVERY BANK'), "THE GOLDSMITH'S TRICK"),
    'germany_1923': ([(198.0, 237.9)], ('$1 = 4.2 TRILLION', 'MARKS. HOW?'), 'GERMANY, 1923'),
    'who_owns_us_debt': ([(155.4, 185.1)], ('$40 TRILLION DEBT.', 'OWED TO WHO?'), 'WHO DOES AMERICA OWE?'),
}


def font(p, s, _c={}):
    if (p, s) not in _c:
        _c[(p, s)] = ImageFont.truetype(p, s)
    return _c[(p, s)]


def rgba(draw_fn, size=(W, H)):
    im = Image.new('RGBA', size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(im)); return np.array(im)


def plate(lines, big):
    def f(d):
        d.rectangle([0, 230, W, 820], fill=(6, 8, 12, 0))
        y = 300 if len(lines) == 2 else 330
        for i, s in enumerate(lines):
            col = YEL + (255,) if i == len(lines) - 1 else (255, 255, 255, 255)
            d.text((W // 2, y + i * (big + 40)), s, font=font(F + 'Anton-Regular.ttf', big), fill=col, anchor='ma', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    return rgba(f)


def logo():
    lg = Image.open('/home/user/Filmler/kanal2/brand/logo_800x800.png').convert('RGBA').resize((120, 120))
    m = Image.new('L', (120, 120), 0); ImageDraw.Draw(m).ellipse([0, 0, 119, 119], fill=255); lg.putalpha(m)
    im = Image.new('RGBA', (W, 200), (0, 0, 0, 0)); im.paste(lg, (60, 70), lg)
    ImageDraw.Draw(im).text((200, 130), 'FINANCE RIDDLE', font=font(FB, 44), fill=(255, 255, 255, 230), anchor='lm')
    return np.array(im)


def caption(txt, _c={}):
    if txt in _c:
        return _c[txt]
    f = font(FB, 74); d0 = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    words, lines, cur = txt.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d0.textlength(t, font=f) > 1260 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    def fn(d):
        for i, s in enumerate(lines):
            d.text((W // 2, 40 + i * 100), s, font=f, fill=(255, 255, 255, 255), anchor='ma', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    _c.clear() if len(_c) > 30 else None
    _c[txt] = rgba(fn, (W, 60 + len(lines) * 100)); return _c[txt]


END = None


def endcard():
    def f(d):
        d.rounded_rectangle([110, VY + 200, W - 110, VY + 610], 40, fill=(6, 8, 12, 225))
        d.text((W // 2, VY + 260), 'FULL STORY', font=font(F + 'Anton-Regular.ttf', 140), fill=(255, 255, 255, 255), anchor='ma')
        d.text((W // 2, VY + 430), 'ON OUR CHANNEL', font=font(F + 'Anton-Regular.ttf', 120), fill=YEL + (255,), anchor='ma')
    return rgba(f)


def card_at(t):
    for l in L:
        c = CARD.get(l['id'])
        if not c:
            continue
        a0, a1 = l['start'] + .15, l['start'] + l['dur'] + .5
        if not a0 <= t < a1:
            continue
        big, label, col, cu = c
        if cu:
            q = min(1, (t - a0) / min(1.6, l['dur'] * .7)); q = 1 - (1 - q) ** 3
            big = cu[1].format(cu[0] * q)
        im = card_img(big, label, col)
        a = min(1, (t - a0) / .3, (a1 - t) / .3)
        im = im.copy(); im[:, :, 3] = (im[:, :, 3] * a).astype(np.uint8)
        return im
    return None


def compose(src, ct, dur, hook, title_pl, lg):
    small = cv2.resize(src, (256, 144), interpolation=cv2.INTER_AREA)
    cw = int(144 * W / H)
    bg = small[:, (256 - cw) // 2:(256 - cw) // 2 + cw]
    bg = cv2.GaussianBlur(bg, (0, 0), 6)
    bg = cv2.resize(bg, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) * 0.32
    bg += np.random.default_rng(int(ct * 30)).normal(0, 2.2, bg.shape).astype(np.float32)  # dither: no banding after YouTube compression
    out = np.clip(bg, 0, 255).astype(np.uint8)
    out[VY:VY + VH] = cv2.resize(src, (VW, VH), interpolation=cv2.INTER_AREA)
    blend(out, lg, 0, 0)
    blend(out, hook if ct < 2.4 else title_pl, 0, 0)
    return out


def render(cid):
    segs, hook_lines, title = CLIPS[cid]
    hook, title_pl, lg = plate(hook_lines, 170), plate([title], 130), logo()
    end = endcard()
    dur = sum(b - a for a, b in segs)
    path = f'{OUT}/s2_{cid}.mp4'
    # audio: cut the same ranges from the full mix
    flt = ''.join(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b - a - 0.08:.3f}:d=0.08[a{i}];' for i, (a, b) in enumerate(segs))
    flt += ''.join(f'[a{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/mix.m4a', '-filter_complex', flt, '-map', '[a]', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', f'{OUT}/s2_{cid}.m4a'], check=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{OUT}/s2_{cid}.m4a',
                          '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    ct = 0.0
    for a, b in segs:
        for fi in range(int((b - a) * FPS)):
            t = a + fi / FPS
            n = max(j for j in range(len(SC)) if SC[j]['start'] <= t)
            fr = compose(frame(t, n), ct, dur, hook, title_pl, lg)
            c = card_at(t)
            if c is not None and ct >= 2.4:
                blend(fr, c, (W - c.shape[1]) // 2, VY - c.shape[0] - 40)
            for x0, x1, txt in CAP:
                if x0 <= t < x1:
                    ci = caption(txt); blend(fr, ci, 0, VY + VH + 50); break
            if ct > dur - 2.6:
                blend(fr, end, 0, 0)
            if ct < 0.25 and a != segs[0][0]:
                pass
            p.stdin.write(fr.tobytes()); ct += 1 / FPS
    p.stdin.close(); p.wait(); print(path, round(dur, 1), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        cid = sys.argv[2]; segs, hl, title = CLIPS[cid]
        hook, tp, lg = plate(hl, 170), plate([title], 130), logo()
        for t, ct in ((segs[0][0] + .6, .6), (float(sys.argv[3]), 30)):
            n = max(j for j in range(len(SC)) if SC[j]['start'] <= t)
            fr = compose(frame(t, n), ct, 50, hook, tp, lg)
            c = card_at(t)
            if c is not None and ct >= 2.4:
                blend(fr, c, (W - c.shape[1]) // 2, VY - c.shape[0] - 40)
            for x0, x1, txt in CAP:
                if x0 <= t < x1:
                    blend(fr, caption(txt), 0, VY + VH + 50); break
            cv2.imwrite(f'{OUT}/pv_{ct}.jpg', cv2.resize(fr, (540, 960)))
    elif sys.argv[1] == 'audio':
        sys.argv = ['film.py', 'audio']; g['audio']()
    else:
        for cid in sys.argv[1:]:
            render(cid)
