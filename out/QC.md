# wif2 3D HQ — GPU QC (04.12.2026, RX 9070 XT Vulkan, sd.cpp)

## ÖNEMLİ BULGU: hareket çözünürlüğü
- 832x480'de (iş tanımındaki ayar, turbo yok, tam VAE, 20 adım) kişili kliplerin 8/11'inde YÜZ KAYDI / eridi.
- Wan2.2 TI2V-5B'nin doğal çözünürlüğü **1280x704 + `--vae-tiling`** ile yüzler 49 kare boyunca sabit kaldı (~300 sn/klip).
- Bu yüzden kişili klipler 1280x704 üretildi (başlangıç karesi 1280x736 görselden ortadan kırpıldı) ve **x2** büyütüldü -> **2560x1408**.
- 832x480 kalan klipler (s05, s12, s15; QC temiz) **x4** -> 3328x1920.
- Sonraki GPU işlerinde kişili hareket için varsayılan 1280x704 olsun.

## Görseller (out/up, 29 adet, realesrgan-x4plus x4 -> 5120x2944 jpg)
Hepsine bakıldı. Seed 21 dışı seçimler:
- s08: seed 22 (seed 21'de top yoktu)
- s10b: seed 22 + 'DREAM kit' ön eki (seed 21'de formalar yanlış takım/renk; şimdi ikisi de siyah-altın)
- s11b: seed 23 (seed 21'de formada yazı)
- s07b: ek tarifli r32 (seed 21-23'te takım arkadaşlarının hepsi Messi kopyasıydı + formada yazı)
- s14: ek tarifli q43 (armasız olması gereken formada arma/yazı vardı)
- s01b: 'extreme close-up' -> 'medium shot from the waist up' + stilize ön ek, seed 52 (yakın çekim her seferinde fotoğraf gibi gerçekçi çıkıyordu; şimdi açıkça 3D karikatür, belden yukarı)
- s13: ORİJİNAL (seed 21) kaldı — Tevez 4 tur boyunca (isimsiz/fit tarif dahil, 12 deneme) hep tıknaz/şişman çiziliyor; en iyisi orijinal. Bulut isterse s13'ü kısa tut.
- Not: bazı formalarda küçük arma/marka benzeri şekiller var (s02 gerçek dünya Barça/Real formaları, s08b Portekiz arması + swoosh). Yazı yok denecek kadar az; bulutta kırpma/kısa tutma gerekebilir.

## Klipler (out/clips/<k>/f_001.jpg.., ham 16 fps, ARA KARE YOK)
Her klipten 6 kare tam çözünürlükte bakıldı (gerekince yüz bölgesi kırpılarak). 14/14 klip var, SKIP yok.

| klip | kaynak | çözünürlük -> çıktı | kare | not |
|---|---|---|---|---|
| s01 | seed 10 HD | 1280x704 -> 2560x1408 | 49 | temiz |
| s02 | seed 9 HD | 1280x704 -> 2560x1408 | **1-29** | seed 10'da top ikileniyordu; seed 9'da tek top ama 30. kareden sonra Messi kameraya girip kafası kadrajdan çıkıyor -> 29 karede kesildi. Formalarda Barça/Real armaları var (gerçek dünya sahnesi) |
| s04 | seed 10 HD | 1280x704 -> 2560x1408 | 49 | temiz |
| s05 | seed 9 832 | 832x480 -> 3328x1920 | 49 | 832'de bile temiz |
| s05b | seed 10 HD | 1280x704 -> 2560x1408 | 49 | temiz (HD testinin klibi) |
| s06 | seed 10 HD | 1280x704 -> 2560x1408 | 49 | temiz |
| s07 | seed 10 HD | 1280x704 -> 2560x1408 | 49 | temiz |
| s08 | seed 11 HD, sakin tarif | 1280x704 -> 2560x1408 | 49 | seed 10 HD yüz bulanık, seed 9 HD 11-20. karede saç/yüz değişiyordu. Tarif: 'gently taps the ball forward ... same hairstyle, same face' -> yüz sabit, tek top |
| s08b | seed 9 HD, yeni tarif | 1280x704 -> 2560x1408 | 49 | seed 10'da Ronaldo topu ELLE tutuyordu. Tarif: 'heads the ball upward ... arms stay down', neg 'hands touching/holding the ball' -> kafa vuruşu, eller aşağıda. Top kafanın üstünde süzülüyor (stilize). Formada küçük arma + swoosh |
| s09 | seed 9 HD, sakin tarif | 1280x704 -> 2560x1408 | **1-36** | seed 10'da üçüncü kişi (çocuk) çıkıyor, Ronaldo'nun yüzü değişiyordu. Tarif: 'only these two players', neg 'extra people, child'. 36. kareden sonra Messi'nin yüzü abartılaşıyor -> 36'da kesildi |
| s10b | seed 10 HD | 1280x704 -> 2560x1408 | 49 | temiz, siyah-altın DREAM forması |
| s12 | seed 9 832 | 832x480 -> 3328x1920 | 49 | nesne sahnesi, temiz |
| s13 | seed 10 HD | 1280x704 -> 2560x1408 | 49 | hareket temiz; karakter görseldeki gibi tıknaz (bkz. Görseller) |
| s15 | seed 9 832 | 832x480 -> 3328x1920 | 49 | nesne sahnesi, temiz |

Ham .avi'ler (out/mot) gönderilmedi; s02 ve s09'un kesilmiş kısmı out/clips'te yok.

## Süre
Toplam GPU ~165 dk: görseller 71 üretim / 35,9 dk (29 + düzeltme turları), hareket 29 üretim / 126,5 dk (14 klip + 832 denemeleri + HD yeniden üretim + seed denemeleri), büyütme 2,5 dk (ayrıntı times.txt).
JPG'ler büyütme sonrası kalite 95 ile yeniden kaydedildi (q100 1,6 MB -> 0,6 MB/kare, PSNR 46,5 dB, gözle fark yok): out/up 66 MB, out/clips 432 MB.
