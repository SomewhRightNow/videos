# teeth1 — "100 years ago" channel, Short 1 (1440x2560, 30 fps).
# Stills (img/<k>_21.png, or up/<k>.png if upscaled) -> depth_parallax 2.5D, film_finish, serif year stamp + italic subtitle
# + top timeline (ref: _refs/xq/HIST_LESSONS.md), word captions, hook on first frame, VO + music via vo_mix.py + soft SFX.
import json, os, subprocess, sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
sys.path.insert(0, P); from script import L
W, H, FPS = 1440, 2560, 30
T = '/home/user/Filmler/_engine/tools'; SFX = '/home/user/Filmler/_sfx/sfx-kit/sounds'; FD = '/home/user/Filmler/fonts'
OUTNAME = 'out/Before Toothbrushes.mp4'
os.makedirs('build/seg', exist_ok=True); os.makedirs('out', exist_ok=True)
words = {int(k): v for k, v in json.load(open('words.json')).items()}
dur = [float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'vo/{i:02d}.wav'],
                            capture_output=True, text=True).stdout) for i in range(len(L))]
LEAD, GAP, TAIL = 0.25, 0.22, 1.5
GAPS = {2: 0.35, 8: 0.3}
start = []; t = LEAD
for i, d in enumerate(dur): start.append(t); t += d + GAPS.get(i, GAP)
END = start[-1] + dur[-1] + TAIL
def wt(i, w, k=0):
    n = 0
    for x in words[i]:
        if x[0].lower().strip('.,!?') == w:
            if n == k: return start[i] + x[1]
            n += 1
    raise KeyError((i, w))
# (start, still, move, amt, year, subtitle)
cut = [
 (0,                    's01', 'dolly', 0.8, '1925', 'United States'),
 (start[1] - 0.05,      's02', 'truck', 0.8, '1925', 'Fewer than 1 in 4 owned a toothbrush'),
 (start[2] - 0.05,      's04', 'dolly', 1.1, '1925', None),
 (start[3] - 0.05,      's03', 'dolly', 0.9, '1925', 'The chew stick'),
 (wt(4, 'in') - 0.1,    's05', 'truck', 0.8, 'TODAY', 'The miswak is still in use'),
 (start[5] - 0.05,      's06', 'dolly', 1.1, '1925', 'Tooth powder'),
 (start[6] - 0.05,      's07', 'dolly', 0.8, '1925', 'Powder on a damp cloth'),
 (start[7] - 0.05,      's08', 'dolly', 1.1, '1920s', 'Hog bristles, bone handle'),
 (start[8] - 0.05,      's09', 'dolly', 0.8, '1938', 'The first nylon bristles'),
 (wt(9, 'a', 1) - 0.08, 's10', 'truck', 0.9, '1943', 'World War II'),
 (wt(10, 'and') - 0.08, 's11', 'dolly', 0.8, '1946', 'The habit comes home'),
 (start[11] - 0.05,     's12', 'dolly', 0.7, '1925', None),
]
segs = []
for j, c in enumerate(cut):
    t1 = cut[j + 1][0] if j + 1 < len(cut) else END
    segs.append(dict(t0=c[0], t1=t1, key=c[1], move=c[2], amt=c[3], year=c[4], sub=c[5]))
for s in segs: print(f"{s['key']} {s['t0']:6.2f}-{s['t1']:6.2f} ({s['t1']-s['t0']:.2f}s) {s['year']} {s['sub']}")
print('END', round(END, 2))

def src(k):
    return f'up/{k}.png' if os.path.exists(f'up/{k}.png') else f'img/{k}_21.png'
def render(j):
    s = segs[j]; d = s['t1'] - s['t0']; out = f'build/seg/{j:02d}.mp4'
    if os.path.exists(out) and os.environ.get('REDO') != '1': return out
    subprocess.run(['python3', f'{T}/depth_parallax.py', src(s['key']), out, '--w', str(W), '--h', str(H), '--dur', f'{d + 0.1:.3f}',
                    '--fps', str(FPS), '--move', s['move'], '--amt', str(s['amt'])], check=True, capture_output=True)
    return out

