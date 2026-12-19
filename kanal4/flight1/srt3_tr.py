# Turkish SRT for v3: each translated line spans its English VO line; chunks timed by character share.
import json, film3 as F
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f'{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
TR = json.load(open('lines_tr.json')); assert len(TR) == len(F.L)
out = []; n = 1
for i, text in enumerate(TR):
    import re
    sents = [x for x in re.split(r'(?<=[.?!:;])\s+', text) if x]; chunks = []
    for se in sents:   # split long sentences into balanced pieces of <= 42 chars
        w = se.split(); k = max(1, -(-len(se) // 42))
        while k > 1 and len(w) >= k:
            tgt = len(se) / k; acc = ''; j = 0
            while j < len(w) - 1 and len((acc + ' ' + w[j]).strip()) < tgt: acc = (acc + ' ' + w[j]).strip(); j += 1
            j = max(j, 1); chunks.append(' '.join(w[:j])); w = w[j:]; se = ' '.join(w); k -= 1
        chunks.append(se)
    ww = F.WORDS.get(i, []); a0 = F.start[i] + (ww[0][1] if ww else 0); a1 = F.start[i] + (ww[-1][2] if ww else F.dur[i])
    tot = sum(len(c) for c in chunks); acc = 0
    for c in chunks:
        a = a0 + (a1 - a0) * acc / tot; acc += len(c); b = a0 + (a1 - a0) * acc / tot
        out.append(f'{n}\n{ts(a)} --> {ts(b)}\n{c}\n'); n += 1
open('out/The Longest Flight v3.tr.srt', 'w').write('\n'.join(out)); print('srt', n - 1)
