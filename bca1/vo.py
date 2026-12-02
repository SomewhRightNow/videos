import os, sys, torch, soundfile as sf
from chatterbox.tts import ChatterboxTTS
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L = ["Atletico Madrid have not won a league game at Camp Now in twenty years.",
     "The last time? February two thousand six. Fernando Torres scored twice.",
     "Tonight, it's first against second.",
     "Barcelona, thirty-nine points. Atletico, thirty-four.",
     "Win, and Barca go eight clear. Lose, and the gap is just two.",
     "So who wins tonight? Drop your score."]
torch.set_num_threads(4); m = ChatterboxTTS.from_pretrained(device='cpu')
for i, s in enumerate(L):
    torch.manual_seed(200 + i); w = m.generate(s, exaggeration=0.6, cfg_weight=0.45, temperature=0.7).squeeze(0).numpy(); sf.write(f'vo/{i}.wav', w, m.sr); print(i, flush=True)