PREVIEW = os.environ.get('PREVIEW')
if os.environ.get('RENDER_ONLY'):
    for j, s_ in enumerate(segs):
        if os.path.exists(src(s_['key'])): print(render(j), flush=True)
    sys.exit(0)
if os.environ.get('AUDIO_ONLY') != '1':
    if not PREVIEW:
        with ThreadPoolExecutor(2) as ex: files = list(ex.map(render, range(len(segs))))
        lst = open('build/list.txt', 'w')
        fr = [round(s['t0'] * FPS) for s in segs] + [round(END * FPS)]
        for j, f in enumerate(files):
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-frames:v', str(fr[j + 1] - fr[j]), '-c:v', 'libx264', '-crf', '12',
                            '-pix_fmt', 'yuv420p', '-r', str(FPS), f'build/seg/c{j:02d}.mp4'], check=True)
            lst.write(f"file 'seg/c{j:02d}.mp4'\n")
        lst.close()
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'build/list.txt', '-c', 'copy', 'build/cat.mp4'], check=True)
        subprocess.run(['python3', f'{T}/film_finish.py', 'build/cat.mp4', 'build/fin.mp4', '--strength', '0.55'], check=True)

    # ---------------- overlays ----------------
    FA = f'{FD}/Anton-Regular.ttf'; FS = f'{FD}/Cormorant-600.ttf'; FI = f'{FD}/CormorantItalic-400.ttf'
    FONTS = {z: ImageFont.truetype(FA, z) for z in (112, 100, 90, 80)}
    fyear = ImageFont.truetype(FS, 168); fsub = ImageFont.truetype(FI, 72); ftl = ImageFont.truetype(FS, 52)
    fhook_y = ImageFont.truetype(FS, 250); fhook = ImageFont.truetype(FA, 118)
    AMBER = (240, 196, 120); CREAM = (246, 238, 222)

    def shadowed(draw_fn, blur=14, dark=200):
        """draw_fn(draw) paints white-ish text on a transparent layer; returns layer with soft dark halo underneath."""
        fg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(fg))
        a = np.array(fg.split()[3]).astype(np.float32)
        sh = Image.fromarray(np.clip(a * dark / 255, 0, 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(blur))
        sh = Image.fromarray(np.clip(np.array(sh).astype(np.float32) * 1.6, 0, 235).astype(np.uint8))
        sh = Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [sh])
        return Image.alpha_composite(sh, fg)

    # stamp layers (static per segment), cached by (year, sub)
    stamp_cache = {}
    def stamp(year, sub):
        if (year, sub) in stamp_cache: return stamp_cache[(year, sub)]
        def f(d):
            x, y = 96, 150
            d.text((x, y), year, font=fyear, fill=CREAM)
            yw = d.textlength(year, font=fyear)
            d.line([(x + 4, y + 205), (x + 4 + max(yw, 160), y + 205)], fill=AMBER, width=4)
            if sub: d.text((x + 2, y + 222), sub, font=fsub, fill=(236, 230, 218))
        stamp_cache[(year, sub)] = shadowed(f); return stamp_cache[(year, sub)]

    # timeline (top right, vertical-friendly): 1925 . 1938 . 1943 . 1946
    YEARS = ['1925', '1938', '1943', '1946']; TX0, TX1, TY = 760, W - 96, 222
    tick_x = {y: TX0 + (TX1 - TX0) * k / 3 for k, y in enumerate(YEARS)}
    def tl_layer(active_x, active_year):
        def f(d):
            d.line([(TX0, TY), (TX1, TY)], fill=(236, 230, 218, 150), width=3)
            d.line([(TX0, TY), (active_x, TY)], fill=AMBER, width=5)
            for y, x in tick_x.items():
                on = (y == active_year)
                d.ellipse([x - 8, TY - 8, x + 8, TY + 8], fill=AMBER if int(y) <= int(active_year) else (236, 230, 218))
                tw = d.textlength(y, font=ftl); d.text((x - tw / 2, TY + 22), y, font=ftl, fill=AMBER if on else (236, 230, 218, 200))
            d.ellipse([active_x - 15, TY - 15, active_x + 15, TY + 15], outline=AMBER, width=4)
        return shadowed(f, blur=10, dark=170)
    tl_cache = {}
    def timeline(t, seg_idx):
        s = segs[seg_idx]
        if not s['year'].isdigit() or s['year'] not in YEARS:
            if s['year'] == '1920s': yr = '1925'
            else: return None, 0
        else: yr = s['year']
        # animate the dot from previous year to this one over 0.6 s
        prev = yr
        for k in range(seg_idx - 1, -1, -1):
            if segs[k]['year'] in YEARS: prev = segs[k]['year']; break
        u = min(1, max(0, (t - s['t0']) / 0.6)); u = 1 - (1 - u) ** 3
        x = tick_x[prev] + (tick_x[yr] - tick_x[prev]) * u
        key = (round(x), yr if u > 0.5 else prev)
        if key not in tl_cache: tl_cache[key] = tl_layer(x, key[1])
        return tl_cache[key], 1

    # hook (first 2.6 s): big serif 1925 + two lines
    def hook_layer():
        def f(d):
            yw = d.textlength('1925', font=fhook_y); d.text(((W - yw) / 2, 40), '1925', font=fhook_y, fill=CREAM)
            for k, (s, col) in enumerate([('MOST AMERICANS', (255, 255, 255)), ('HAD NO TOOTHBRUSH', AMBER)]):
                bw = d.textlength(s, font=fhook); d.text(((W - bw) / 2, int(H * 0.60) + k * 150), s, font=fhook, fill=col,
                                                         stroke_width=8, stroke_fill=(0, 0, 0))
        return shadowed(f, blur=18, dark=210)
    HOOK = hook_layer()

    chunks = []
    for i in range(len(L)):
        ws = [(w[0], start[i] + w[1], start[i] + w[2]) for w in words[i]]
        k = 0
        while k < len(ws):
            c = ws[k:k + 3]
            if len(c) == 3 and c[1][0].endswith((',', '.', '?')): c = c[:2]
            chunks.append(c); k += len(c)
    spans = []
    for n, c in enumerate(chunks):
        nxt = chunks[n + 1][0][1] if n + 1 < len(chunks) else END
        spans.append((c[0][1] - 0.05, min(nxt, c[-1][2] + 0.6), c))

    def fade(layer, a):
        if a >= 1: return layer
        l2 = layer.copy(); l2.putalpha(Image.fromarray((np.array(layer.split()[3]) * a).astype(np.uint8))); return l2

    def overlay(t, base):
        im = base
        si = max(j for j, s in enumerate(segs) if s['t0'] <= t + 1e-6)
        s = segs[si]
        if t < 2.6:
            im = Image.alpha_composite(im, fade(HOOK, 1 if t < 2.3 else (2.6 - t) / 0.3))
        else:
            a = min(1, (t - max(s['t0'], 2.6)) / 0.25)
            im = Image.alpha_composite(im, fade(stamp(s['year'], s['sub']), a))
            tl, ok = timeline(t, si)
            if ok: im = Image.alpha_composite(im, tl)
        d = ImageDraw.Draw(im)
        for (a0, a1, c) in spans:
            if a0 <= t < a1 and t >= 2.6 or (a0 <= t < a1 and False):
                txt = [w[0].upper() for w in c]; sp = 26
                for sz in (112, 100, 90, 80):
                    fc_ = FONTS[sz]; widths = [d.textlength(q, font=fc_) for q in txt]; tot = sum(widths) + sp * (len(txt) - 1)
                    if tot < W - 160: break
                x = (W - tot) / 2; y = int(H * 0.69); pop = min(1.0, (t - a0) / 0.08)
                act = max([k for k, q in enumerate(c) if q[1] - 0.03 <= t] or [0])
                for k, (s_, bw) in enumerate(zip(txt, widths)):
                    d.text((x, y + (1 - pop) * 12), s_, font=fc_, fill=AMBER if k == act else (255, 255, 255), stroke_width=9, stroke_fill=(0, 0, 0))
                    x += bw + sp
                break
        return im

    if PREVIEW:
        for tt in [float(x) for x in PREVIEW.split(',')]:
            si = max(j for j, s in enumerate(segs) if s['t0'] <= tt + 1e-6)
            b = Image.open(src(segs[si]['key'])).convert('RGBA').resize((W, H), Image.LANCZOS)
            overlay(tt, b).convert('RGB').resize((540, 960)).save(f'build/prev_{tt:05.1f}.jpg', quality=88)
        sys.exit(0)
    cmd_in = ['ffmpeg', '-v', 'error', '-i', 'build/fin.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    cmd_out = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'build/ov.mp4']
    pi = subprocess.Popen(cmd_in, stdout=subprocess.PIPE); po = subprocess.Popen(cmd_out, stdin=subprocess.PIPE)
    n = 0
    while True:
        b = pi.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        po.stdin.write(overlay(n / FPS, Image.frombytes('RGB', (W, H), b).convert('RGBA')).convert('RGB').tobytes()); n += 1
    po.stdin.close(); po.wait(); print('frames', n)

# ---------------- audio: VO stem -> vo_mix (music) -> soft SFX -> -14 LUFS -> whisper check ----------------
inputs, filt = [], []
for i in range(len(L)):
    inputs += ['-i', f'vo/{i:02d}.wav']; filt.append(f'[{i}:a]aresample=48000,adelay={int(start[i] * 1000)}:all=1[v{i}]')
filt.append(''.join(f'[v{i}]' for i in range(len(L))) + f'amix=inputs={len(L)}:normalize=0,apad,atrim=0:{END:.3f}')
subprocess.run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', ';'.join(filt), '-ar', '48000', '-ac', '2', 'build/vo_full.wav'], check=True)
r = subprocess.run(['python3', f'{T}/vo_mix.py', '--vo', 'build/vo_full.wav', '--music', '/home/user/Filmler/_music/story/Wholesome.mp3',
                    '--dur', f'{END:.2f}', '--out', 'build/vm.wav', '--no-check'], capture_output=True, text=True); print(r.stdout[-600:], r.stderr[-400:])
sfx = [('whooshes/whoosh-slow-soft', segs[1]['t0'] - 0.35, -20), ('whooshes/whoosh-medium-soft', segs[3]['t0'] - 0.2, -22),
       ('whooshes/whoosh-slow-soft', segs[4]['t0'] - 0.35, -20), ('shimmers/shimmer-short-soft', segs[8]['t0'], -20),
       ('whooshes/whoosh-medium-soft', segs[9]['t0'] - 0.25, -20), ('booms-and-bass/boom-drop-soft', segs[9]['t0'], -16),
       ('shimmers/shimmer-short-soft', segs[10]['t0'], -22), ('whooshes/whoosh-slow-soft', segs[11]['t0'] - 0.35, -20)]
ins, fl = ['-i', 'build/vm.wav'], []
for k, (f, tt, g) in enumerate(sfx):
    ins += ['-i', f'{SFX}/{f}.wav']; fl.append(f'[{k + 1}:a]aresample=48000,volume={g}dB,adelay={int(max(0, tt) * 1000)}:all=1[s{k}]')
fl.append('[0:a]' + ''.join(f'[s{k}]' for k in range(len(sfx))) + f'amix=inputs={1 + len(sfx)}:normalize=0,atrim=0:{END:.3f},loudnorm=I=-14:TP=-1.5:LRA=11')
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fl), '-ar', '48000', '-ac', '2', 'build/mix.wav'], check=True)
sys.path.insert(0, T); from vo_mix import whisper_ratio
ratio, got = whisper_ratio('build/vo_full.wav', 'build/mix.wav'); print('whisper_match', round(ratio, 3))
if ratio < 0.85: sys.exit('MIX FAIL: voice not clear enough')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/ov.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16',
                '-maxrate', '45M', '-bufsize', '90M', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709',
                '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUTNAME], check=True)
print('OUT', os.path.abspath(OUTNAME))
