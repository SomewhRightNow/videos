# ANİMASYON PLATFORMU (kullanıcı 01.12: 'güzel bir platform kurmaya çalışıyoruz; gerçek animasyon, hareket, bozulma yok; GitHub'dan ne gerekiyorsa indir')
Tamamı açık kaynak, CPU (4 çekirdek), ücretsiz. Modeller /home/user/models (medya senkron edilmez).

## Hat (her bölüm/film)
1. SENARYO: doğrulanmış olaylar (2 kaynak), 3 perde, şimdiki zaman kısa cümleler, kanca + döngülü son. Shorts 20-35 sn / film 2-3 dk.
2. KARAKTER KARTI: FLUX.2 Klein 4B (Apache 2.0, referanslı düzenleme) -> her karakter için kart; sahneler kart referansıyla -> yüz/forma tutarlı. (/home/user/models/flux2, indiriliyor)
3. SAHNE GÖRSELİ: Z-Image Turbo Q4_K (sd-server ile bellekte; ~5 dk/sahne 480x832) — hareketli sahneler için ÖZEL başlangıç karesi (tam boy, önünde boş alan).
4. HAREKET: Wan2.2 TI2V 5B Q5_K_M + Turbo LoRA + taew2_2 (4 adım, 49 kare ~8 dk). Tek basit eylem prompt'u. Bozuk klip -> yeniden üret ya da o sahnede kamera hareketi.
5. NETLEŞTİRME: Real-ESRGAN realesr-animevideov3 (GitHub xinntao, BSD-3) /home/user/models/esrgan/upscale.py x4 -> 1440 genişlik; sonra ffmpeg minterpolate 30 fps.
6. SES: Chatterbox VO (gerçekçi) + whisper kelime zamanı + Kevin MacLeod müzik (incompetech şu an erişilemiyor: _music/ içindekiler) + ses efektleri (TODO: CC0 SFX paketi).
7. KURGU: story*/film.py (Ken Burns / klip, flaş, kelime kelime sarı altyazı, 'FOOTBALL STORIES #N' rozeti, imza, abone pill). Kapak: Zelva formülü (2-3 kelime dev başlık + yakın plan yüz).
## Ölçülen süreler
Z-Image sahne ~5 dk (sunucu) | Wan 3 sn klip ~8 dk | ESRGAN ~10 sn/kare (CPU, sunucu çalışırken) | Shorts 6 sahne + 2 klip ≈ 45-60 dk | film 2-3 dk ≈ 3-4 saat (arka planda).

## animate (GitHub cth9191/animate, MIT) — KURULDU 01.12 (~/.claude/skills/animate + _skills/animate senkron kopya)
- Kullanıcı: 'bizimki kaliteli olacak ama böyle değil' -> kod çizimi stiller (cut-paper, riso, pixel...) ANA GÖRÜNÜM OLARAK KULLANILMAZ.
- Kullanılacak parçalar: grammar/STORY.md + FORMATS.md (hikâye kuralları), craft.md, tools/review.mjs mantığı (yazı kesilme/çakışma, telefon arayüzü altı, LUFS), kit'in ses sentezi (SFX), şekil-dönüşüm geçişleri. Test: anim_test/history-of-ai export 7 dk (60 sn).

## claude-animated-shorts (GitHub mromidev, MIT) — GÖMÜLDÜ 01.12 (kullanıcı 'içine göm ilham al')
- Yer: _skills/claude-animated-shorts (senkron) + ~/.claude/skills/cartoon-3d-short (link). Remotion projesi: /home/user/remotion (node_modules, senkron yok; src/videos/bridge = örnek, scripts/stills.mjs CPU still).
- Ne: AI video YOK; three.js + Remotion ile kod çizimi renkli 3D dünya + 2D 'fasulye kafa' karakter kartları (yürüme döngüsü, göz kırpma, 14 ifade), mürekkep çizgisi, alan derinliği, kayan kamera, darbe sarsıntısı, sentez SFX + müzik, -14 LUFS. Avantaj: ASLA bozulma/morph yok, karakter %100 tutarlı, top/koşu/şut gibi hareket tam kontrol.
- Bizde çalıştı (GPU yok, SwiftShader 'swangle'): still 540x960 ink+lens+bloom 48 sn, efektsiz 21 sn. Remotion render chrome GPU süreci TEK çekirdek -> yavaş; sürekli render ölçümü yapılıyor.
- Senaryo formülü (STYLE_BIBLE, 20/20 video): 1) kanca = paradoks, ilk cümle, kurulum yok; 2) 1-2 satır ortam; 3) 3-6 tırmanış, kısa karakter repliği; 4) gizem sorusu; 5) 'You see,' -> asıl neden + günlük benzetme; 6) ironik kapanış, video son kelimede biter. 3.7 kelime/sn, duraksız tek ses.
- Kamera: zamanın %80'i tutuş (yavaş itme), hareketler ease-out patlama 8-10 kare, kesme neredeyse yok -> nesneyi takip ederek geçiş (top!), whip pan, 6-8 kare çapraz geçiş. Efektler 2D sprite: hız çizgisi, toz, parıltı, ışık huzmesi.

## İlham: X @fuckscales (12 Shorts'ta 8M izlenme 'faceless AI history' kanalı, Xishi hikâyesi 105 sn)
- Görünüm: Samurai-Jack tarzı köşeli karakterler, AŞIRI ifadeler (göz yaşı, ekşi surat), doygun kırmızı/sarı/mor, dramatik ışık; yakın plan yüz + geniş saray planı dönüşümlü.
- Senaryo: paradoks kanca ('ordu ile yenemediler, köylü kızla sevgiyle yıktılar'), ~35 kısa cümle, alıntı replikler ('Kill him now!' / 'He didn't.'), iğrenç-gerçek ayrıntı şaka, iki ihtimalli son, İSİM EN SONDA ('Her name was Xishi.') -> futbol: oyuncu adını sona sakla.
- Altyazı: küçük sarı kalın + siyah kontur, 2-3 kelime, alt-orta.
## İlham: X @Zarnab_with_Ai (Seedance 2.5, ÜCRETLİ -> kullanmayız)
- Pixar tarzı 3D, anlatımsız sıcak aile hikâyesi, ~1.9 sn kesme, aynı karakterler her sahnede. Bizde karşılığı: Z-Image '3D animated movie still, Pixar-like' + Wan (Wan 3D çizgi filmde 2D'den daha az bozuluyor -> test edilecek).
