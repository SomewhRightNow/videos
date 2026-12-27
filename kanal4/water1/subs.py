# 9 SRT files (line timings from film.py) -> out/srt/water1.<lang>.srt
import os, json, re
os.environ.pop('PREVIEW', None); import film as G; from tr import T
O = '/dev/shm/water1/out/srt'; os.makedirs(O, exist_ok=True); T = dict(T, en=[l[1] for l in G.L]); LOC = {'pt': 'pt-BR'}
def split(s, m=76):
    parts = [p for p in re.split(r'(?<=[.!?؟।:,،])\s+', s) if p]; out = []
    for p in parts:
        if out and len(out[-1]) + len(p) + 1 <= m: out[-1] += ' ' + p
        else: out.append(p)
    res = []
    for p in out:
        while len(p) > m + 14: k = p.rfind(' ', 0, m); res.append(p[:k]); p = p[k + 1:]
        res.append(p)
    return res
def f(t): m = round(t * 1000); return '%02d:%02d:%02d,%03d' % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000)   # whole milliseconds first: x.9996 s must carry into the next second
def wrap(s): 
    if len(s) <= 42: return s
    k = min((abs(i - len(s) / 2), i) for i, c in enumerate(s) if c == ' ')[1]; return s[:k] + '\n' + s[k + 1:]
for lg, LN in T.items():
    n = 1; o = ''
    for i, s in enumerate(LN):
        c = split(s); tot = sum(map(len, c)); t = G.start[i]; end = min(G.start[i] + G.dur[i] + .25, (G.start[i + 1] if i + 1 < G.N else G.END) - .02)
        for x in c: d = (end - G.start[i]) * len(x) / tot; o += f'{n}\n{f(t)} --> {f(t + d - .01)}\n{wrap(x)}\n\n'; n += 1; t += d
    open(f'{O}/water1.{LOC.get(lg, lg)}.srt', 'w').write(o); print(lg, n - 1, end=' ')
print()
