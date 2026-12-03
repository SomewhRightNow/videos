# Pro narration test: slower documentary delivery (low exaggeration, low cfg = calmer pacing) + broadcast chain (HPF, compressor, presence EQ).
import os, sys, torch, soundfile as sf, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from vo import SCRIPT, EN
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2); m = ChatterboxTTS.from_pretrained(device='cpu')
idx = [int(x) for x in sys.argv[1:]] or range(len(SCRIPT))
for i in idx:
    s = SCRIPT[i][1]
    for a, b in EN.items(): s = s.replace(a, b)
    torch.manual_seed(240 + i + (7 if i == 6 else 0)); w = m.generate(s, exaggeration=0.35, cfg_weight=0.3, temperature=0.6).squeeze(0).numpy()
    sf.write(f'vo_pro/{i}_raw.wav', w, m.sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo_pro/{i}_raw.wav', '-af',
                    'highpass=f=75,equalizer=f=200:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=2,alimiter=limit=0.95',
                    f'vo_pro/{i}.wav'], check=True)
    print(i, round(len(w) / m.sr, 2), flush=True)
