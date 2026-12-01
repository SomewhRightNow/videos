# Narration (Chatterbox, realistic) per line + word timestamps (faster-whisper) -> lines.json for film.py.
# Run: /home/user/.ttsvenv/bin/python vo.py   then   python3 vo.py words
import os, sys, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = [('s1', "In two thousand seven, a twenty-year-old Messi gave a baby a bath."),
          ('s2', "It was for a charity calendar. The baby's family had won a raffle."),
          ('s3', "Nineteen years later, that baby is Lamine Yamal."),
          ('s4', "And the stage is the World Cup final. Spain, against Argentina."),
          ('s5', "Extra time. Ferran Torres scores. One-nil."),
          ('s6', "The baby Messi once bathed just beat him in a World Cup final. Who saw that coming?")]
if len(sys.argv) == 1:
    import torch, soundfile as sf
    from chatterbox.tts import ChatterboxTTS
    torch.set_num_threads(4); os.makedirs('vo', exist_ok=True); m = ChatterboxTTS.from_pretrained(device='cpu')
    for i, (k, s) in enumerate(SCRIPT):
        if os.path.exists(f'vo/{i}.wav'): continue
        torch.manual_seed(80 + i); w = m.generate(s.replace('Vitória', 'Vitoria'), exaggeration=0.65, cfg_weight=0.4, temperature=0.75).squeeze(0).numpy()
        sf.write(f'vo/{i}.wav', w, m.sr); print(i, round(len(w) / m.sr, 2), flush=True)
else:
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    from faster_whisper import WhisperModel
    m = WhisperModel('tiny', device='cpu', compute_type='int8'); out = []; t = 0.3
    for i, (k, s) in enumerate(SCRIPT):
        a, sr = sf.read(f'vo/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 400): nz[-1] + 1200]; sf.write(f'vo/{i}t.wav', a, sr)
        dur = len(a) / sr; a16 = resample_poly(a, 16000, sr).astype(np.float32)
        segs, _ = m.transcribe(a16, language='en', word_timestamps=True)
        heard = [w for sg in segs for w in sg.words]
        # caption words come from OUR script text (correct spelling), timed by whisper words (same count -> 1:1, else spread evenly)
        mine = s.replace('...', '').split()
        if len(heard) == len(mine): words = [{'w': x, 's': h.start, 'e': h.end} for x, h in zip(mine, heard)]
        else: words = [{'w': x, 's': dur * j / len(mine), 'e': dur * (j + 1) / len(mine)} for j, x in enumerate(mine)]
        gap = 0.25 if k not in ('s6',) else 0.05
        out.append({'scene': k, 'text': s, 'file': f'vo/{i}t.wav', 'start': round(t, 3), 'dur': round(dur + gap, 3), 'words': words}); t += dur + gap
    json.dump(out, open('lines.json', 'w'), indent=1); print('total', round(t, 2))
