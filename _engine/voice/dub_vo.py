# dub_vo.py JOB.json : several workers share one queue (lock dirs), every line of every language, resumable.
# JOB = {"out": dir, "ref": wav, "slots": [sec per line], "langs": {"tr": lines.json, ...}}  -> out/<lang>/NN.wav + NN.json
import sys, os, json, re, time, difflib, subprocess, unicodedata; sys.path.insert(0, '/dev/shm/vox'); import vx, torch, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
J = json.load(open(sys.argv[1])); OUT = J['out']; SL = J['slots']; me = os.getpid()
STY = ['(A curious friend telling something unbelievable, lively natural conversational delivery)', '(A curious friend telling something unbelievable, lively, quick conversational pace, short pauses)', '(Fast-paced, energetic storyteller, quick delivery, almost no pauses)']
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) not in ('Mn',)); s = s.replace('ى', 'ي').replace('ة', 'ه').replace('ı', 'i'); return re.sub(r'[\d]+|[^\w\s]', ' ', s).split()
def score(t, h):
    a, b = norm(t), norm(h); A, B = ''.join(a), ''.join(b); r = lambda x, y: difflib.SequenceMatcher(None, x, y, autojunk=False).ratio()
    return max(r(a, b), r(A, B) - .02), r(A[:14], B[:14]), r(A[-14:], B[-14:])
Q = [(l, i) for l in J['langs'] for i in range(len(SL))]; L = {l: json.load(open(p)) for l, p in J['langs'].items()}
only = set(sys.argv[2:])                             # optional: lang:idx redo list -> NTRY new takes with other seeds, best one kept as <out>/<lang>/alt/NN_k.wav for review; SAY json {"lang:idx": spoken text} overrides the text
NT = int(os.environ.get('NTRY', '3')); SAY = json.loads(os.environ.get('SAY', '{}'))
if only: Q = [q for q in Q if f'{q[0]}:{q[1]}' in only]
m = None
for lg, i in Q:
    d = f'{OUT}/{lg}'; os.makedirs(f'{d}/lock', exist_ok=True); os.makedirs(f'{d}/alt', exist_ok=True); o = f'{d}/{i:02d}.wav'
    if os.path.exists(o) and not only: continue
    try: os.mkdir(f'{d}/lock/{"r" if only else ""}{i:02d}')
    except FileExistsError: continue
    if m is None: m = vx.load(); sr = m.tts_model.sample_rate; w = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
    text = L[lg][i]; text = text[-1] if isinstance(text, list) else text; best = None; sty = 0; T0 = time.time()
    say = SAY.get(f'{lg}:{i}', text)
    for k in range(NT if only else 4):
        torch.manual_seed((9000 if only else 500) + i * 7 + k * 101); a = np.asarray(m.generate(text=STY[sty] + say, reference_wav_path=J['ref'], cfg_value=2.0, inference_timesteps=10, retry_badcase=False, max_len=int(SL[i] * 6.25 * 1.7) + 12), dtype='float32').squeeze()
        e = np.convolve(np.abs(a), np.ones(480) / 480, 'same'); idx = np.where(e > .012 * max(1e-3, e.max() / .3))[0]; a = a[max(0, idx[0] - int(.04 * sr)):idx[-1] + int(.12 * sr)]
        a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype('float32'); S = list(w.transcribe(a16, language=lg, temperature=0.0, condition_on_previous_text=False, beam_size=3)[0]); h = ' '.join(s.text for s in S)
        r, hd, tl = score(text, h); sp = len(a) / sr / SL[i]; sc = r - .5 * max(0, sp - 1.10) - .25 * max(0, .62 - sp) - .3 * max(0, .5 - min(hd, tl)); good = r >= .90 and sp <= 1.13 and min(hd, tl) >= .45
        print(lg, i, 'try', k + 1, 'match', round(r, 2), 'head/tail', round(hd, 2), round(tl, 2), 'len/slot', round(sp, 2), 'sc', round(sc, 2), 't', round(time.time() - T0), flush=True)
        if only: lp = float(np.mean([x.avg_logprob for x in S])); sc += .4 * lp; sf.write(f'{d}/alt/{i:02d}_{k}.wav', a, sr); print('   lp', round(lp, 2), h.strip()[:170], flush=True)
        if best is None or sc > best[0]: best = (sc, a, h, sp, r)
        if good and not only: break
        if sp > 1.13: sty = min(2, sty + 1)
        if k == 2 and best[4] >= .86 and best[3] <= 1.2: break
    if only: o = f'{d}/alt/{i:02d}.wav'
    t = f'/dev/shm/vox/tmp/l_{me}.wav'; sf.write(t, best[1], sr); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', t, '-af', 'highpass=f=60', '-ar', '48000', '-ac', '1', f'{d}/t{i:02d}.wav'], check=True); os.replace(f'{d}/t{i:02d}.wav', o)
    json.dump({'score': round(best[0], 3), 'match': round(best[4], 3), 'len_slot': round(best[3], 2), 'heard': best[2]}, open(o[:-4] + '.json', 'w'), ensure_ascii=False)
print('WORKER_DONE', me, flush=True)
