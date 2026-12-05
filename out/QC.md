# mu5 YATAY (16:9) GPU QC + dikey ekler (05.12, RX 9070 XT)
Senaryo: mu5/SENARYO_v2.md. Dikey ana set: dal gpu-mu5 (değişmedi).

## Yatay görseller (out/img 1280x736, out/up x4 = 5120x2944 q95)
8 sahne + p01-p03, her biri 2 seed (`<k>` seed 11, `<k>_b` seed 12).
ÖNERİ: s01, s02_b, s03, s04, s05_b, s06, e_win_b, e_loss_b, p01_b (büyük telefon, açılış), p02_b, p03 (veya p03_b).
Telefon ekranları DÜZ YEŞİL -> chroma key + gerçek ESPN tablosu/bildirimler (telefon YATAY tutuluyor: tablo yatay ekrana sığacak şekilde 6-8 satır kaydır).

## Yatay klipler (out/mot 1280x704, out/clips/<k> ham 49 kare x2 = 2560x1408, ara kare YOK)
| klip | dosya | başlangıç | not |
|---|---|---|---|
| s01 | s01_r22.avi | s01.png | temiz; telefon ışığında yüz, sonda yukarı bakar |
| s03 | s03_r21.avi | s03.png | temiz, boş duvar; hareket çok az (kor + ışık) |
| s04 | s04_r21.avi | s04.png | temiz; eller başta, gözlerini kapatır |
| s06 | s06_r21.avi | s06.png | temiz; el duvarda kalır, çatlak parlar |
| e_win | e_win.avi | e_win_b.png | temiz; kollar havada, altın kıvılcım, zıplama yok |
| e_loss | e_loss_r21.avi | e_loss_b.png | temiz; yağmurda gözlerini kapatıp başını eğer |
| p02 | p02_r21.avi | p02_b.png | temiz; telefon SABİT (yeşil ekran kayması yok), endişeli yüz |
İLK DENEMELER ATILDI (yatayda Wan telefon/kumanda/yeni kişi uydurdu: s04 yüz değişti + telefon, s06 elde telefon, s03 kapıdan çocuk çıktı, e_loss elde kumanda, p02 pembe leke). Çözüm: tek yavaş hareket + NegX (phone, object in hands, person, face change). Ders GPU_WORKER'a eklendi.

## Dikey ekler (out/v/) — gpu-mu5 setini tamamlar
- v/img + v/up (5120 yükseklik): p01, p01_b, p02, p02_b, p03 (p03_b üretilemedi, VRAM çakışması).
- v/mot/p02_v.avi + v/clips/p02 (1408x2560): p02_b'den, telefon sabit, çocuğun ağzı şaşkınlıkla açılır. Temiz.
