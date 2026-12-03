# Narration EN + TR (Chatterbox, calm broadcast). Run: /home/user/.ttsvenv/bin/python vo.py en|tr ; python3 vo.py words
import os, sys, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = [
 ('s01', "For almost twenty years, football had two kings. And they never once played on the same team.",
         "Neredeyse yirmi yıl boyunca futbolun iki kralı vardı. Ve bir kez bile aynı takımda oynamadılar."),
 ('s02', "They met more than thirty times. Clasico after Clasico. Always on opposite sides.",
         "Otuzdan fazla kez karşılaştılar. El Clasico üstüne El Clasico. Hep karşı taraflarda."),
 ('s03', "Between them? Thirteen Ballon d'Ors.",
         "İkisinin toplamı? On üç Altın Top."),
 ('s04', "But what if, one day, they wore the same shirt?",
         "Peki ya bir gün aynı formayı giyselerdi?"),
 ('s05', "Same tunnel. Same team. Same dressing room.",
         "Aynı tünel. Aynı takım. Aynı soyunma odası."),
 ('s06', "First free kick of the season. One ball. Two legends. Who takes it?",
         "Sezonun ilk serbest vuruşu. Tek top. İki efsane. Kim kullanacak?"),
 ('s07', "Messi smiles... and curls it into the top corner.",
         "Messi gülümsüyor... ve topu doksana asıyor."),
 ('s08', "Ten minutes later, Messi slides the pass, and Ronaldo rises above everyone.",
         "On dakika sonra Messi pası çıkarıyor, Ronaldo herkesten yükseğe çıkıyor."),
 ('s09', "One goal each. One celebration.",
         "Birer gol. Tek bir sevinç."),
 ('s10', "Every league. Every cup. Every season. Who could stop them?",
         "Her lig. Her kupa. Her sezon. Onları kim durdurabilirdi?"),
 ('s11', "And the greatest debate in football? Over. Nobody left to argue with.",
         "Ve futbolun en büyük tartışması? Biterdi. Tartışacak kimse kalmazdı."),
 ('s12', "But here's the thing. It might actually happen.",
         "Ama işin ilginç yanı şu. Bu gerçekten olabilir."),
 ('s13', "On December the twentieth, Carlos Tevez says goodbye at La Bombonera. And Messi has reportedly said yes.",
         "Yirmi Aralık'ta Carlos Tevez, La Bombonera'da futbola veda ediyor. Ve Messi'nin davete evet dediği bildiriliyor."),
 ('s14', "Ronaldo? He told Tevez he'll try to be there, if Al-Nassr give him permission.",
         "Peki Ronaldo? Tevez'e, Al-Nassr izin verirse orada olmaya çalışacağını söyledi."),
 ('s15', "Twenty years of rivalry. Maybe one afternoon together.",
         "Yirmi yıllık rekabet. Belki de birlikte geçecek tek bir öğleden sonra."),
 ('s16', "So tell me. If they finally share a pitch, who takes the first free kick?",
         "Söyle bakalım. Sonunda aynı sahaya çıkarlarsa, ilk serbest vuruşu kim kullanır?"),
]
EN = {'Tevez': 'Tevvez', 'Clasico': 'Klasico', "Ballon d'Ors": 'Ballon Doors', 'Bombonera': 'Bombonairah', 'Al-Nassr': 'Al Nasser'}
TRF = {'Tevez': 'Tevez', 'Clasico': 'Klasiko', 'Messi': 'Mesi'}
if __name__ == '__main__' and sys.argv[1] in ('en', 'tr'):
    import torch, soundfile as sf
    torch.set_num_threads(4); tr = sys.argv[1] == 'tr'; d = 'vo_tr' if tr else 'vo'
    if tr:
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS; m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    else:
        from chatterbox.tts import ChatterboxTTS; m = ChatterboxTTS.from_pretrained(device='cpu')
    for i, (k, en, trs) in enumerate(SCRIPT):
        if os.path.exists(f'{d}/{i}.wav'): continue
        s = trs if tr else en
        for a, b in (TRF if tr else EN).items(): s = s.replace(a, b)
        torch.manual_seed(240 + i + (77 if tr and i in (5, 13) else 0))
        kw = dict(exaggeration=0.45, cfg_weight=0.5, temperature=0.65)
        w = (m.generate(s, language_id='tr', **kw) if tr else m.generate(s, **kw)).squeeze(0).numpy()
        sf.write(f'{d}/{i}.wav', w, m.sr); print(d, i, round(len(w) / m.sr, 2), flush=True)
elif __name__ == '__main__' and sys.argv[1] == 'words':
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); out = []; t = 0.3
    for i, (k, s, _) in enumerate(SCRIPT):
        a, sr = sf.read(f'vo/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 400): nz[-1] + 1200]; sf.write(f'vo/{i}t.wav', a, sr)
        dur = len(a) / sr; segs, _ = m.transcribe(resample_poly(a, 16000, sr).astype(np.float32), language='en', word_timestamps=True)
        heard = [w for sg in segs for w in sg.words]; mine = s.replace('...', ' ').split()
        words = [{'w': x, 's': h.start, 'e': h.end} for x, h in zip(mine, heard)] if len(heard) == len(mine) else [{'w': x, 's': dur * j / len(mine), 'e': dur * (j + 1) / len(mine)} for j, x in enumerate(mine)]
        out.append({'scene': k, 'text': s, 'heard': ' '.join(h.word.strip() for h in heard), 'file': f'vo/{i}t.wav', 'start': round(t, 3), 'dur': round(dur + 0.25, 3), 'words': words}); t += dur + 0.25
    json.dump(out, open('lines.json', 'w'), indent=1); print('total', round(t, 2))
