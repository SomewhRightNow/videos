# MBAPPÉ'S EMIRATES NIGHT — horizontal 2560x1440 edit (12.12). Inputs: gpu-mbp-emirates (out/up, out/clips) in /dev/shm/gme, VO /dev/shm/mbvoh/final + words.json.
# Steps: timeline -> segs (depth_parallax stills / clips, film_finish baked per segment) -> base concat -> audio -> part N K (overlays) -> join.
import os, sys, json, re, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/user/Filmler/_engine/tools')
from film_finish import chain
W, H, FPS = 2560, 1440, 30
G = '/dev/shm/gme/out'; R = '/dev/shm/mbf'; VO = '/dev/shm/mbvoh/final'
F = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); RED = (215, 25, 35); WH = (255, 255, 255); INK = (10, 12, 20); ARSR = (219, 0, 7)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
TXT = {l['id']: l['text'] for l in json.load(open(f'{P}/vo_lines_h.json'))}
# line -> [(scene, anchor)] ; anchor None = line start, list = candidate word prefixes (whisper, after previous anchor)
PLAN = {1: [('h16f', None), ('h09', ['falling'])], 2: [('h02', None)], 3: [('h03', None)], 4: [('h04', None), ('h05', ['mbap', 'bap', 'em'])],
        5: [('h06', None)], 6: [('h07', None)], 7: [('h08', None), ('h10', ['one'])], 8: [('h11', None), ('h12c', ['the', 'emirates'])],
        9: [('h13', None), ('h14', ['scored', 'odeg']), ('h15', ['and'])], 10: [('h25', None), ('h01', ['lost'])],
        11: [('h17', None)], 12: [('h19', None), ('h20', ['3', 'three'])], 13: [('h21', None), ('h22', ['4', 'four'])], 14: [('h23', None)],
        15: [('h24c', None)], 16: [('h26', None), ('h27', ['mbap', 'bap', 'em', 'walked'])], 17: [('h28', None)], 18: [('h29', None)],
        21: [('ref_bg', None)], 22: [], 23: [('h18c', None)], 24: [], 25: []}
ORDER = [1, 2, 21, 3, 4, 5, 6, 7, 8, 22, 9, 10, 11, 23, 12, 24, 13, 14, 15, 16, 17, 25, 18]
GAPS = {1: 0.5, 2: 0.3, 21: 0.7, 5: 0.3, 6: 0.2, 7: 0.9, 8: 0.3, 22: 0.7, 9: 0.9, 10: 0.15, 11: 0.3, 23: 0.8, 12: 0.3, 24: 0.7, 13: 0.9, 14: 0.7, 15: 0.5, 16: 2.4, 17: 0.4, 25: 0.6}
CLIPS = {k: f'{G}/clips/{k}.mp4' for k in ('h02', 'h07', 'h08', 'h13', 'h14', 'h19', 'h21', 'h26', 'h27')}
CLIPTRIM = {'h13': 22}  # frames kept (ball passes through leg after)
LOCAL = ('h16f', 'h12c', 'h24c', 'h18c')
MOVE = {'h03': ('truck', 1.0), 'h15': ('truck', -1.0), 'h23': ('truck', 0.8), 'h05': ('orbit', 1.0), 'h29': ('orbit', 1.0), 'h22': ('orbit', 1.0),
        'h28': ('dolly', 0.7), 'ref_bg': ('dolly', 0.8), 'h16f': ('dolly', 1.4), 'h01': ('dolly', 1.3), 'h24c': ('dolly', 0.9), 'h12c': ('truck', 0.6), 'h25': ('truck', 0.8), 'h09': ('dolly', 1.4)}

