import sys, json, os, torch, torchaudio
from chatterbox.tts_turbo import ChatterboxTurboTTS
# Phonetic spellings for Turbo: Oleese = Olise, Cubarsee = Cubarsi.
LINES = [
    "Eight transfers that would break football. Number one is unthinkable.",
    "Number eight. Nico Paz, in Manchester United red.",
    "Seven. Neymar, in Inter Miami pink.",
    "Six. Julian Alvarez, in Barcelona blue and red.",
    "Five. Michael Oleese, in Paris.",
    "Four. Pau Cubarsee, at Anfield.",
    "Three. Erling Haaland, in Real Madrid white.",
    "Two. Vinicius Junior, in Manchester City blue.",
    "And number one. Lamine Yamaal. Barcelona's golden boy. In a PSG shirt.",
    "Which one would be the craziest? Tell me in the comments.",
]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
os.makedirs(out, exist_ok=True)
only = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else range(len(LINES))
seed = int(os.environ.get("SEED", "1"))
m = ChatterboxTurboTTS.from_pretrained(device="cpu")
for i in only:
    torch.manual_seed(seed + i)
    wav = m.generate(LINES[i])
    torchaudio.save(os.path.join(out, f"l{i:02d}.wav"), wav, m.sr)
    print("ok", i, flush=True)
json.dump(LINES, open(os.path.join(out, "lines.json"), "w"), indent=1)
