# Finance Riddle #1 ANIMATED cut (10.12): same VO, ~4:15, one 3D scene / motion clip per VO line, own number cards + captions.
# usage: python3 film.py plan | audio | part <i> <n> | mux <n>
import json, os, sys, glob, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ASSET = os.environ.get('ASSET', '/dev/shm/gma/out')
VO = os.environ.get('VO', '/dev/shm/m2/audio')
OUT = os.environ.get('OUT', '/dev/shm/ma')
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import S

W, H, FPS = 2560, 1440, 30
GAP, LEAD, TAIL = 0.30, 0.6, 2.2
DROP = {4, 6, 9, 10, 15, 20, 27, 31, 38, 39, 41, 44, 45, 50, 52, 55, 59, 60, 61, 62, 69, 74, 75}
PAUSE = {8: .5, 14: .6, 28: .7, 46: .6, 56: .6, 63: .4, 71: .5, 73: .4}
MOVE = {'s06': 11, 's27': 40, 's29': 40, 's31': 43, 's32': 46, 's37': 54, 's39': 56, 's43': 58, 's44': 63, 's52': 76, 's51': 72, 's47': 67, 's48': 68}
FLASH = {'s41'}  # chain snap: white flash at clip end

SEG = {s['id']: s for s in json.load(open(f'{VO}/timing.json'))['segments']}
LINES = [i for i in sorted(SEG) if i not in DROP]

# number cards: line -> (big, label, colour, countup(target, fmt) or None)
YEL, RED, GRN, WHT = (255, 205, 40), (235, 60, 50), (70, 210, 120), (255, 255, 255)
CARD = {
    1: ('$365 TRILLION', 'WORLD DEBT', YEL, (365, '${:,.0f} TRILLION')),
    12: ('97%', 'BANK DEPOSITS: NUMBERS IN ACCOUNTS', YEL, (97, '{:.0f}%')),
    13: ('3%', 'NOTES & COINS', WHT, None),
    24: ('1694', 'WILLIAM III NEEDS MONEY FOR A WAR', YEL, None),
    25: ('£1.2 MILLION', 'LENT TO THE GOVERNMENT', YEL, None),
    29: ('$300,000', "ANNA'S MORTGAGE", YEL, None),
    33: ('−$300,000', 'ANNA OWES THE BANK', RED, None),
    34: ('+$300,000', "ANNA'S ACCOUNT", GRN, None),
    37: ('“LENDING CREATES DEPOSITS”', 'BANK OF ENGLAND, 2014', YEL, None),
    47: ('$40 TRILLION', 'U.S. NATIONAL DEBT · AUGUST 2026', YEL, (40, '${:,.0f} TRILLION')),
    49: ('CHINA ≈ $0.6T', 'JAPAN AND THE UK EACH HOLD MORE', YEL, None),
    57: ('AUG 15, 1971', 'THE DOLLAR–GOLD LINK IS CUT', YEL, None),
    66: ('160,000 MARKS', '= $1 · JULY 1923', YEL, (160000, '{:,.0f} MARKS')),
    67: ('242,000,000 MARKS', '= $1 · OCTOBER 1923', RED, (242000000, '{:,.0f} MARKS')),
    68: ('4,200,000,000,000', 'MARKS = $1 · NOVEMBER 1923', RED, (4.2e12, '{:,.0f}')),
}
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FM = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'


def timeline():
    t, L = LEAD, []
    for i in LINES:
        d = SEG[i]['duration']
        L.append(dict(id=i, start=t, dur=d, text=SEG[i]['vo']))
        t += d + GAP + PAUSE.get(i, 0)
    total = t + TAIL
    scn = {}
    for k, (ln, _) in S.items():
        ln = MOVE.get(k, ln)
        assert ln in LINES, (k, ln)
        scn.setdefault(ln, []).append(k)
    sc = []
    for n, l in enumerate(L):
        end = L[n + 1]['start'] if n + 1 < len(L) else total
        ks = sorted(scn.get(l['id'], []))
        if not ks:
            sc[-1]['end'] = end
            continue
        st = 0.0 if n == 0 else l['start'] - 0.15
        step = (end - st) / len(ks)
        for j, k in enumerate(ks):
            sc.append(dict(k=k, start=st + j * step, end=st + (j + 1) * step))
    for a, b in zip(sc, sc[1:]):
        a['end'] = b['start']
    sc[-1]['end'] = total
    # long scenes -> several shots of the same image (wide, then close crops) so the picture changes every ~4.5 s
    out = []
    for s in sc:
        d = s['end'] - s['start']
        m = max(1, round(d / 4.6)) if d > 6.2 else 1
        for j in range(m):
            out.append(dict(k=s['k'], start=s['start'] + j * d / m, end=s['start'] + (j + 1) * d / m, shot=j))
    return L, out, total


L, SC, TOTAL = timeline()