def norm(w): return re.sub(r'[^a-z0-9]', '', w.lower())
def timeline():
    WD = json.load(open('/dev/shm/mbvoh/words.json')); t = 0.35; lines = []; scenes = []
    for i in ORDER:
        wd = WD[str(i)]['words']; s0 = max(0.0, wd[0][1] - 0.06); e0 = min(WD[str(i)]['dur'], wd[-1][2] + 0.12)
        ls = t; lines.append({'id': i, 't': ls, 'a': s0, 'b': e0, 'words': [(w, ls + a - s0, ls + b - s0) for w, a, b in wd]})
        k = 0
        for sc, anc in PLAN[i]:
            if anc is None: st = 0.0 if i == 1 else ls - 0.12
            else:
                st = None
                for j in range(k, len(wd)):
                    if any(norm(wd[j][0]).startswith(c) for c in anc): st = ls + wd[j][1] - s0 - 0.08; k = j + 1; break
                if st is None: st = ls + (e0 - s0) * 0.5; print('WARN anchor', i, sc)
            scenes.append([sc, st, i])
        t = ls + (e0 - s0) + GAPS.get(i, 0.22)
    total = t + 3.0
    for j, s in enumerate(scenes): s.append(scenes[j + 1][1] if j + 1 < len(scenes) else total)
    # frame-exact
    seg = [{'k': k, 'f0': round(a * FPS), 'f1': round(b * FPS), 'line': ln} for k, a, ln, b in scenes]
    json.dump({'lines': lines, 'segs': seg, 'total': round(total * FPS) / FPS}, open(f'{R}/timeline.json', 'w'), indent=0)
    for s in seg: print(s['k'], round(s['f0'] / FPS, 2), round((s['f1'] - s['f0']) / FPS, 2))
    print('TOTAL', round(total, 2))

