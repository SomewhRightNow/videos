# Narration EN (Chatterbox) + TR dub (Chatterbox multilingual) per line, then word timing (faster-whisper) -> lines.json
# Run: /home/user/.ttsvenv/bin/python vo.py en | tr   then   python3 vo.py words
import os, sys, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = [
 ('s01', "Barcelona, two thousand seven. A twenty-year-old footballer kneels beside a tiny plastic bathtub.",
         "Barselona, iki bin yedi. Yirmi yaşında bir futbolcu, minicik plastik bir küvetin yanına diz çöküyor."),
 ('s02', "Inside it, a baby. Just a few months old.", "İçinde bir bebek var. Daha birkaç aylık."),
 ('s03', "A photographer lifts his camera. Click.", "Bir fotoğrafçı makinesini kaldırıyor. Klik."),
 ('s04', "Nobody in that room knew it. But nineteen years later, this photo would come back... on the biggest night in football.",
         "O odadaki kimse bilmiyordu. Ama on dokuz yıl sonra bu fotoğraf geri dönecekti... futbolun en büyük gecesinde."),
 ('s05', "The young footballer was Lionel Messi. Barcelona's rising star.", "O genç futbolcu Lionel Messi'ydi. Barselona'nın yükselen yıldızı."),
 ('s06', "Every year, a Spanish newspaper and UNICEF made a charity calendar. Barcelona players posed with local families.",
         "Her yıl bir İspanyol gazetesi ve UNICEF bir yardım takvimi hazırlıyordu. Barselonalı futbolcular yerel ailelerle poz veriyordu."),
 ('s07', "Families entered a raffle. One young family won.", "Aileler çekilişe katıldı. Genç bir aile kazandı."),
 ('s08', "The photos were taken in the visitors' dressing room at Camp Nou.", "Fotoğraflar Camp Nou'nun deplasman soyunma odasında çekildi."),
 ('s09', "Messi held the baby. He helped bathe him. Then the calendar came out... and everyone forgot about it.",
         "Messi bebeği kucağına aldı. Yıkanmasına yardım etti. Sonra takvim çıktı... ve herkes unuttu."),
 ('s10', "The baby grew up in Rocafonda, a working-class neighbourhood in Mataró.", "Bebek, Mataro'nun işçi mahallesi Rokafonda'da büyüdü."),
 ('s11', "And he could play. Oh, he could play.", "Ve oynayabiliyordu. Hem de nasıl oynuyordu."),
 ('s12', "Barcelona's academy, La Masia, took him in. The same academy that made Messi.", "Barselona'nın altyapısı La Masia onu aldı. Messi'yi yetiştiren aynı akademi."),
 ('s13', "At fifteen, he made his first-team debut.", "On beş yaşında A takımda ilk maçına çıktı."),
 ('s14', "His name? Lamine Yamal.", "Adı mı? Lamine Yamal."),
 ('s15', "In the summer of twenty twenty-four, his father found the old photos.", "İki bin yirmi dört yazında babası eski fotoğrafları buldu."),
 ('s16', "He posted them online. The caption called it the beginning of two legends.", "İnternette paylaştı. Altına iki efsanenin başlangıcı yazdı."),
 ('s17', "The internet went crazy. And days later, something even stranger happened.", "İnternet çıldırdı. Ve birkaç gün sonra çok daha garip bir şey oldu."),
 ('s18', "On the same Sunday night, Yamal won the Euros with Spain. And Messi won the Copa América with Argentina.",
         "Aynı pazar gecesi Yamal, İspanya ile Avrupa şampiyonu oldu. Messi de Arjantin ile Kopa Amerika'yı kazandı."),
 ('s19', "Two champions. One bathtub.", "İki şampiyon. Tek küvet."),
 ('s20', "Then Barcelona handed Yamal a very special shirt. Number ten. Messi's old number.", "Sonra Barselona, Yamal'a çok özel bir forma verdi. On numara. Messi'nin eski numarası."),
 ('s21', "And everyone started asking the same question. What happens if they meet in a World Cup final?",
         "Ve herkes aynı soruyu sormaya başladı. Bir Dünya Kupası finalinde karşılaşırlarsa ne olur?"),
 ('s22', "July nineteenth, twenty twenty-six. New Jersey. The World Cup final. Spain against Argentina.",
         "On dokuz temmuz, iki bin yirmi altı. New Jersey. Dünya Kupası finali. İspanya, Arjantin'e karşı."),
 ('s23', "Messi, thirty-nine. Yamal, nineteen. The man... and the baby he once bathed.", "Messi otuz dokuz. Yamal on dokuz. Adam... ve bir zamanlar yıkadığı bebek."),
 ('s24', "Ninety minutes. Nothing. Then Argentina go down to ten men.", "Doksan dakika. Gol yok. Sonra Arjantin on kişi kalıyor."),
 ('s25', "Extra time. The hundred and sixth minute. Ferran Torres...", "Uzatmalar. Yüz altıncı dakika. Ferran Torres..."),
 ('s26', "...scores! Spain, one. Argentina, nil.", "...gol! İspanya bir, Arjantin sıfır."),
 ('s27', "Spain are world champions. And the baby from the bathtub lifts the World Cup.", "İspanya dünya şampiyonu. Ve küvetteki bebek Dünya Kupası'nı havaya kaldırıyor."),
 ('s28', "Messi scored eight goals at this World Cup. It wasn't enough.", "Messi bu Dünya Kupası'nda sekiz gol attı. Yetmedi."),
 ('s29', "Nineteen years ago, he held that baby in his arms. Tonight, that baby took the world from him.",
         "On dokuz yıl önce o bebeği kucağında tuttu. Bu gece o bebek dünyayı elinden aldı."),
 ('s30', "So tell me. Was that photo just a coincidence... or really the beginning of two legends?",
         "Söyle bakalım. O fotoğraf sadece bir tesadüf müydü... yoksa gerçekten iki efsanenin başlangıcı mı?"),
]
EN = {'Mataró': 'Mataro', 'Camp Nou': 'Camp Now', 'La Masia': 'La Massia', 'Lamine': 'Lameen', 'Yamal': 'Yamal'}
if __name__ == '__main__' and sys.argv[1] in ('en', 'tr'):
    import torch, soundfile as sf
    torch.set_num_threads(4); lang = sys.argv[1]; od = 'vo' if lang == 'en' else 'vo_tr'
    if lang == 'en':
        from chatterbox.tts import ChatterboxTTS; m = ChatterboxTTS.from_pretrained(device='cpu')
    else:
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS; m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    for i, (k, en, tr) in enumerate(SCRIPT):
        if os.path.exists(f'{od}/{i}.wav'): continue
        torch.manual_seed(80 + i)
        if lang == 'en':
            s = en
            for a, b in EN.items(): s = s.replace(a, b)
            w = m.generate(s, exaggeration=0.55, cfg_weight=0.45, temperature=0.7)
        else: w = m.generate(tr, language_id='tr', exaggeration=0.5, cfg_weight=0.5, temperature=0.7)
        w = w.squeeze(0).numpy(); sf.write(f'{od}/{i}.wav', w, m.sr); print(lang, i, round(len(w) / m.sr, 2), flush=True)
