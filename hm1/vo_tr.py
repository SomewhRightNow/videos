# Turkish dub lines (Chatterbox multilingual, calm broadcaster). Run with /home/user/.ttsvenv/bin/python
import os, json, torch, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TR = json.load(open('tr_lines.json'))
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(4); m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for i, (k, s) in enumerate(TR.items()):
    if os.path.exists(f'vo_tr/{k}.wav'): continue
    torch.manual_seed(int(os.environ.get("SEED", 700)) + i); w = m.generate(s, language_id='tr', exaggeration=0.45, cfg_weight=0.5, temperature=0.65).squeeze(0).numpy()
    sf.write(f'vo_tr/{k}.wav', w, m.sr); print(k, round(len(w) / m.sr, 1), flush=True)
