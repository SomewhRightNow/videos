# Pro narration v2 (user 03.12 'seslendirmeyi daha profesyonel yap'): per-sentence best-of-3 takes (whisper accuracy + pace),
# natural pauses between sentences, deeper/warmer broadcast chain. -> vo/<i>.wav
import os, re, sys, numpy as np, torch, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from vo import SCRIPT, EN
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(3); m = ChatterboxTTS.from_pretrained(device='cpu')
def trim(a): nz = np.where(np.abs(a) > 0.012)[0]; return a[max(0, nz[0] - 300): nz[-1] + 900] if len(nz) else a
def sents(t): return [x.strip() for x in re.findall(r'[^.?!]+(?:\.\.\.|[.?!])?', t) if x.strip(' .')]
os.makedirs('vo_pro2/takes', exist_ok=True)
if __name__ == '__main__':
    idx = [int(x) for x in sys.argv[1:]] or range(len(SCRIPT))
    for i in idx:
        for j, s in enumerate(sents(SCRIPT[i][1])):
            for a_, b_ in EN.items(): s = s.replace(a_, b_)
            for take in range(3):
                f = f'vo_pro2/takes/{i}_{j}_{take}.wav'
                if os.path.exists(f): continue
                torch.manual_seed(500 + i * 31 + j * 7 + take)
                sf.write(f, trim(m.generate(s, exaggeration=0.4, cfg_weight=0.35, temperature=0.55).squeeze(0).numpy()), m.sr)
        print('GEN', i, flush=True)
