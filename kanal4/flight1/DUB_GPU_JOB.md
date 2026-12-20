# GPU İŞİ: flight1dub — The Longest Flight v3 çok dilli dublaj (20.12, ÖNCELİKLİ, ~15-20 dk)
Kullanıcı 20.12: 'diğer dillerde sorunsuz seslendirmelere ihtiyacım var' -> PC ekran kartında üret.
Motor: Chatterbox Multilingual (Resemble AI, MIT) — `pip install chatterbox-tts faster-whisper soundfile`.
Ses referansı: in\dub\ref.wav = videonun kendi İngilizce anlatımından bir satır (VibeVoice en-Alice_woman, gerçek kişi değil) -> tüm dillerde aynı anlatıcı tınısı.

## Adımlar
1. `git -C C:\Filmler\ws fetch origin gpu-in-flight1dub` -> `git -C C:\Filmler\ws worktree add C:\Filmler\dub_flight1 origin/gpu-in-flight1dub`
2. Python ortamı: ComfyUI'yi BOZMA. Ayrı venv: `python -m venv C:\Filmler\dubenv` + AMD ROCm Windows torch (ComfyUI portable'daki torch 2.9.1+rocm7.2.1 ile aynı kaynak/sürüm; ComfyUI kurulum notlarına bak) + `pip install chatterbox-tts faster-whisper soundfile`.
   chatterbox-tts torch sürümünü değiştirmeye çalışırsa `--no-deps` ile kur, eksikleri tek tek ekle. `python -c "import torch;print(torch.cuda.is_available())"` True olmalı (ROCm'da da 'cuda' denir).
   GPU hiç çalışmazsa: DUR, bulut zaten CPU'da üretiyor; kullanıcıya söyle.
3. Çalıştır (ComfyUI kapalı olsun, RAM): `cd C:\Filmler\dub_flight1\dub` ->
   `set PYTHONUTF8=1` -> `C:\Filmler\dubenv\Scripts\python gen.py es pt de fr tr hi ar`
   Betik her satırı cümle cümle üretir, whisper ile kontrol eder (eşleşme >= 0.88, yoksa 4 tohum dener, en iyisini tutar).
   Çıktı: dub\<dil>\NN.wav (27 satır) + qc_NN.json. Kalan satırdan devam eder (var olan wav atlanır).
4. Konsolda skoru 0.80 altı satırları out\LOW.txt'ye yaz (dil, satır, skor, hyp). Süreleri out\times.txt.
5. Gönder: `git checkout --orphan gpu-flight1dub` (worktree içinde) -> sadece dub\es dub\pt dub\de dub\fr dub\tr dub\hi dub\ar + out\ -> commit -> `git push -f origin gpu-flight1dub`.
   HANDOFF.md: '## 20.12 GPU İŞİ HAZIR: gpu-flight1dub (<süre>)' -> workspace push. Worktree + dubenv önbelleği dışında out\'u sil. Kullanıcıya 'bitti' de.
Bulut: dalı çeker, satırları dub_slots.json zamanlarına yerleştirir, efekt+müzik ile karıştırır, -14 LUFS .m4a (213.48 sn) teslim eder.
Not: Endonezce Chatterbox'ta YOK (id atlanır).
