# SRT for v3 from lines.json text + whisper word times (words.json) + film3 start times.
import json, re, film3 as F
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f'{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
out = []; n = 1
for i, (_, text) in enumerate(F.L):
    words = text.replace('J F K', 'JFK').split(); ww = F.WORDS.get(i, [])
    chunks = []; cur = []
    for w in words:
        cur.append(w)
        if len(' '.join(cur)) > 38 or w[-1] in '.?!': chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    tot = sum(len(c) for c in chunks); k = 0
    for c in chunks:   # time by word share, snapped to whisper times when counts match
        a = F.start[i] + F.dur[i] * k / tot; k += len(c); b = F.start[i] + F.dur[i] * k / tot
        if len(ww) == len(words): a = F.start[i] + ww[k - len(c)][1]; b = F.start[i] + ww[k - 1][2]
        out.append(f'{n}\n{ts(a)} --> {ts(b)}\n{" ".join(c)}\n'); n += 1
open('out/The Longest Flight v3.en.srt', 'w').write('\n'.join(out)); print('srt', n - 1)