elif __name__ == '__main__' and sys.argv[1] == 'words':
    import numpy as np, soundfile as sf
    from scipy.signal import resample_poly
    from faster_whisper import WhisperModel
    m = WhisperModel('tiny', device='cpu', compute_type='int8'); out = []; t = 0.4
    for i, (k, s, _) in enumerate(SCRIPT):
        a, sr = sf.read(f'vo/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 400): nz[-1] + 1200]; sf.write(f'vo/{i}t.wav', a, sr)
        dur = len(a) / sr; segs, _ = m.transcribe(resample_poly(a, 16000, sr).astype(np.float32), language='en', word_timestamps=True)
        heard = [w for sg in segs for w in sg.words]; mine = s.replace('...', ' ').split()
        words = [{'w': x, 's': h.start, 'e': h.end} for x, h in zip(mine, heard)] if len(heard) == len(mine) else [{'w': x, 's': dur * j / len(mine), 'e': dur * (j + 1) / len(mine)} for j, x in enumerate(mine)]
        gap = 0.05 if k == 's25' else 0.35
        out.append({'scene': k, 'text': s, 'heard': ' '.join(h.word.strip() for h in heard), 'file': f'vo/{i}t.wav', 'start': round(t, 3), 'dur': round(dur + gap, 3), 'words': words}); t += dur + gap
    json.dump(out, open('lines.json', 'w'), indent=1); print('total', round(t, 2))
