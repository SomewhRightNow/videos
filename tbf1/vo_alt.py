import sys, json, os, torch, torchaudio
from chatterbox.tts_turbo import ChatterboxTurboTTS
D = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(os.path.join(D, 'vo', 'lines.json')))
os.makedirs(os.path.join(D, 'vo', 'alt'), exist_ok=True)
m = ChatterboxTurboTTS.from_pretrained(device="cpu")
for i in [1, 2, 8]:
    for s in [5, 9, 13]:
        torch.manual_seed(s * 100 + i); wav = m.generate(L[i])
        torchaudio.save(os.path.join(D, 'vo', 'alt', f'l{i:02d}_s{s}.wav'), wav, m.sr); print('ok', i, s, flush=True)
