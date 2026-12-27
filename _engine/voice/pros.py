# prosody liveliness: pitch spread (semitones), loudness spread, pause variety, whisper text
import sys, numpy as np, librosa, concurrent.futures as cf
def m(f):
    y, sr = librosa.load(f, sr=16000); f0, v, _ = librosa.pyin(y, fmin=65, fmax=350, sr=sr, frame_length=1024, hop_length=320); f0 = f0[~np.isnan(f0)]; st = 12 * np.log2(f0 / np.median(f0)); r = librosa.feature.rms(y=y, hop_length=160)[0]; db = 20 * np.log10(r + 1e-5); q = db < db.max() - 34; runs = []; n = 0
    for x in q:
        if x: n += 1
        else:
            if n > 12: runs.append(n / 100)
            n = 0
    return f"{f.split('/')[-1]:14s} F0 {np.median(f0):.0f}Hz pitch-sd {st.std():.2f}st range90 {np.percentile(st,95)-np.percentile(st,5):.1f}st loud-sd {db[~q].std():.1f}dB pauses {len(runs)} sd {np.std(runs) if runs else 0:.2f}s max {max(runs) if runs else 0:.2f}"
if __name__ == '__main__':
    with cf.ProcessPoolExecutor(2) as ex: [print(x) for x in ex.map(m, sys.argv[1:])]
