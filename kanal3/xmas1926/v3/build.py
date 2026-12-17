#!/usr/bin/env python3
"""Christmas 1926 v3 (user 17.12: 'sadece fotoğraf izlenmez; örnek kanalların sistemi'): recurring family in photoreal
period scenes (v3/img/sNN.jpg, one per narration line) + real Library of Congress photos only for real people/events.
Reuses the v2 engine (depth parallax, dissolves, serif type, film finish). Lines without a scene image yet fall back to
their v2 archive shot, so the film renders at any stage of the still queue.

  python3 build.py probe 3.0,40,120
  python3 build.py part <i> <n>          -> /dev/shm/x3/part_i.mp4
"""
import os, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
import importlib.util
_sp = importlib.util.spec_from_file_location('v2build', os.path.join(HERE, '..', 'v2', 'build.py'))
b2 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(b2)

b2.OUT = '/dev/shm/x3'; os.makedirs(b2.OUT, exist_ok=True)
IMG = os.path.join(HERE, 'img')
ARCH = {7, 10, 26, 27, 30, 31, 36, 37, 38}           # real people / events: archive only
_S = b2.S


def S(a, b, *args, **kw):
    d = _S(a, b, *args, **kw); d['a'], d['b'] = a, b; return d


b2.S = S


def has(i):
    return i not in ARCH and os.path.exists(f'{IMG}/s{i:02d}.jpg')


def grade_ai(img):
    """Period-film grade for the AI stills: a little softer, muted, warm blacks, lifted highlights roll-off."""
    f = img.astype(np.float32) / 255
    f = cv2.GaussianBlur(f, (0, 0), 0.7) * 0.6 + f * 0.4
    g = f.mean(axis=2, keepdims=True)
    f = g + (f - g) * 0.78                                         # desaturate
    f = f * np.array([0.93, 0.98, 1.04], np.float32)                # BGR: warm
    f = 0.03 + f * 0.94
    f = f / (1 + 0.18 * f)                                          # highlight roll-off
    return (f / f.max() * 255).clip(0, 255).astype(np.uint8)


_load = b2.load
def load(photo):
    if photo.startswith('AI:'):
        return grade_ai(cv2.imread(f"{IMG}/{photo[3:]}.jpg", cv2.IMREAD_COLOR))
    return _load(photo)
b2.load = load


_shots = b2.shots
def shots():
    out = []
    for s in _shots():
        a, b = s['a'], s['b']
        if a == 39:                                                 # montage: s05, s01, s12, P16
            idx = sum(1 for o in out if o.get('a') == 39)
            ai = ['s05', 's01', 's12', None][idx]
            if ai and os.path.exists(f'{IMG}/{ai}.jpg'):
                s = dict(s, photo='AI:' + ai, mode='cover', params=(0.5, 0.5, 1.0))
            out.append(s); continue
        lines = list(range(a, b + 1))
        if not any(has(i) for i in lines):
            out.append(s); continue
        if s['mode'] == 'card':                                    # keep the card, put the scene behind it
            s = dict(s, photo='AI:s%02d' % next(i for i in lines if has(i)))
            out.append(s); continue
        for i in lines:
            t0 = s['t0'] if i == a else b2.cut(i)
            t1 = s['t1'] if i == b else b2.cut(i + 1)
            txt = [x for x in s['texts'] if t0 - 0.3 <= x[3] < t1]
            if has(i):
                mv = ['dolly', 'truck', 'dolly', 'orbit', 'pull'][i % 5]
                out.append(dict(s, a=i, b=i, t0=t0, t1=t1, photo='AI:s%02d' % i, mode='cover',
                                params=(0.5, 0.5, 1.0), move=mv, amt=1.1, texts=txt))
            else:
                out.append(dict(s, a=i, b=i, t0=t0, t1=t1, texts=txt))
    return out


# captions written for v2's archive photos -> rewritten when the line shows a dramatized scene
SUB = {4: ('CHRISTMAS MORNING', 'A Vermont farmhouse, 1926'), 6: ('A SMALL LUXURY', 'One orange, all to yourself'),
       11: ('NO ELECTRICITY', 'Most farmhouses had no power lines yet'), 14: ('THE TOY DEPARTMENT', 'A shop window, December 1926'),
       21: ('CHRISTMAS DINNER', 'Christmas Day, 1926'), 29: ('BOOTLEG LIQUOR', 'December 1926'),
       34: ('THE RADIO', 'Listening in, 1926')}
CROP = {'s01': (0.30, 0.5, 0.56), 's41': (0.25, 0.45, 0.45)}                     # keep the tree, leave out the stranger at the right


def shots_v3():
    out = []
    for s in shots():
        if s['photo'].startswith('AI:'):
            k = s['photo'][3:]
            if k in CROP and s['mode'] == 'cover': s = dict(s, params=CROP[k])
            if s['a'] in SUB and s['mode'] != 'card':
                h, sub = SUB[s['a']]
                s = dict(s, texts=[(kd, h, sub, ti, to) if kd == 'lower' else (kd, a, b, ti, to) for kd, a, b, ti, to in s['texts']])
        out.append(s)
    # one honest note at the start: the family scenes are dramatized
    i2 = next(j for j, s in enumerate(out) if s['a'] == 2)
    out[i2] = dict(out[i2], texts=out[i2]['texts'] + [('lower', 'DRAMATIZED SCENES', 'Archival photographs: Library of Congress',
                                                          b2.L(2) + 0.3, b2.E(2) + 0.2)])
    return out


b2.shots = shots_v3

if __name__ == '__main__':
    b2.main()
