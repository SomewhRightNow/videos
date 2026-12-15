# FOOTBALL STORIES — animasyon hikâye serisi (sürüm notları + bölüm sayacı)
Kullanıcı 01.12: her video numaralı (#1, #2, #3...) ve seri sürekli gelişecek; eksik görülen şey GitHub'dan indirilip hızlandırılacak.

## Bölümler
| # | Konu | Tarih | Süre | Durum |
|---|------|-------|------|-------|
| 1 | Neymar 500. kariyer golü (serbest vuruş, Vitória 2-3 Santos) | 01.12 | 25 sn | hazır, yüklenmedi |
| 2 | Messi'nin yıkadığı bebek Yamal -> 2026 DK finali İspanya 1-0 Arjantin (Ferran Torres 106') | 01.12 | 22 sn | hazır, yüklenmedi; müzik Cut and Run |

## Sürümler (hat)
- v1 (01.12): Z-Image Turbo Q4_K sahneler (~10 dk/sahne, 9 sahne ~90 dk) + Chatterbox VO + whisper kelime zamanı + Ken Burns + kelime kelime sarı altyazı + 'FOOTBALL STORIES #N' rozeti + Kevin MacLeod. Kod: story1/ (scenes.py, style.txt, gen.sh, vo.py, film.py; EP=N ortam değişkeni rozet numarası).
- Sıradaki iyileştirmeler: (1) hız: --flash-attn + --cache-mode cache-dit testi; sd-server ile modeli bellekte tutma; (2) Wan2.2 Turbo ile seçili sahnelere küçük hareket (göz/saç/tribün) + kalite kontrolü; (3) ses efektleri (vuruş, tribün, whoosh); (4) karakter tutarlılığı için sabit HERO tarifi + seed.
- v1.1 (01.12): GERÇEK HAREKET işe yaradı: Wan2.2 TI2V Q5_K_M + Turbo LoRA + taew2_2, 480x832, 49 kare (3 sn), 4 adım ~8 dk. Başlangıç karesi hareket için ÖZEL kurulursa (yandan tam boy, önünde boş alan, tek eylem prompt'u) bozulma yok: story1/motion/run1.avi (topla koşu, top ayakta kalıyor, yüz sabit). Kural: her hareketli sahne için ayrı başlangıç karesi + tek basit eylem; kontrol sonrası kullan.
- Referans kanal: Zelva (@ZelvaStudio) kapak = 2-3 kelimelik dev başlık + yakın plan duygusal yüz; şimdiki zaman kısa cümleler; parallax kamera; küçük sarı altyazı.

## 01.12 15:25 — #2 Messi–Yamal HAREKETLİ sürüm (v1.2)
- 6 sahnenin hepsi Wan2.2 TI2V Turbo ile canlandırıldı (33 kare, ~6-7 dk/klip, toplam 43 dk). QC: s1 banyo/su sıçraması, s2 anne-bebek, s3 tünelden yürüyüş, s5 top ağlarda + oyuncular zıplıyor = TEMİZ; s4 forma numarası 7->5 kayıyor -> ÇIKARILDI (Ken Burns); s6 son karelerde yüzler bozuluyor -> ilk 21 kare.
- Akıcılık: ffmpeg minterpolate (mci, 16->48 fps) -> sahne süresine yayınca ~25-28 fps. ESRGAN gerekmedi (film.py lanczos+unsharp).
- Ders: tek kişili, tek hareketli sahne (yürüyüş, sıçrama) en temiz; kalabalık/yazılı forma numarası bozulur -> numarasız forma çiz ya da kısa kullan.
- Çıktı: story2/out/Messi Yamal Story.mp4 (21.6 sn, check PASS, -14.3 LUFS).

## 01.12 18:30 — Messi-Yamal UZUN (16:9, 2:04) — İLK GPU BÖLÜMÜ
- Görsel 30 sahne 1280x736 + 9 Wan klibi kullanıcının PC'sinde (RX 9070 XT, Vulkan): 17.5 dk + 15 dk (bulutta ~4 saat). Bulut: VO EN 10 dk, 4 paralel render 6 dk.
- QC: GPU 2007 Messi'yi sakallı çizdi (s01/s05/s09 bulut sakalsız versiyonla değişti), s11 Amerikan futbolu topu (değişti), s18 Messi'nin elinde DK kupası (Copa olmalı -> sadece Yamal yarısı kırpıldı), klip s07 zarf bozulması (çıkarıldı), s25 top ikiye bölünüyor (ilk 26 kare). Ders: yaş/dönem için prompt'a 'clean-shaven, no beard' + kupa adını açık yaz; GPU'da 2 seed üret, iyisini seç.
- Çıktı: msy_long/out/'Messi Yamal - The Baby Messi Bathed.mp4' (check PASS, -14.3 LUFS) + .TR.m4a.
- 01.12 18:55 HD sürüm: kullanıcı 'başlar bulanık' -> Real-ESRGAN animevideov3: sahneler x4 (bulut 20 sn/sahne), klip kareleri x2 PC GPU'da (ncnn-vulkan, saniyeler) -> minterpolate -> render BICUBIC. Fark çok büyük. KURAL: her bölümde büyütme zorunlu (GPU_WORKER.md).

## 02.12 WHAT IF #1 — Kolo Muani 123' (dikey Short, ~50 sn) — bulutta (PC yok)
- 13 sahne Z-Image 480x832 (~4.5 dk/sahne) + 7 Wan klip (~6 dk) + ESRGAN; konteyner 4 kez uyudu -> tracked background task (run_in_background) ile uyumadan bitti. QC: s06 ürkütücü el/figür + s10 yanlış anlaşılabilir el hareketi yeniden çizildi; s03 klip yüz değişimi (13 kare), s05 kupa kadraj dışı (12 kare) kırpıldı; VO 'He shoots...' sessiz + 'lifts' 'licked' -> yeniden. Uzun altyazı taşması -> küçültme döngüsü. İlk kare kararma kaldırıldı (IG kapak).
- Çıktı: wif1/out/'What If Kolo Muani Scored.mp4'. Müzik Five Armies (Kevin MacLeod). Ayrıca msy_long/out/'Messi Yamal - Reels TikTok 60s.mp4' (IG/TikTok dikey kesit, short.py).
- 02.12 akşam What If #1 GPU sürümü: PC'de 13 sahne 736x1280 (Z-Image Q8) + 6 klip TURBO'SUZ (Wan Q8, tam VAE, 20 adım, cfg 5, negatif prompt yüz bozulması) -> yüz kayması yok; kaleci klibi 2 denemede bozuk -> çizim. Büyütme PC'de 16 sn. KURAL: hareket = turbo YOK, 20 adım (GPU ~195 sn/klip).

## 15.12 v2 — KONUŞAN KARAKTERLER (diyalog)
- Kullanıcı: 'animasyonlarda konuşuyorlar, diyalog var, diyaloğa istinaden bir şeyler oluyor'. Yeni hat: _engine/talk (REFS.md '15.12 KONUŞAN KARAKTER').
- Senaryo kalıbı: 2 karakter, 3-6 kısa replik, bir DÖNÜM cümlesi, sonra replik sonucu EYLEM (sessiz Wan çekimi) + son tepki repliği. Çekim: two-shot (iki konuşmacı, maske) / tek yakın plan (tek konuşmacı) / eylem.
- İlk test: kanal1_anim/talk1 (GPU bekliyor).
