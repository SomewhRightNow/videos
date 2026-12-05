# mu5 GPU QC (05.12, RX 9070 XT)
Görseller: 736x1280, Z-Image Q8, style_pixar.txt, 8 adım. Her sahne 2 seed: `<k>.png` (seed 11), `<k>_b.png` (seed 12). out/up = animevideov3 x4 (2944x5120, q95).
ÖNERİLEN SEÇİM: s01, s02_b, s03, s04_b, s05_b, s06, e_win, e_loss_b
- s02_b: telefon kadrajda (s02'de yok). s04_b: yağmur görünür. s05_b: örümcek ağı. e_loss_b: büyük çatlak.
- Not: e_loss / e_loss_b ikisi de çocuğu ÖNDEN gösteriyor (prompt 'from behind' tutmadı); kızıl parıltı çatlakta zayıf.

Hareket: 704x1280, Wan2.2 TI2V Q8, turbo YOK, 20 adım cfg 5, tam wan2.2_vae, --vae-tiling, 49 kare 16 fps. out/clips/<k> = ham kareler x2 (1408x2560, q95). Ara kare YOK.
| klip | başlangıç | durum |
|---|---|---|
| s01 | s01.png | Temiz. 32. kareden sonra telefonu indirip yukarı bakıyor: yüz ışığı düşüyor, çiller kayboluyor (aynı karakter). Sorun olursa 1-31 kullan. |
| s03 | s03.png | Temiz ama neredeyse sabit (çatlak yayılmıyor; hafif kor/ışık). |
| s04 | s04_b.png | Temiz; sonda elleri yüzünü kapatıyor. |
| s06 | s06.png | Temiz; el altında parıltı. |
| e_loss | e_loss_b.png | Temiz; 30. kareden sonra gözlerini kapatıp başını eğiyor. |
| e_win | e_win.png | 2. deneme (zıplamasız prompt), temiz. 1. deneme zıpladı, yüz 20. kareden sonra bozuldu -> atıldı. |
