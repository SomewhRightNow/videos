# Narration (Chatterbox) per scene + word timing -> lines.json.  Run: /home/user/.ttsvenv/bin/python vo.py en ; python3 vo.py words
import os, sys, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = [
 ('s01', "December twenty twenty-two. The World Cup final. Three-three. The hundred and twenty-third minute."),
 ('s02', "Kolo Muani is clean through. Only the goalkeeper to beat."),
 ('s03', "He shoots..."),
 ('s04', "...and Emi Martinez throws out one leg. Saved."),
 ('s05', "Argentina win on penalties. Messi finally lifts the World Cup."),
 ('s06', "But what if that shot had gone in?"),
 ('s07', "France are world champions. Again. The first back-to-back winners since Brazil in nineteen sixty-two."),
 ('s08', "Mbappe has two World Cups. Before his twenty-fourth birthday."),
 ('s09', "And Messi? Thirty-five years old. Five World Cups. Still no trophy."),
 ('s10', "The greatest of all time... without the one trophy that matters most? The debate never ends."),
 ('s11', "In real life, he came back anyway. At thirty-nine, he reached another World Cup final."),
 ('s12', "One leg. One save. That's how close football came to a completely different history."),
 ('s13', "So tell me. Who would be the greatest of all time, if that shot had gone in?"),
]
EN = {'Muani': 'Mwahnee', 'Martinez': 'Marteenez', 'Mbappe': 'Embappay'}
if __name__ == '__main__' and sys.argv[1] == 'en':
    import torch, soundfile as sf
    from chatterbox.tts import ChatterboxTTS
    torch.set_num_threads(4); m = ChatterboxTTS.from_pretrained(device='cpu')
    for i, (k, s) in enumerate(SCRIPT):
        if os.path.exists(f'vo/{i}.wav'): continue
        for a, b in EN.items(): s = s.replace(a, b)
        torch.manual_seed(120 + i); w = m.generate(s, exaggeration=0.6, cfg_weight=0.45, temperature=0.7).squeeze(0).numpy()
        sf.write(f'vo/{i}.wav', w, m.sr); print(i, round(len(w) / m.sr, 2), flush=True)
elif __name__ == '__main__' and sys.argv[1] == 'words':
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); out = []; t = 0.3
    for i, (k, s) in enumerate(SCRIPT):
        a, sr = sf.read(f'vo/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 400): nz[-1] + 1200]; sf.write(f'vo/{i}t.wav', a, sr)
        dur = len(a) / sr; segs, _ = m.transcribe(resample_poly(a, 16000, sr).astype(np.float32), language='en', word_timestamps=True)
        heard = [w for sg in segs for w in sg.words]; mine = s.replace('...', ' ').split()
        words = [{'w': x, 's': h.start, 'e': h.end} for x, h in zip(mine, heard)] if len(heard) == len(mine) else [{'w': x, 's': dur * j / len(mine), 'e': dur * (j + 1) / len(mine)} for j, x in enumerate(mine)]
        gap = 0.05 if k in ('s03',) else 0.25
        out.append({'scene': k, 'text': s, 'heard': ' '.join(h.word.strip() for h in heard), 'file': f'vo/{i}t.wav', 'start': round(t, 3), 'dur': round(dur + gap, 3), 'words': words}); t += dur + gap
    json.dump(out, open('lines.json', 'w'), indent=1); print('total', round(t, 2))
