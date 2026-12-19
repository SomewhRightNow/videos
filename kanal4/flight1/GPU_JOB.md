# GPU İŞİ: flight1hd (19.12) — "The Longest Flight" PROFESYONEL SÜRÜM: (A) yeni insan gibi ses, (B) tüm durağan kareler hareketli klip
Önce ../../GPU_WORKER.md (kurulum/gönderim kuralları), sonra BU dosya. Kurgu, grafik ve son kontrol bulutta yapılır.
Kullanıcı 19.12: "Ses kesinlikle değişmeli, normal bir insan gibi olmalı. Fotoğraf değil hareketli şeyler olmalı. Başı merakla açılmalı."
Kullanıcıyla kısa Türkçe konuş. Ücretli servis yok, hesap/şifre isteme. ComfyUI ile sd.cpp'yi aynı anda çalıştırma (RAM).

## Girdi
- `git -C C:\Filmler\ws pull` -> `ws\kanal4\flight1\`: scenes.py (S = sahne metinleri, M = hareket prompt'u + kare sayısı, NEG), (lines.json girdi dalında, aşağıda).
- Başlangıç kareleri: `git fetch origin gpu-in-flight1` -> `git worktree add C:\Filmler\in_flight1 origin/gpu-in-flight1` -> img\a01.jpg ... (1280x720, hepsi kontrol edildi) + lines.json (27 anlatım satırı, sayılar yazıyla; 0-1 yeni kanca).

## A) SES — ÖNCE BU (kullanıcının 1 numaralı şikâyeti)
Amaç: belgesel anlatıcısı gibi doğal, sakin ama canlı, nefesli bir İngilizce erkek veya kadın sesi. Yapay zekâ olduğu belli olmamalı.
1. Aşağıdaki motorları SIRAYLA kurmayı dene. Bir motor 30 dakikada AMD'de (ROCm/ComfyUI python ya da ayrı venv) çalışmıyorsa ATLA ve out\voice\NOTES.txt'ye nedenini yaz:
   a) VibeVoice (Microsoft; ComfyUI düğümü: github.com/Enemyx-net/VibeVoice-ComfyUI; model 1.5B, sığarsa Large/7B Q8) — uzun anlatımda en doğal.
   b) IndexTTS2 (github.com/index-tts/index-tts) — duygu/vurgu kontrolü.
   c) Higgs Audio v2 (github.com/boson-ai/higgs-audio) — sadece 16 GB'a sığarsa.
   d) Chatterbox (tam model, turbo DEĞİL) GPU'da: exaggeration 0.5, cfg_weight 0.4 — karşılaştırma tabanı.
2. Ses referansı: SADECE motorun kendi deposundaki örnek/demo sesleri (ör. VibeVoice en-Carter_man, en-Frank_man, en-Alice_woman, en-Maya_woman; IndexTTS2 examples). Ünlü/gerçek bir kişinin sesini KOPYALAMA, internetten kişi sesi indirme.
3. Test satırları (lines.json'dan): 0 (kanca), 6, 15, 26 — her motor x 2 ses -> out\voice\<motor>__<ses>.wav (4 satır art arda, aralarında 0.4 sn sessizlik).
4. KULLANICIYA DİNLET (bilgisayarda çal, dosya adlarını sırayla söyle). Kullanıcı birini seçer. Seçim ve ayarlar -> out\voice\CHOICE.txt.
5. Seçilen ses ve ayarla lines.json'daki 27 satırın HEPSİNİ üret -> out\vo\00.wav ... 26.wav (her satır ayrı dosya, 24 kHz+ mono, başta/sonda sessizlik kırpılmış).
   Her satırı dinle ya da whisper ile kontrol et: kelime yutma, tekrar, yanlış vurgu varsa o satırı farklı tohumla yeniden üret. İsimler: "Singapore", "New York", "Qantas" (KWON-tus), "Sydney".
   Sayılar zaten yazıyla; olduğu gibi oku. Tempo doğal (çok hızlı değil); satır içi duraklamalar korunur.

## B) HAREKETLİ KLİPLER — Wan2.2 I2V-A14B + Lightning (ComfyUI)
- Kurulum yoksa: ..\..\kanal1_anim\boots\GPU_JOB.md bölüm 1 (~20 GB, bir kez) ve bölüm 2'deki graf (gpu_scripts\i2v14.py). Bu iş YATAY: width 1280, height 704 (sığmazsa 960x544 + ESRGAN), length = M[k][1] (81 = 5 sn).
- Önce 3 yeni başlangıç karesi: S['n01'], S['n02'], S['n03'] -> sd.cpp Z-Image Q8, 1280x720, 10 adım, tohum 21 ve 22 (2 aday), iyisini seç -> img\n0X.jpg. Yazı/logo yok, eller 5 parmak.
- Sıra (önemliden aza): a06 (VİDEONUN AÇILIŞI, en iyisi olmalı), a02, a16, a17, a07, n02, n03, a03, a13, n01, a05, a04, a08, a11, a01, a09.
- Pozitif prompt = "photorealistic cinematic footage, <M[k][0]>, smooth natural motion, consistent faces, each person appears once, stable", negatif = NEG (scenes.py).
- QC (her klip 4 kare TAM boy): yüz kayması, el/parmak erimesi, ikinci kişi belirmesi, yazı/logo, uçuşta açık iniş takımı, sahneye olmayan nesne girmesi -> tohumu 2 kez değiştir; yine bozuksa bozulmadan önceki kısmı kes ve QC.md'ye yaz. ARA KARE TAHMİNİ (RIFE/minterpolate) KULLANMA: ham 16 fps kalsın.
- Büyütme: kareler `realesrgan-ncnn-vulkan -n realesrgan-x4plus -s 2 -f jpg` (fotogerçekçi model, anime DEĞİL) -> out\clips\<k>\f_001.jpg ...; jpg q95.

## Teslim
Orphan dal `gpu-flight1hd`: out\voice (örnekler + CHOICE.txt + NOTES.txt), out\vo (27 satır), out\img (yeni n01-n03), out\clips, out\QC.md, out\times.txt (her adımın süresi).
İki parça halinde gönderebilirsin: ses biter bitmez `gpu-flight1hd` dalına out\voice + out\vo ile ilk push (bulut hemen sesi kurguya alır), klipler bitince ikinci push.
HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-flight1hd (<süre>, seçilen ses: <motor/ses>)' yaz, workspace push, out\ ve worktree'yi sil, kullanıcıya 'bitti' de.

## Bulut sonra (bilgi için)
Açılış = a06 kapı klibi + "THERE'S A ROOM ON THIS PLANE YOU'LL NEVER SEE" (0-3 sn); yazı kartları (uyku planı, yemek kuralı, rekor, kapanış) hareketli görüntü ÜSTÜNE grafik olur; dünya haritası 2. dakikadan önce en fazla 1 kez; otomatik hareket denetimi (durağan saniye < %5); yeni ses + vo_mix whisper kontrolü; check.py.
