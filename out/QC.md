# mbp_emirates GPU QC (12.12, RX 9070 XT) — YATAY 16:9 UZUN VERSİYON
Kullanıcı iş sırasında planı değiştirdi: 'formayı gerçekçi yap BEYAZ', 'sadece kayma bölümünü yapma, o günü senaryolaştır', 'YATAY 2-3 dk'lık video'.
-> Senaryo + 18 satırlık VO metni: kanal1_anim/mbp_emirates/scenes_h.py (workspace dalında). Dikey (GPU_JOB.md) set üretildi ama ATILDI (yeşil forma, dikey).
Real Madrid formaları beyaz (gerçekte koyu yeşildi; kullanıcı tercihi, anlatımda forma rengi geçmiyor).

## Sahneler: out/up/<k>.jpg (30 adet, 2560x1472): h01-h29 (h16 hariç = hareket aktarımı) + ref + ref_bg
Z-Image Turbo Q8 1280x736, 8 adım, seed 22. Yeniden çizilenler: h06 (tünelde sıra yoktu), h07 (mavi çorap), h13 (formada numara),
h15 (bayraklarda sahte yazı), h25 (savunmacı da Mbappé yüzlüydü -> sarışın sakallı savunmacı, seed 24). Diğerleri ilk denemede kabul.
Bilinen: formalarda küçük Nike benzeri logo/arma (Z-Image 'no logo'yu dinlemiyor; dikey sette otomatik silme denendi, yatayda bırakıldı — beyaz formada okunur yazı yok).
h23'te sırtlarda numaralar var (yazı değil). Büyütme: realesrgan-x4plus x4 -> 2560 geniş, JPG q95.

## Hareketli klipler: out/clips/<k>.mp4 (16 fps, crf 12, 2560 geniş, ARA KARE YOK)
Wan2.2 TI2V-5B Q8 + tam VAE, 20 adım cfg 5 flow-shift 5, 49 kare. İnsanlı = 1280x704 (yüz kayması kuralı), nesne = 832x480. Kesilen kısımlar atıldı, mp4'te sadece iyi kareler:
- h02 h02.avi 1-49 832x480 temiz
- h07 h07.avi 1-49 832x480 temiz
- h08 h08.avi 1-22 yüz 22'den sonra kayıyor
- h14 h14.avi 1-40 sonda bulanık
- h19 h19.avi 1-49 temiz (donmuş an, hafif dönüş)
- h21 h21.avi 1-49 temiz
- h26 h26.avi 1-30 kollar iniyor, yüz sabit
- h27 h27.avi 1-36 sonda kafa kadraj dışı
- h13 h13_10.avi 1-34 seed9 top kayboldu/vücut büküldü; seed10 + net vuruş istemi temiz, 34'ten sonra düşüyor
- h16 mbp_h16_bg1 (Wan2.2-Animate, ref_bg stadyum, seed1) 1-20 gri zeminli ilk deneme atıldı; 21'den sonra yüz kafanın arkasında -> sadece koşu+top sürme

## h16 — Wan2.2-Animate hareket aktarımı (Mbappé 19' koşu) — ComfyUI v0.48 AMD portable (ROCm 7.2, C:\Filmler\comfy)
Wan2.2-Animate-14B Q4_K_M GGUF + lightx2v 4-adım LoRA (6 adım, cfg 1, shift 8), Move modu (ref + DWPose iskeleti, yüz videosu yok), 832x480, 33 kare @16fps (iskelet son 3 karede kayboluyor).
Denemeler: dikey yeşil s07 seed1/2/3 (top kalçaya yapışık/dev top -> 'top çimde ayağında' istemi + negatif 'floating ball' ile düzeldi);
yatay gri referans -> arka plan gri stüdyo kaldı (Move modu referans zeminini korur) -> stadyum zeminli ref_bg ile yeniden: zemin doğru.
SONUÇ: kareler 1-20 = koşu + top sürme temiz. 21'den sonra kafa dönerken yüz kafanın ARKASINDA beliriyor -> atıldı. ŞUT ANI YOK.
Kurgu önerisi: h16 (1.25 sn, hızlı) -> h01 (düşerken vuruş görseli, depth_parallax) -> h09 (top ağda). Hızlı dönüş karelerinde hareket bulanıklığı var (832x480 kaynağı).
Her aktarım ~11 dk. ComfyUI açıkken RAM (~14 GB) dolu -> sd.cpp Z-Image ile aynı anda çalışmaz, sırayla.

## Büyütme
SeedVR2 (numz node, seedvr2_ema_3b_fp8) AMD'de ÇALIŞTI ama çok yavaş: 21 karelik bir parçanın sadece VAE kodlaması 6.5 dk (tahmini klip başı 30+ dk) -> iptal.
Eski yol kullanıldı: realesr-animevideov3 (1280 geniş x2, 832 geniş x4) -> 2560 geniş.

## Bulut için
- VO: scenes_h.py VO listesi (18 satır) Chatterbox Turbo ile yeniden seslendirilecek (in-mbp-emirates'teki 10 satırlık dikey VO bu videoya ait değil).
- Durağan sahneler depth_parallax.py, film_finish.py, render sonrası her klip sahnesinden 3 kare tam çözünürlük QC.

## Süre
﻿up img x4 (x4plus)	76,1s
up clips (animevideov3)	42,9s
