# qwen_vo.py lines.json outdir speaker [chunk idx...] : 2-3 lines are read in ONE take (natural flow), then cut back into one wav per line
import sys, json, time, os, re, difflib; sys.path.insert(0, '/dev/shm/qw/pkgs')
import numpy as np, torch, soundfile as sf, librosa; torch.set_num_threads(int(os.environ.get('TH', '2')))
from qwen_tts import Qwen3TTSModel; from faster_whisper import WhisperModel
SRC, OUT, SPK = sys.argv[1:4]; ONLY = set(map(int, sys.argv[4:])); os.makedirs(OUT, exist_ok=True); D = json.load(open(SRC)); L = [x[1] for x in D]; S = [x[0] for x in D]
INS = os.environ.get('INS', 'A lively, natural storyteller talking to a friend. Fairly quick conversational pace, sentences flow into each other, only short pauses, real curiosity and a hint of amusement in the voice.')
C = []                                              # chunks: same section, up to ~60 words
for i, s in enumerate(L):
    if C and S[C[-1][0]] == S[i] and sum(len(L[k].split()) for k in C[-1]) + len(s.split()) <= int(os.environ.get('MAXW', '62')): C[-1].append(i)
    else: C.append([i])
ON = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TE = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n): return ON[n] if n < 20 else (TE[n // 10] + (' ' + ON[n % 10] if n % 10 else '')) if n < 100 else (ON[n // 100] + ' hundred' + (' ' + num(n % 100) if n % 100 else '')) if n < 1000 else (num(n // 1000) + ' thousand' + (' ' + num(n % 1000) if n % 1000 else '')) if n < 10 ** 6 else str(n)
US = (('metres', 'meters'), ('metre', 'meter'), ('colour', 'color'), ('ninth', 'nine'), (' and ', ' '))   # same word, two spellings: do not count as a reading mistake
def norm(s):
    s = ' ' + s.lower().replace('-', ' ').replace('’', "'") + ' '; s = re.sub(r'(?<=\d),(?=\d{3})', '', s); s = re.sub(r'(\d+)(?:st|nd|rd|th)\b', r'\1', s); s = re.sub(r'(\d)\.(\d)', r'\1 point \2', s); s = re.sub(r'\d+', lambda m: num(int(m[0])), s)
    for a, b in US: s = s.replace(a, b)
    return [w for w in re.findall(r"[a-z0-9']+", s) if w != 'and']
m = Qwen3TTSModel.from_pretrained('/dev/shm/qw/model', device_map='cpu', dtype=torch.bfloat16, attn_implementation='sdpa', low_cpu_mem_usage=True); w = WhisperModel('small.en', compute_type='int8', cpu_threads=int(os.environ.get('TH', '2'))); print('chunks', C, flush=True)
def cut(a, sr, ch):
    y = librosa.resample(a, orig_sr=sr, target_sr=16000); ws = [(norm(x.word), x.start, x.end) for s in w.transcribe(y, word_timestamps=True, beam_size=2)[0] for x in s.words]; hy = [(t, s, e) for ts, s, e in ws for t in ts]; ref = [(t, i) for i in ch for t in norm(L[i])]
    sm = difflib.SequenceMatcher(None, [r[0] for r in ref], [h[0] for h in hy], autojunk=False); mp = {b.a + k: b.b + k for b in sm.get_matching_blocks() for k in range(b.size)}; r = sm.ratio(); out = []; e0 = 0.; hop = 240; rms = np.array([np.sqrt(np.mean(a[k:k + hop] ** 2)) for k in range(0, len(a) - hop, hop)]); rms = np.convolve(rms, np.ones(5) / 5, 'same')
    for q, i in enumerate(ch[:-1]):
        la = max(k for k, x in enumerate(ref) if x[1] == i); hi = next((hy[mp[k]] for k in range(la + 1, len(ref)) if k in mp), None); lo = next((hy[mp[k]] for k in range(la, -1, -1) if k in mp), None)
        if not hi or not lo: return r * .5, None
        p0, p1 = int(max(0, (lo[1] + lo[2]) / 2) * sr / hop), int((hi[1] + .12) * sr / hop); p = p0 + int(np.argmin(rms[p0:max(p1, p0 + 2)])); out.append((e0, p * hop / sr)); e0 = p * hop / sr
    out.append((e0, len(a) / sr)); return r, out
def tight(x, sr, cap=.40):                          # shorten over-long pauses inside a line (cross-faded in the quiet part)
    h = int(.01 * sr); db = 20 * np.log10(np.array([np.sqrt(np.mean(x[k:k + h] ** 2)) for k in range(0, len(x) - h, h)]) + 1e-6); q = db < db.max() - 32; out = []; p = 0; k = 0
    while k < len(q):
        if q[k]:
            e = k
            while e < len(q) and q[e]: e += 1
            if (e - k) * .01 > cap and k > 0 and e < len(q):
                a = (k * h + int(cap * .5 * sr)); b = e * h - int(cap * .5 * sr); f = int(.02 * sr); seg = x[p:a].copy(); seg[-f:] = seg[-f:] * np.linspace(1, 0, f) + x[b - f:b] * np.linspace(0, 1, f); out.append(seg); p = b
            k = e
        else: k += 1
    out.append(x[p:]); return np.concatenate(out)
for n, ch in enumerate(C):
    if ONLY and n not in ONLY: continue
    if not ONLY and all(os.path.exists(f'{OUT}/{i:02d}.wav') for i in ch): continue
    txt = ' '.join(L[i] for i in ch); nw = len(txt.split()); best = None
    for k in range(int(os.environ.get('TRIES', '4'))):
        t = time.time(); torch.manual_seed(int(os.environ.get('SEED', '11')) + 100 * k + n); a, sr = m.generate_custom_voice(text=txt, language='English', speaker=SPK, instruct=INS, max_new_tokens=int(nw / 1.9 * 12.5) + 40); a = np.asarray(a[0], np.float32); d = len(a) / sr; r, sg = cut(a, sr, ch); wps = nw / d; y6 = librosa.resample(a, orig_sr=sr, target_sr=16000); f0 = librosa.yin(y6, fmin=70, fmax=300, sr=16000, frame_length=1024, hop_length=512); rm = librosa.feature.rms(y=y6, frame_length=1024, hop_length=512)[0][:len(f0)]; f0 = float(np.median(f0[rm > rm.max() * .15])); FT = float(os.environ.get('F0', '150')); sc = r - .6 * max(0, abs(np.log2(f0 / FT)) - .17) - .15 * max(0, 2.35 - wps) - .15 * max(0, wps - 3.7) - (1 if sg is None else 0); print(n, ch, 'match', round(r, 3), 'wps', round(wps, 2), 'f0', round(f0), 'try', k + 1, 'sec', round(time.time() - t), flush=True)
        if best is None or sc > best[0]: best = (sc, a, sr, sg)
        if sc > .92: break
    _, a, sr, sg = best; sg = sg or [(len(a) / sr * q / len(ch), len(a) / sr * (q + 1) / len(ch)) for q in range(len(ch))]
    for i, (s, e) in zip(ch, sg):
        x = a[int(s * sr):int(e * sr)]; _, tr = librosa.effects.trim(x, top_db=42, frame_length=1024, hop_length=128); x = x[max(0, tr[0] - int(.03 * sr)):min(len(x), tr[1] + int(.10 * sr))].copy(); x = tight(x, sr); f = int(.012 * sr); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); sf.write(f'{OUT}/{i:02d}.wav', librosa.resample(x, orig_sr=sr, target_sr=48000), 48000)
print('VO_DONE', flush=True)