def build_seg(j):
    T = json.load(open(f'{R}/timeline.json')); s = T['segs'][j]; k = s['k']; n = s['f1'] - s['f0']; out = f'{R}/seg/{j:02d}.mp4'
    fc = lambda src: chain(0.8).replace('[0:v]', src)
    enc = ['-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-frames:v', str(n)]
    if k in CLIPS:
        nf = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', CLIPS[k]], capture_output=True, text=True).stdout.split(',')[0])
        nf = min(nf, CLIPTRIM.get(k, nf)); nat = nf / 16
        need = n / FPS; f = min(1.35, max(1.0, need / nat)); hold = max(0.0, need - nat * f) + 0.1
        pre = (f"[0:v]trim=end_frame={nf},setpts=PTS-STARTPTS,setpts=PTS*{f:.4f},fps={FPS},scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,tpad=stop_mode=clone:stop_duration={hold:.2f},"
               f"scale=w='2560*(1+0.035*n/{n})':h=-2:eval=frame,crop=2560:1440[c];")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', CLIPS[k], '-filter_complex', pre + fc('[c]'), '-map', '[v]'] + enc + [out], check=True)
    else:
        src = f'{R}/{k}.jpg' if k in LOCAL else f'{G}/up/{k}.jpg'; mv, amt = MOVE.get(k, ('dolly', 1.0)); tmp = f'{R}/seg/{j:02d}_dp.mp4'
        subprocess.run(['python3', '/home/user/Filmler/_engine/tools/depth_parallax.py', src, tmp, '--w', str(W), '--h', str(H), '--dur', f'{(n + 0.5) / FPS:.4f}',
                        '--fps', str(FPS), '--move', mv, '--amt', str(amt)], check=True, capture_output=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-filter_complex', fc('[0:v]'), '-map', '[v]'] + enc + [out], check=True); os.remove(tmp)
    print('seg', j, k, n, flush=True)

# ---------- overlays ----------
_CR = {}
def crest(i, s):
    if (i, s) not in _CR:
        im = Image.open(f'{P}/crests/{i}.png').convert('RGBA'); im = im.crop(im.getbbox()); r = s / max(im.size)
        _CR[(i, s)] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _CR[(i, s)]
NUM = [('two-nil', '2-0'), ('One-nil', '1-0'), ('Two-one', '2-1'), ('Three-one', '3-1'), ('Three-two', '3-2'), ('Four-two', '4-2'), ('thirty-eight', '38'),
       ('Thirteen', '13'), ('nineteen', '19'), ('Forty-five', '45'), ('Six goals', '6 goals'), ('six goals', '6 goals'), ('two, Real Madrid four', '2, Real Madrid 4')]
def caps(TL):
    out = []
    for l in TL['lines']:
        txt = TXT[l['id']]
        for a, b in NUM: txt = txt.replace(a, b)
        words = txt.split(); cs, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= 5 or w[-1] in '.,?!:': cs.append(' '.join(cur)); cur = []
        if cur: cs.append(' '.join(cur))
        tot = sum(len(c) + 4 for c in cs); tt = l['t']; d = l['b'] - l['a']
        for c in cs: dd = d * (len(c) + 4) / tot; out.append((tt, tt + dd, c)); tt += dd
    return out
def LI(TL, i): return next(l for l in TL['lines'] if l['id'] == i)
def wt(TL, ln, cands, after=0.0):
    l = LI(TL, ln)
    for w, a, b in l['words']:
        if a >= after and any(norm(w).startswith(c) for c in cands): return a
    return l['t']
def events(TL):
    E = {}  # score changes: (t, ars, rma, minute, scorer)
    seg = {s['k']: s['f0'] / FPS for s in TL['segs'] if s['line'] > 1}
    E['goals'] = [(seg['h10'], 0, 1, "2'", 'MBAPPÉ'), (wt(TL, 8, ['dio', 'made']), 0, 2, "4'", 'DIOMANDE'), (seg['h14'], 1, 2, "13'", 'ØDEGAARD'),
                  (LI(TL, 11)['t'], 1, 3, "19'", 'MBAPPÉ'), (seg['h20'], 2, 3, "38'", 'GYÖKERES'), (seg['h22'], 2, 4, "45+3'", 'BELLINGHAM')]
    E['bug'] = (LI(TL, 3)['t'] + 0.4, LI(TL, 16)['t'] + 5.0)
    E['ht'] = LI(TL, 14)['t']; E['ft'] = LI(TL, 16)['t']
    return E
def put_crest(ov, i, size, cx, cy, v):
    if v <= 0.02: return
    im = crest(i, size)
    if v < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda a: int(a * v)))
    ov.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def scorebug(d, ov, t, E):
    a0, a1 = E['bug']
    if not (a0 <= t < a1 + 0.4): return
    v = ease((t - a0) / 0.4) * (1 - ease((t - a1) / 0.4)); al = int(235 * v)
    ars = rma = 0; mins = "0'"
    for g in E['goals']:
        if t >= g[0]: ars, rma, mins = g[1], g[2], g[3]
    if t >= E['ft']: mins = 'FT'
    elif t >= E['ht']: mins = 'HT'
    x0 = 46 - int((1 - v) * 60); y0 = 40; h = 76
    d.rounded_rectangle([x0, y0, x0 + 600, y0 + h], 14, fill=(12, 13, 18, al)); d.rectangle([x0, y0 + h - 5, x0 + 600, y0 + h], fill=YEL + (al,))
    ov.alpha_composite(crest(359, 54), (x0 + 16, y0 + 10)) if v > 0.5 else None
    d.text((x0 + 84, y0 + h / 2), 'ARS', font=fB(46), fill=WH + (int(255 * v),), anchor='lm')
    d.rounded_rectangle([x0 + 178, y0 + 10, x0 + 318, y0 + h - 14], 8, fill=(250, 250, 250, al))
    d.text((x0 + 248, y0 + h / 2 - 2), f'{ars} - {rma}', font=fB(50), fill=INK + (int(255 * v),), anchor='mm')
    d.text((x0 + 334, y0 + h / 2), 'RMA', font=fB(46), fill=WH + (int(255 * v),), anchor='lm')
    ov.alpha_composite(crest(86, 54), (x0 + 424, y0 + 10)) if v > 0.5 else None
    d.text((x0 + 560, y0 + h / 2), mins, font=fB(42), fill=YEL + (int(255 * v),), anchor='mm')
