# Dub generator: Chatterbox Multilingual (MIT) with the English narrator's voice as prompt; per-sentence TTS, whisper QC, retry seeds.
# python gen.py <lang> [lang ...]   (HF_HOME=/dev/shm/hf)
import os, sys, re, json, difflib, unicodedata, numpy as np, soundfile as sf, torch
if os.path.isdir('/dev/shm'): os.environ.setdefault('HF_HOME', '/dev/shm/hf')
DEV = 'cuda' if torch.cuda.is_available() else 'cpu'
WROOT = '/dev/shm/whisper' if os.path.isdir('/dev/shm') else None
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
if DEV == 'cpu': torch.set_num_threads(4)
D = os.path.dirname(os.path.abspath(__file__)); REF = f'{D}/ref.wav'
m = ChatterboxMultilingualTTS.from_pretrained(device=DEV); print('device', DEV, flush=True); SR = m.sr
wm = WhisperModel('small', device='cpu', compute_type='int8', download_root=WROOT, cpu_threads=4)
def norm(s):
    s = unicodedata.normalize('NFKC', s.lower()); s = re.sub(r'[^\w\s]', ' ', s); return ' '.join(s.split())
def trim(a):
    nz = np.where(np.abs(a) > 0.008)[0]
    return a[max(0, nz[0] - 240): nz[-1] + 1200] if len(nz) else a
def sentences(t):
    parts = re.split(r'(?<=[.!?।؟])\s+', t.strip()); out = []
    for p in parts:
        if out and len(p) < 18: out[-1] += ' ' + p
        else: out.append(p)
    return out
for lang in sys.argv[1:]:
    lines = [l.strip() for l in open(f'{D}/lines_{lang}.txt', encoding='utf-8') if l.strip()]
    os.makedirs(f'{D}/{lang}', exist_ok=True); rep = {}
    for i, text in enumerate(lines):
        out = f'{D}/{lang}/{i:02d}.wav'
        if os.path.exists(out): continue
        best = None
        for seed in (7, 21, 42, 99):
            torch.manual_seed(seed); chunks = []
            for s in sentences(text):
                w = m.generate(s, language_id=lang, audio_prompt_path=REF, exaggeration=0.5, cfg_weight=0.5, temperature=0.7).squeeze(0).detach().cpu().numpy()
                chunks += [trim(w), np.zeros(int(0.16 * SR), np.float32)]
            a = np.concatenate(chunks[:-1]).astype(np.float32)
            a16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
            segs, _ = wm.transcribe(a16, language=lang, beam_size=3)
            hyp = ' '.join(x.text for x in segs)
            r = difflib.SequenceMatcher(None, norm(text), norm(hyp)).ratio()
            if best is None or r > best[0]: best = (r, a, hyp, seed)
            if r >= 0.88: break
        sf.write(out, best[1], SR); rep[i] = dict(score=round(best[0], 3), seed=best[3], dur=round(len(best[1]) / SR, 2), hyp=best[2])
        print(lang, i, rep[i]['score'], rep[i]['dur'], flush=True)
        json.dump(rep, open(f'{D}/{lang}/qc_{i:02d}.json', 'w'), ensure_ascii=False)
    print('DONE', lang, flush=True)
