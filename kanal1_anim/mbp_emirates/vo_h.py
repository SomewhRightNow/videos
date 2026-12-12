# Chatterbox Turbo per-line VO (user prefers Turbo, 09.12). Out: audio/lines/vNN.wav 48k mono. Args: ids to redo (SEEDOFF env).
import json, os, sys, subprocess, torch, soundfile as sf
torch.set_num_threads(4)
from chatterbox.tts_turbo import ChatterboxTurboTTS
P = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(f"{P}/{os.environ.get('VOJSON', 'vo_lines_h.json')}")); only = set(int(x) for x in sys.argv[1:])
m = ChatterboxTurboTTS.from_pretrained(device='cpu')
for l in L:
    if only and l['id'] not in only: continue
    torch.manual_seed(11 + l['id'] * 7 + int(os.environ.get('SEEDOFF', 0)))
    w = m.generate(l['spoken']).squeeze(0).numpy(); raw = f"/dev/shm/mbvoh/{l['id']:02d}.wav"; sf.write(raw, w, m.sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-ar', '48000', '-ac', '1', os.environ.get('VOOUT', '/dev/shm/mbvoh/out') + f"/h{l['id']:02d}.wav"], check=True)
    print(l['id'], round(len(w) / m.sr, 1), flush=True)
