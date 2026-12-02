# FOOTBALL STORIES / WHAT IF — hikâye ve çekim zanaatı (02.12, kullanıcının gönderdiği 5 referanstan derlendi)
Kaynaklar: github.com/Hyant4/Roblox-Blender-Animation-Skill (MIT? -> sadece yöntem; _skills/Roblox-Blender-Animation-Skill/.agents/skills/roblox-animation-skill/references/en/),
X @thecreativesys (retro karikatür kahramanlık hikâyesi, 85 sn), @fuji_ai_ (8M izlenmeli 'yüzsüz tarih' kanalı = Xishi videosu), @abs_crea8or + @JohnSmith5912 (Seedance/Pixar 3D aile ve mutfak kısaları — ÜCRETLİ araç, sadece prompt yapısı alındı).

## 1. Senaryo kontrol listesi (her bölüm yazıldıktan sonra, üretimden ÖNCE)
- Olayı 2-3 satırda özetle; özet karışıksa senaryo karışık.
- Her sahne bir öncekine 've sonra' ile değil 'bu yüzden / ama' ile bağlanır. 've sonra' zinciri = eksik neden.
- Her ana eylemin görünür bir nedeni var (kim neden şimdi?). Tesadüf kurtarış, kurulmamış bilgi yok.
- Tırmanış: her adım bir öncekinden daha zor/riskli/şaşırtıcı.
- Seyircinin soracağı 'neden şunu yapmadı?' sorusunu yanıtla.
- Son, açılış sorusuna döner; ilk kare ile son kare arasında ne değişti söylenebilir olmalı. Sonda yeni/ilgisiz bilgi yok.
- DÖNGÜ: son cümle/kare ilk kareye anlamlı bağlansın (Shorts tekrar izlenir).
- KAPAK KARESİ: ilk 1-2 sn kapak olarak çalışmalı: tek net görüntü + kısa okunur yazı + anında merak.
- İSİM SONA (8M kanal formülü): kahramanın adı mümkünse en sonda ('His name was ...').

## 2. Çekim/sahne planı (sahne listesi = görsel decupaj)
- Her anlatım cümlesinin ekranda GÖRÜNÜR bir olayı var: kim, neye, ne değişiyor. Anlatılanı gösterme -> göster ama tekrar etme.
- Sahne ~1-2 sn başlangıç; kes: eylem bitince, ortaya çıkışta, tepkide, mekân değişince.
- Plan çeşitliliği: geniş (coğrafya) -> orta -> yakın (tepki yüzü) -> insert (nesne: top, kupa, telefon). En az 5 farklı mekân/ışık.
- Kamera varsayılan sabit + yavaş itme; hareket sadece takip/ölçek/vurgu için. Düz kesme.
- Altyazı yeri kompozisyonla planlanır: yüz, forma numarası, skor tabelası altyazının altında kalmasın.
- Ses kapalı okunabilirlik: ekran yazısı + görüntü sesi olmadan da hikâyeyi anlatmalı.

## 3. Karakter tutarlılığı (Seedance prompt yapısından)
- Her bölümün başında 'CHARACTER CONSISTENCY' bloğu: her karakter için sabit tarif (yaş, saç, sakal, ten, forma rengi+numara, vücut tipi 'athletic, not fat'). AYNI metin her sahne prompt'una kelimesi kelimesine eklenir (scenes.py sabitleri).
- Dönem doğruluğu: yaş/sakal/dövme/forma yılı tarifte açık yazılır (2007 Messi: clean-shaven, no beard, no tattoos).
- Kupa/arma/numara adı açık yazılır (Copa América trophy ≠ World Cup trophy).

## 4. Görünüm seçenekleri
- style.txt (mevcut): pastel pembe-kobalt, risograf doku, karikatür.
- style_retro.txt (YENİ, @thecreativesys / 8M kanal görünümü): modern editoryal retro çizgi film, kalın kontur, güçlü dramatik ışık, uzun gölgeler, sıcak gün batımı turuncusu vs soğuk mavi-mor, abartılı yüz ifadeleri, doygun renk. Kahramanlık/dram hikâyelerinde dene.
- 3D Pixar görünümü (Seedance örnekleri) bizim araçlarla: Z-Image '3D animated feature film still, Pixar-like' + Wan (turbo YOK). Test edilmedi.