def captions():
    cap = []
    for l in L:
        words = l['text'].split()
        chunks, cur = [], []
        for w in words:
            cur.append(w)
            if len(' '.join(cur)) > 38 or w.endswith(('.', '?', '!')) and len(' '.join(cur)) > 14:
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        n = sum(len(' '.join(c)) for c in chunks)
        t = l['start']
        for c in chunks:
            d = l['dur'] * len(' '.join(c)) / n
            cap.append((t, t + d, ' '.join(c)))
            t += d
    return cap


CAP = captions()

# ---------- image helpers
_img = {}


def still(k):
    if k not in _img:
        im = cv2.imread(f'{ASSET}/up/{k}.jpg')
        _img[k] = cover(im)
    return _img[k]


def cover(im):
    h, w = im.shape[:2]
    s = max(W / w, H / h)
    if abs(s - 1) > 1e-3:
        im = cv2.resize(im, (round(w * s), round(h * s)), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    h, w = im.shape[:2]
    y, x = (h - H) // 2, (w - W) // 2
    return im[y:y + H, x:x + W].copy()


CLIPS = {os.path.basename(d): sorted(glob.glob(f'{d}/*.jpg')) for d in glob.glob(f'{ASSET}/clips/*')}
_cf = {}


def clipframe(k, i):
    fr = CLIPS[k]
    i = min(i, len(fr) - 1)
    key = (k, i)
    if key not in _cf:
        if len(_cf) > 120:
            _cf.clear()
        _cf[key] = cover(cv2.imread(fr[i]))
    return _cf[key]


def kb(im, p, idx):
    # slow push / pull with gentle drift; direction alternates per scene
    z = 1.0 + 0.07 * (p if idx % 2 == 0 else 1 - p)
    dx = (12 if idx % 3 == 0 else -12) * (p - .5) * 2
    M = np.float32([[z, 0, (1 - z) * W / 2 + dx], [0, z, (1 - z) * H / 2]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def scene_frame(n, t):
    s = SC[n]
    lt = t - s['start']
    p = min(max(lt / max(s['end'] - s['start'], .1), 0), 1)
    k = s['k']
    if s['shot'] > 0:
        z = 1.32
        cx = (0.36, 0.64, 0.5)[(s['shot'] - 1) % 3] * W
        cy = 0.47 * H
        M = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]])
        base = clipframe(k, 10**6) if k in CLIPS else still(k)
        return kb(cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), p, n)
    if k in CLIPS:
        fi = int(lt * 16)
        im = clipframe(k, fi)
        out = kb(im, p * .5, n)
        if k in FLASH:
            ce = len(CLIPS[k]) / 16
            a = max(0, 1 - abs(lt - ce) / .25)
            if a > 0:
                out = cv2.addWeighted(out, 1 - a, np.full_like(out, 255), a, 0)
        return out
    return kb(still(k), p, n)


# ---------- overlay text (PIL RGBA -> alpha blend)
def font(f, s, _c={}):
    if (f, s) not in _c:
        _c[(f, s)] = ImageFont.truetype(f, s)
    return _c[(f, s)]


def blend(base, ov, x, y):
    h, w = ov.shape[:2]
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]
    a = o[:, :, 3:4].astype(np.float32) / 255
    roi = base[y0:y1, x0:x1].astype(np.float32)
    base[y0:y1, x0:x1] = (roi * (1 - a) + o[:, :, 2::-1][:, :, :3].astype(np.float32) * a).astype(np.uint8)


def cap_img(text, _c={}):
    if text in _c:
        return _c[text]
    f = font(FM, 62)
    d0 = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    bb = d0.textbbox((0, 0), text, font=f, stroke_width=0)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new('RGBA', (tw + 80, th + 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 79, th + 49], 18, fill=(0, 0, 0, 150))
    d.text((40 - bb[0], 25 - bb[1]), text, font=f, fill=(255, 255, 255, 255))
    _c.clear() if len(_c) > 20 else None
    _c[text] = np.array(im)
    return _c[text]


def card_img(big, label, col):
    fb, fl = font(FB, 132 if len(big) < 16 else 96), font(FM, 44)
    d0 = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    bb, lb = d0.textbbox((0, 0), big, font=fb), d0.textbbox((0, 0), label, font=fl)
    w = max(bb[2] - bb[0], lb[2] - lb[0]) + 110
    h = (bb[3] - bb[1]) + (lb[3] - lb[1]) + 120
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(8, 10, 16, 205))
    d.rectangle([0, 26, 10, h - 27], fill=col + (255,))
    d.text((55 - bb[0], 40 - bb[1]), big, font=fb, fill=col + (255,))
    d.text((57 - lb[0], 40 + (bb[3] - bb[1]) + 36 - lb[1]), label, font=fl, fill=(235, 235, 235, 255))
    return np.array(im)


_card = {}


