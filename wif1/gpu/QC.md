# wif1 GPU yeniden üretim — 02.12 (kullanıcının PC'si, RX 9070 XT)

Neden: kullanıcı "Kolo Muani videosunda bozukluklar var" (hareketli sahnelerde yüz kayması).
Kök neden: 4 adımlık turbo LoRA (bulutta da, PC'de de) yüz kaydırıyor. PC'de ilk turbo denemede de s01/s04/s06/s07 bozuktu.
Çözüm: turbo YOK, Wan2.2 TI2V-5B Q8_0 + tam wan2.2_vae, 20 adım, cfg 5.0, euler, flow-shift 5, 49 kare, negatif prompt
("face morphing, changing face, deformed face, ..."). Klip başına ~195 sn (turbo 135 sn). QC: her klip 4 karede 480px tam boy + şüphelilerde 3-6 karede bir tarama.

## Görseller (img/, 736x1280, Z-Image Q8_0, 8 adım, seed 11)
- 13 sahnenin hepsi PC'de yeniden çizildi (bulut görselleriyle aynı değil -> HEPSİNİ bunlarla değiştir, karışık kullanma).
- scenes.py güncellendi: EMI (yetişkin, sakallı; eski görselde çocuk gibiydi), KOLO (daha belirgin tarif), s12 (yeşil çorap/bot).
- s12'de kalecinin şortu pembe kaldı (yakın plan, önemsiz).

## Klipler (mot/, 480x832, 16 fps)
| sahne | kaynak | kare | not |
|---|---|---|---|
| s01 | seed 21, yeni hareket tarifi | 40 | top hep ayakta, yüz sabit; 41+ gözler kayıyordu, kesildi |
| s03 | seed 9 | 49 | temiz |
| s04 | — | — | HAREKET YOK: 2 denemede de bozuk (top yüze çarpıyor / el ağza gidiyor). Ken Burns ile sabit görsel kullan |
| s05 | seed 9 | 28 | 31+ konfeti yüze yapışıyordu, kesildi |
| s06 | seed 9 | 49 | temiz (top parçalanmıyor) |
| s07 | seed 21, yeni hareket tarifi | 49 | kupa sabit, yüzler sabit |
| s11 | seed 9 | 49 | temiz |

Kurguda: ESRGAN büyütme + minterpolate 48 fps aynen; render sonrası her klip sahnesinde 3 kare 360px+ kontrol (CLAUDE.md HAREKET KALİTESİ).
