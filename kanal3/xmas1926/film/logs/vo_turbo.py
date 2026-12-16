# Chatterbox per-line VO -> audio/lines/segNN.wav (48k mono) + audio/segments.json
import json, os, sys, subprocess, torch, soundfile as sf
torch.set_num_threads(4)
from chatterbox.tts_turbo import ChatterboxTurboTTS
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{P}/script.json'))
only = set(int(x) for x in sys.argv[1:])
m = ChatterboxTurboTTS.from_pretrained(device='cpu')
segs = []
for t in d['takes']:
    for i, l in enumerate(t['lines']):
        last = i == len(t['lines']) - 1
        segs.append({"id": l['id'], "scene": t['take'], "caption": l['text'], "vo": l['spoken'], "gap_after": l.get("gap_after", 0.9 if last else 0.38)})
        out = f"{P}/audio/lines/seg{l['id']:02d}.wav"
        if (only and l['id'] not in only) or (not only and os.path.exists(f"{P}/vo_raw_turbo/{l['id']:02d}.wav")): continue
        torch.manual_seed(11 + l['id'] * 7 + (int(os.environ.get("SEEDOFF", 1000)) if only else 0))
        w = m.generate(l["spoken"]).squeeze(0).numpy()
        raw = f"{P}/vo_raw_turbo/{l['id']:02d}.wav"; sf.write(raw, w, m.sr)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-ar', '48000', '-ac', '1', out], check=True)
        print(l['id'], round(len(w) / m.sr, 1), flush=True)
json.dump({"segments": segs}, open(f'{P}/audio/segments.json', 'w'), indent=1)
print('done')