def draw_card(fr, t):
    for l in L:
        c = CARD.get(l['id'])
        if not c:
            continue
        a0, a1 = l['start'] + .15, l['start'] + l['dur'] + .5
        if not a0 <= t < a1:
            continue
        big, label, col, cu = c
        if cu:
            q = min(1, (t - a0) / min(1.6, l['dur'] * .7))
            q = 1 - (1 - q) ** 3
            big = cu[1].format(cu[0] * q)
            img = card_img(big, label, col)
        else:
            if l['id'] not in _card:
                _card[l['id']] = card_img(big, label, col)
            img = _card[l['id']]
        ein = min(1, (t - a0) / .35)
        eout = min(1, (a1 - t) / .3)
        x = int(110 - (1 - (1 - ein) ** 3) * 0 - (1 - ein) * 140)
        im = img.copy()
        im[:, :, 3] = (im[:, :, 3] * min(ein, eout)).astype(np.uint8)
        blend(fr, im, x, 120)


def frame(t, n):
    # crossfade 0.3 s into scene n
    fr = scene_frame(n, t)
    if n > 0 and SC[n]['shot'] == 0 and t - SC[n]['start'] < .3:
        a = (t - SC[n]['start']) / .3
        fr = cv2.addWeighted(scene_frame(n - 1, t), 1 - a, fr, a, 0)
    # cinematic vignette-ish letterbox gradient at bottom for caption legibility
    if os.environ.get('CLEAN'):
        return fr
    draw_card(fr, t)
    for a, b, txt in CAP:
        if a <= t < b:
            ci = cap_img(txt)
            blend(fr, ci, (W - ci.shape[1]) // 2, H - 150 - ci.shape[0])
            break
    # fade in / out
    if t > TOTAL - 1.2:
        fr = (fr * max(0, (TOTAL - t) / 1.2)).astype(np.uint8)
    return fr


def part(i, n):
    N = int(TOTAL * FPS)
    a, b = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{OUT}/p{i}.mp4'], stdin=subprocess.PIPE)
    n_ = 0
    for f in range(a, b):
        t = f / FPS
        while n_ + 1 < len(SC) and SC[n_ + 1]['start'] <= t:
            n_ += 1
        if f == a:
            n_ = max(j for j in range(len(SC)) if SC[j]['start'] <= t)
        p.stdin.write(frame(t, n_).tobytes())
    p.stdin.close(); p.wait()


def audio():
    nar = f'{VO}/narration.m4a'
    parts, flt = [], []
    for j, l in enumerate(L):
        s = SEG[l['id']]
        a, b = max(0, s['start'] - .04), s['end'] + .12
        flt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={b - a - .06:.3f}:d=0.06,adelay={int((l['start'] - .04) * 1000)}|{int((l['start'] - .04) * 1000)}[a{j}]")
    g = ';'.join(flt) + ';' + ''.join(f'[a{j}]' for j in range(len(L))) + f'amix=inputs={len(L)}:normalize=0,apad,atrim=0:{TOTAL:.3f}[vo]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', nar, '-filter_complex', g, '-map', '[vo]', '-ar', '48000', '-ac', '2', f'{OUT}/vo.wav'], check=True)
    sc = f'{VO}/score.mp3'
    g = (f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{TOTAL:.3f},volume=0.16,afade=t=in:d=2,afade=t=out:st={TOTAL - 3:.3f}:d=3[m];"
         f"[m][0:a]sidechaincompress=threshold=0.03:ratio=3:attack=20:release=400[md];[0:a][md]amix=inputs=2:normalize=0[mx]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/vo.wav', '-stream_loop', '-1', '-i', sc, '-filter_complex', g, '-map', '[mx]',
                    '-t', f'{TOTAL:.3f}', f'{OUT}/mix_raw.wav'], check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{OUT}/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/mix_raw.wav', '-af',
                    f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",
                    '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', f'{OUT}/mix.m4a'], check=True)
    # srt
    def ts(x):
        return f'{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}'
    with open(f'{OUT}/captions_en.srt', 'w') as f:
        for n, (a, b, txt) in enumerate(CAP, 1):
            f.write(f'{n}\n{ts(a)} --> {ts(b)}\n{txt}\n\n')


def mux(n):
    with open(f'{OUT}/list.txt', 'w') as f:
        f.writelines(f"file '{OUT}/p{i}.mp4'\n" for i in range(n))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-i', f'{OUT}/mix.m4a', '-map', '0:v', '-map', '1:a',
                    '-c', 'copy', '-movflags', '+faststart', '-t', f'{TOTAL:.3f}', f'{OUT}/money_anim.mp4'], check=True)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'plan':
        print('total', round(TOTAL, 1), 'lines', len(L), 'scenes', len(SC))
        for s in SC:
            print(s['k'], s['shot'], round(s['start'], 1), round(s['end'] - s['start'], 1), 'clip' if s['k'] in CLIPS else '')
    elif c == 'audio':
        audio()
    elif c == 'part':
        part(int(sys.argv[2]), int(sys.argv[3]))
    elif c == 'mux':
        mux(int(sys.argv[2]))
    elif c == 'still':
        for t in map(float, sys.argv[2:]):
            n = max(j for j in range(len(SC)) if SC[j]['start'] <= t)
            cv2.imwrite(f'{OUT}/st_{t}.jpg', frame(t, n))