def goalcard(ov, d, t, E):
    for g in E['goals']:
        lt = t - g[0] - 0.15
        if 0 <= lt < 3.4:
            v = ease(lt / 0.3) * (1 - ease((lt - 3.0) / 0.4)); col = ARSR if g[4] in ('ØDEGAARD', 'GYÖKERES') else WH
            x = 46 - int((1 - v) * 120); y = 1090; f = fA(78); txt = f"{g[4]} {g[3]}"; tw = d.textlength(txt, font=f)
            d.rectangle([x, y, x + 190, y + 104], fill=YEL + (int(255 * v),)); d.text((x + 95, y + 52), 'GOAL', font=fA(62), fill=INK + (int(255 * v),), anchor='mm')
            d.rectangle([x + 190, y, x + 330 + tw, y + 104], fill=(12, 13, 18, int(235 * v))); d.rectangle([x + 190, y + 98, x + 330 + tw, y + 104], fill=col + (int(255 * v),))
            put_crest(ov, 359 if col == ARSR else 86, 80, x + 255, y + 50, v); d.text((x + 310, y + 54), txt, font=f, fill=WH + (int(255 * v),), anchor='lm')
def kinetic(d, txt, x, y, size, t0, t, col, t1=None, anchor='mm'):
    lt = t - t0
    if lt < 0 or (t1 is not None and t > t1 + 0.25): return
    u = ease(lt / 0.2); s = int(size * (1.25 - 0.25 * u)); a = int(255 * min(1, lt / 0.12) * (1 - (ease((t - t1) / 0.25) if t1 else 0)))
    d.text((x, y), txt, font=fA(s), fill=col + (a,), anchor=anchor, stroke_width=max(3, s // 18), stroke_fill=(0, 0, 0, a))
def chip(d, txt, x, y, t0, t, t1, col=YEL, fg=INK, size=40, anchor='l'):
    v = ease((t - t0) / 0.3) * (1 - ease((t - t1) / 0.3))
    if v <= 0: return
    f = fO(size); w = d.textlength(txt, font=f) + 56
    if anchor == 'm': x = x - w / 2
    d.rounded_rectangle([x, y, x + w, y + size * 1.7], int(size * 0.85), fill=col + (int(240 * v),)); d.text((x + 28, y + size * 0.85), txt, font=f, fill=fg + (int(255 * v),), anchor='lm')
def timeline_strip(d, t, t0, t1, E):  # 6 goals on a 0-45' bar
    v = ease((t - t0) / 0.4) * (1 - ease((t - t1) / 0.4))
    if v <= 0: return
    x0, x1, y = 380, 2180, 880; al = int(255 * v)
    d.rounded_rectangle([x0 - 40, y - 150, x1 + 40, y + 120], 28, fill=(10, 12, 20, int(200 * v)))
    d.line([(x0, y), (x1, y)], fill=WH + (al,), width=8)
    for m in (0, 15, 30, 45): xm = x0 + (x1 - x0) * m / 48; d.line([(xm, y - 16), (xm, y + 16)], fill=WH + (al,), width=4); d.text((xm, y + 50), f"{m}'", font=fB(40), fill=(200, 200, 210, al), anchor='mm')
    for i, (gt, a, r, mn, nm) in enumerate(E['goals']):
        if t < t0 + 0.3 + i * 0.28: continue
        m = {"2'": 2, "4'": 4, "13'": 13, "19'": 19, "38'": 38, "45+3'": 47}[mn]; xm = x0 + (x1 - x0) * m / 48; ars = nm in ('ØDEGAARD', 'GYÖKERES')
        u = ease((t - t0 - 0.3 - i * 0.28) / 0.25); rr = int(30 * u)
        d.ellipse([xm - rr, y - rr, xm + rr, y + rr], fill=(ARSR if ars else WH) + (al,), outline=INK + (al,), width=4)
        d.text((xm, y - (100 if i % 2 == 0 else 64)), f"{nm} {mn}", font=fB(38), fill=(YEL if not ars else (255, 120, 120)) + (int(al * u),), anchor='mm')
def ftcard(ov, d, t, t0, t1):
    v = ease((t - t0) / 0.4) * (1 - ease((t - t1) / 0.4))
    if v <= 0: return
    al = int(255 * v); y = 840; d.rounded_rectangle([500, y, 2060, y + 300], 30, fill=(10, 12, 20, int(215 * v)))
    d.text((1280, y + 44), 'FULL TIME · CHAMPIONS LEAGUE', font=fO(40), fill=YEL + (al,), anchor='mm')
    put_crest(ov, 359, 150, 640, y + 180, v); put_crest(ov, 86, 150, 1920, y + 180, v)
    d.text((960, y + 180), 'ARSENAL', font=fA(76), fill=WH + (al,), anchor='mm'); d.text((1620, y + 180), 'REAL MADRID', font=fA(76), fill=WH + (al,), anchor='mm')
    d.text((1280, y + 180), '2-4', font=fA(130), fill=YEL + (al,), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, al))
def chrome(d):
    pw, ph = 500, 112; x0 = W - pw - 46; y0 = H - ph - 40
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], ph // 2, fill=RED, outline=WH, width=4)
    bx, by = x0 + 46, y0 + ph / 2  # bell
    d.ellipse([bx - 20, by - 26, bx + 20, by + 14], fill=WH); d.rectangle([bx - 24, by + 6, bx + 24, by + 16], fill=WH); d.ellipse([bx - 7, by + 14, bx + 7, by + 28], fill=WH)
    d.text((x0 + pw / 2 + 30, y0 + 42), 'SUBSCRIBE', font=fB(60), fill=WH, anchor='mm'); d.text((x0 + pw / 2 + 30, y0 + 88), 'A NEW STORY EVERY WEEK', font=fB(30), fill=YEL, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 46; ty = 44
    d.rounded_rectangle([tx1 - sw - 80, ty, tx1, ty + 54], 18, fill=(12, 13, 18)); d.rectangle([tx1 - sw - 80, ty, tx1, ty + 4], fill=YEL)
    bx = tx1 - sw - 62; d.rounded_rectangle([bx, ty + 15, bx + 30, ty + 39], 6, fill=RED); d.polygon([(bx + 11, ty + 20), (bx + 11, ty + 34), (bx + 22, ty + 27)], fill=WH)
    d.text((tx1 - 16, ty + 28), sg, font=fs, fill=(225, 226, 232), anchor='rm')
class Ctx:
    def __init__(s):
        s.TL = json.load(open(f'{R}/timeline.json')); s.E = events(s.TL); s.CAPS = caps(s.TL); L = {l['id']: l for l in s.TL['lines']}; s.L = L
        s.segst = [x['f0'] / FPS for x in s.TL['segs']]; s.segk = [x['k'] for x in s.TL['segs']]
        s.flash = set(round(s.E['goals'][i][0] * FPS) for i in range(6)) | {s.TL['segs'][[x['k'] for x in s.TL['segs']].index('h09')]['f0']}
        s.end = L[18]['t'] + 0.2
def overlay(c, t):
    ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); L = c.L
    if t < 2.9:
        kinetic(d, '6 GOALS.', W / 2, 250, 190, 0.05, t, WH, 2.7); kinetic(d, 'ONE HALF.', W / 2, 440, 190, 0.45, t, YEL, 2.7)
        v = ease((t - 0.7) / 0.3) * (1 - ease((t - 2.7) / 0.25)); put_crest(ov, 359, 150, W / 2 - 520, 345, v); put_crest(ov, 86, 150, W / 2 + 520, 345, v)
    chip(d, 'CHAMPIONS LEAGUE · 9 DECEMBER 2026', W / 2, 150, L[3]['t'], t, L[3]['t'] + 4.2, anchor='m', size=44)
    chip(d, 'EMIRATES STADIUM · LONDON', W / 2, 238, L[3]['t'] + 0.5, t, L[3]['t'] + 4.2, col=(12, 13, 18), fg=WH, anchor='m', size=40)
    t21 = L[21]['t']; kinetic(d, "MBAPPÉ'S", 640, 520, 170, t21 - 0.05, t, YEL, L[3]['t'] - 0.4); kinetic(d, 'EMIRATES', 640, 710, 190, t21 + 0.3, t, WH, L[3]['t'] - 0.4); kinetic(d, 'NIGHT', 640, 900, 190, t21 + 0.45, t, WH, L[3]['t'] - 0.4)
    v = ease((t - t21 - 0.7) / 0.35) * (1 - ease((t - L[3]['t'] + 0.4) / 0.25))
    if v > 0: put_crest(ov, 359, 210, 1720, 640, v); put_crest(ov, 86, 210, 2180, 640, v); d.text((1950, 640), 'VS', font=fA(110), fill=WH + (int(255 * v),), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, int(255 * v)))
    v = ease((t - L[3]['t'] - 0.2) / 0.35) * (1 - ease((t - L[3]['t'] - 4.2) / 0.3))
    if v > 0: put_crest(ov, 359, 170, W / 2 - 640, 225, v); put_crest(ov, 86, 170, W / 2 + 640, 225, v)
    kinetic(d, "19'", 700, 640, 420, L[10]['t'] + 0.3, t, YEL, c.segst[c.segk.index('h01')] - 0.05)
    kinetic(d, '3 GOALS · 19 MINUTES', W / 2, 250, 150, L[23]['t'] + 0.2, t, YEL, L[12]['t'] - 0.3)
    kinetic(d, 'ONE GOAL AWAY', W / 2, 250, 150, L[24]['t'] + 0.3, t, WH, L[13]['t'] - 0.3)
    if L[14]['t'] - 0.1 <= t < L[15]['t'] + 0.3: timeline_strip(d, t, L[14]['t'] - 0.1, L[15]['t'] + 0.2, c.E)
    ftcard(ov, d, t, c.E['ft'] + 0.2, c.E['ft'] + 4.6)
    t25 = L[25]['t']
    for i, (cands, lab) in enumerate(((['two', 'bap'], 'MBAPPÉ ×2'), (['dio'], 'DIOMANDE'), (['ode'], 'ØDEGAARD'), (['uga', 'yuh', 'gyo'], 'GYÖKERES'), (['bell'], 'BELLINGHAM'))):
        t0 = wt(c.TL, 25, cands); ars = lab in ('ØDEGAARD', 'GYÖKERES')
        chip(d, lab, 330 + i * 470, 300, t0, t, L[18]['t'] - 0.3, col=(ARSR if ars else WH), fg=(WH if ars else INK), size=48, anchor='m')
        put_crest(ov, 359 if ars else 86, 110, 330 + i * 470, 220, ease((t - t0) / 0.3) * (1 - ease((t - L[18]['t'] + 0.3) / 0.3)))
    kinetic(d, 'WHICH GOAL WAS THE BEST?', W / 2, 190, 150, L[18]['t'] + 0.1, t, WH)
    for i, (cands, lab) in enumerate(((['falling'], '1 · THE FALLING SHOT'), (['header'], '2 · THE HEADER'), (['volley'], '3 · THE VOLLEY'))):
        t0 = wt(c.TL, 18, cands); chip(d, lab, 560 + i * 720, 1120, t0, t, 1e9, size=52, anchor='m')
    scorebug(d, ov, t, c.E); goalcard(ov, d, t, c.E)
    if not (L[18]['t'] <= t) and not (L[21]['t'] - 0.3 <= t < L[3]['t'] - 0.3):
        for a, b, tx in c.CAPS:
            if a <= t < b:
                sz = 80 if len(tx) < 34 else 68
                d.text((W / 2 - 160, H - 110), tx.upper(), font=fB(sz), fill=WH, anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0)); break
    chrome(d); return ov
