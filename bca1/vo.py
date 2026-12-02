import os, torch, soundfile as sf
from chatterbox.tts import ChatterboxTTS
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L = ["Barcelona against Atletico Madrid. First against second, at Camp Now, tonight.",
     "And there's one stat Diego Simeone just can't escape. Atletico have not won a league game here in twenty years.",
     "The last time was February two thousand and six. A twenty-one-year-old Fernando Torres scored twice.",
     "Last month in Madrid, Barca won again, two-one, with a Fermin Lopez double.",
     "Now they lead the table by five points. Win tonight, and it's eight. Lose, and the title race is wide open.",
     "Raphinha against Julian Alvarez. Flick against Simeone. Who takes it? Drop your score below."]
torch.set_num_threads(4); m = ChatterboxTTS.from_pretrained(device='cpu')
for i, s in enumerate(L):
    torch.manual_seed(300 + i); w = m.generate(s, exaggeration=0.45, cfg_weight=0.5, temperature=0.65).squeeze(0).numpy(); sf.write(f'vo/{i}.wav', w, m.sr); print(i, round(len(w) / m.sr, 1), flush=True)
