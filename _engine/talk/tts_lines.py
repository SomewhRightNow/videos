# Chatterbox Turbo, karakter başına ses (referans wav ile klon). ttsvenv ile çalışır.
# python tts_lines.py jobs.json   -> jobs: [{"text","out","ref"(None=varsayılan ses),"seed","exaggeration"}]
import json, sys, os, torch, soundfile as sf
torch.set_num_threads(int(os.environ.get("TTS_THREADS", "4")))
from chatterbox.tts_turbo import ChatterboxTurboTTS
jobs = json.load(open(sys.argv[1]))
m = ChatterboxTurboTTS.from_pretrained(device="cpu")
cur = "__none__"
for j in jobs:
    ref = j.get("ref")
    if ref != cur:
        if ref:
            m.prepare_conditionals(ref, exaggeration=j.get("exaggeration", 0.5), norm_loudness=False)  # True -> float64 hatası
        cur = ref
    torch.manual_seed(int(j.get("seed", 11)))
    w = m.generate(j["text"], audio_prompt_path=None, exaggeration=j.get("exaggeration", 0.5)).squeeze(0).numpy()
    sf.write(j["out"], w, m.sr)
    print("tts", os.path.basename(j["out"]), round(len(w) / m.sr, 2), flush=True)
