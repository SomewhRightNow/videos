# Dub mix: GPU Chatterbox lines (dub_gpu/dub/<lang>/NN.wav) placed on the English timing (dub_slots.json),
# atempo <= 1.2 only when a line would collide with the next, then + build/fx3.wav + Long_Note_One via vo_mix.py, whisper check, -14 LUFS m4a.
# python3 mixdub.py es pt de fr tr hi
import os, sys, json, re, difflib, subprocess, unicodedata, numpy as np, soundfile as sf
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
T = '/home/user/Filmler/_engine/tools'; MUSIC = '/home/user/Filmler/_music/doc/Long_Note_One.mp3'
S = json.load(open('dub_slots.json')); start, END = S['start'], S['end']; SR = 48000; N = int(END * SR)
NAMES = dict(es='Espanol', pt='Portugues', de='Deutsch', fr='Francais', tr='Turkce', hi='Hindi', ar='Arabic')
os.makedirs('out/dub', exist_ok=True); os.makedirs('build/dub', exist_ok=True)
def load(p):
    a, r = sf.read(p, dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
    return np.interp(np.arange(0, len(a), r / SR), np.arange(len(a)), a).astype(np.float32)
def tempo(a, f):
    sf.write('/dev/shm/_t.wav', a, SR)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/dev/shm/_t.wav', '-af', f'atempo={f:.4f}', '/dev/shm/_t2.wav'], check=True)
    return sf.read('/dev/shm/_t2.wav', dtype='float32')[0]
def norm(s): s = unicodedata.normalize('NFKC', s.lower()); s = re.sub(r'[^\w\s]', ' ', s); return s.split()
WM = None
def heard(p, lang):
    global WM
    if WM is None:
        from faster_whisper import WhisperModel
        WM = WhisperModel('small', device='cpu', compute_type='int8', download_root='/dev/shm/whisper', cpu_threads=8)
    a, r = sf.read(p, dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
    a = np.interp(np.arange(0, len(a), r / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = WM.transcribe(a, language=lang, beam_size=3); return ' '.join(x.text for x in segs)
for lang in sys.argv[1:]:
    vo = np.zeros(N, np.float32); pend = 0.0; rep = []
    n = len(start)
    for i in range(n):
        a = load(f'dub_gpu/dub/{lang}/{i:02d}.wav')
        st = max(start[i], pend + 0.12)
        limit = (start[i + 1] - 0.15) if i + 1 < n else END - 1.2
        f = 1.0
        if st + len(a) / SR > limit:
            f = min(1.2, (len(a) / SR) / max(0.5, limit - st))
            if f > 1.01: a = tempo(a, f)
        k = int(st * SR); m = min(len(a), N - k); vo[k:k + m] += a[:m]
        pend = st + len(a) / SR
        rep.append(dict(i=i, shift=round(st - start[i], 2), tempo=round(f, 3), over=round(max(0, pend - limit), 2)))
    sf.write(f'build/dub/vo_{lang}.wav', vo, SR)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'build/dub/vo_{lang}.wav', '-i', 'build/fx3.wav', '-filter_complex', 'amix=inputs=2:normalize=0', f'build/dub/vofx_{lang}.wav'], check=True)
    subprocess.run(['python3', f'{T}/vo_mix.py', '--vo', f'build/dub/vofx_{lang}.wav', '--music', MUSIC, '--dur', f'{END:.3f}', '--out', f'build/dub/mix_{lang}.wav', '--no-check', '--gap', '15'], check=True, capture_output=True)
    out = f'out/dub/The_Longest_Flight_{lang}_{NAMES[lang]}.m4a'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'build/dub/mix_{lang}.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-t', f'{END:.3f}', out], check=True)
    r = difflib.SequenceMatcher(None, norm(heard(f'build/dub/vo_{lang}.wav', lang)), norm(heard(f'build/dub/mix_{lang}.wav', lang))).ratio()
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
    lu = subprocess.run(['ffmpeg', '-i', out, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Integrated loudness:')[-1].split('LUFS')[0].split()[-1]
    tem = [x for x in rep if x['tempo'] > 1.01]; ov = [x for x in rep if x['over'] > 0]
    print(f"{lang} dur={dur:.2f} lufs={lu} whisper_match={r:.3f} tempo_lines={[(x['i'], x['tempo']) for x in tem]} overruns={[(x['i'], x['over']) for x in ov]}", flush=True)
    json.dump(rep, open(f'build/dub/rep_{lang}.json', 'w'))
