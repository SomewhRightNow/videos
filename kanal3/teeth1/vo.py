import os, sys, subprocess, torch, soundfile as sf
torch.set_num_threads(4)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import L
from chatterbox.tts_turbo import ChatterboxTurboTTS
m = ChatterboxTurboTTS.from_pretrained(device='cpu')
ids = [int(x) for x in sys.argv[1:]] or range(len(L)); off = int(os.environ.get('SEEDOFF', 0))
for i in ids:
    torch.manual_seed(11 + i * 7 + off)
    w = m.generate(L[i]).squeeze(0).numpy(); sf.write(f'vo/{i:02d}.wav', w, m.sr); print(i, round(len(w)/m.sr, 2), flush=True)