def frame(c, base, fi):
    t = fi / FPS; a = base
    j = max(i for i, s in enumerate(c.segst) if round(s * FPS) <= fi); lf = fi - round(c.segst[j] * FPS)
    if round(c.segst[j] * FPS) in c.flash and lf < 5: a = (a.astype(np.float32) * (0.4 + 0.12 * lf) + 255 * (0.6 - 0.12 * lf)).clip(0, 255).astype(np.uint8)
    tot = c.TL['total']
    if t > tot - 0.8: a = (a.astype(np.float32) * max(0.0, (tot - t) / 0.8)).astype(np.uint8)
    im = Image.fromarray(a).convert('RGBA'); im.alpha_composite(overlay(c, t)); return im.convert('RGB')
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
def audio():
    TL = json.load(open(f'{R}/timeline.json')); E = events(TL); sr = 48000; tot = TL['total']; n = int((tot + 1) * sr); vo = np.zeros(n, np.float32)
    for l in TL['lines']:
        w, s = sf.read(f"{VO}/h{l['id']:02d}.wav", dtype='float32'); w = w[int(l['a'] * s):int(l['b'] * s)]
        fl = int(0.03 * s); w[-fl:] *= np.linspace(1, 0, fl)
        i = int(l['t'] * sr); vo[i:i + len(w)] += w[:n - i]
    raw_ = subprocess.run(['ffmpeg', '-v', 'error', '-i', '/home/user/Filmler/_music/Heroic Age.mp3', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    mu = np.frombuffer(raw_, np.float32).copy()
    while len(mu) < n: mu = np.concatenate([mu, mu])
    mu = mu[:n]; env = np.convolve((np.abs(vo) > 0.01).astype(np.float32), np.ones(sr // 3) / (sr // 3), 'same'); duck = 1 - 0.62 * np.clip(env * 3, 0, 1)
    for g in E['goals'] + [(0.02,)]:
        i = int(g[0] * sr); Ln = int(0.6 * sr); tt = np.arange(Ln) / sr; vo[i:i + Ln] += ((np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 7)) * 0.5).astype(np.float32)[:n - i]
    fe = int(tot * sr); fade = np.ones(n, np.float32); fade[fe - int(1.5 * sr):fe] = np.linspace(1, 0, int(1.5 * sr)); fade[fe:] = 0
    mix = (vo + mu * 0.24 * duck) * fade; sf.write(f'{R}/mix.wav', np.stack([mix, mix], 1)[:fe], sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{R}/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', f'{R}/audio.wav'], check=True)
OUT = f'{R}/Mbappe Emirates Night - 16x9.mp4'
if __name__ == '__main__':
    cmd = sys.argv[1]; os.makedirs(f'{R}/seg', exist_ok=True)
    if cmd == 'timeline': timeline()
    elif cmd == 'seg':
        for j in sys.argv[2:]: build_seg(int(j))
    elif cmd == 'base':
        T = json.load(open(f'{R}/timeline.json')); open(f'{R}/segs.txt', 'w').write(''.join(f"file 'seg/{j:02d}.mp4'\n" for j in range(len(T['segs']))))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{R}/segs.txt', '-c', 'copy', f'{R}/base.mp4'], check=True); print('base ok')
    elif cmd == 'audio': audio()
    elif cmd in ('one', 'part'):
        c = Ctx(); nf = round(c.TL['total'] * FPS)
        if cmd == 'one': fis = [round(float(x) * FPS) for x in sys.argv[2:]]
        else: N, K = int(sys.argv[2]), int(sys.argv[3]); fis = list(range(nf * N // K, nf * (N + 1) // K))
        rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{fis[0] / FPS:.4f}', '-i', f'{R}/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        if cmd == 'one':
            rd.kill()
            for fi in fis:
                b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{fi / FPS:.4f}', '-i', f'{R}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
                frame(c, np.frombuffer(b, np.uint8).reshape(H, W, 3), fi).save(f'{R}/one_{fi / FPS:.2f}.jpg', quality=92)
            sys.exit()
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + ENC + ['-threads', '2', f'{R}/part{N}.mp4'], stdin=subprocess.PIPE)
        for fi in fis:
            b = rd.stdout.read(W * H * 3)
            if len(b) < W * H * 3: b = last
            last = b; p.stdin.write(frame(c, np.frombuffer(b, np.uint8).reshape(H, W, 3), fi).tobytes())
        rd.kill(); p.stdin.close(); p.wait(); print('part done', N)
    elif cmd == 'join':
        K = int(sys.argv[2]); open(f'{R}/parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(K)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{R}/parts.txt', '-i', f'{R}/audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', OUT], check=True); print('OK', OUT)
