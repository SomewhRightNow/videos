import json, glob, os, sys, numpy as np, soundfile as sf
D = 'C:/Filmler/dub_flight1/dub'; low = []; rows = []
for lang in sys.argv[1:]:
    lines = [l.strip() for l in open(f'{D}/lines_{lang}.txt', encoding='utf-8') if l.strip()]
    for i in range(len(lines)):
        w = f'{D}/{lang}/{i:02d}.wav'
        if not os.path.exists(w): low.append(f'{lang}\t{i:02d}\tMISSING'); continue
        q = json.load(open(f'{D}/{lang}/qc_{i:02d}.json', encoding='utf-8'))[str(i)]
        a, sr = sf.read(w); dur = len(a) / sr; cps = len(lines[i]) / dur
        peak = float(np.abs(a).max()); 
        # longest internal silence
        e = np.convolve(np.abs(a) > 0.01, np.ones(int(sr*0.05)), 'same') > 0
        gaps, run = [], 0
        for v in e[::int(sr*0.01)]:
            run = 0 if v else run + 1; gaps.append(run)
        gap = max(gaps) * 0.01
        flag = []
        if q['score'] < 0.80: flag.append('LOWSCORE')
        if peak >= 0.999: flag.append('CLIP')
        if gap > 1.2: flag.append(f'GAP{gap:.1f}s')
        if cps < 7 or cps > 25: flag.append(f'RATE{cps:.0f}cps')
        rows.append((lang, i, q['score'], round(dur, 2), round(cps, 1), flag))
        if flag: low.append(f"{lang}\t{i:02d}\t{q['score']}\t{','.join(flag)}\t{q['hyp'][:120]}")
for r in rows: print(*r)
open('C:/Filmler/dub_flight1/out/LOW.txt', 'w', encoding='utf-8').write('lang\tline\tscore\tflags\thyp\n' + '\n'.join(low) + '\n')
print('FLAGGED', len(low))
