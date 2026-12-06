# hm1 WHAT IF #3 — Haaland & Mbappé aynı takımda (YATAY 16:9 uzun ~3:30 + sonra dikey 60 sn)
Kullanıcı 06.12: 'başta izleyiciyi çekip sonuna kadar izletecek yapı + gömülü araçları kullan, önce yatay'.

## Doğrulanmış bilgiler (2+ kaynak)
- Haaland 50 UCL golüne 49 maçta ulaştı (rekor, Eylül 2025, City 2-0 Napoli): UEFA, The Analyst, TSN, Fox, SI.
- Mbappé 50 UCL golüne 79 maçta ulaştı: The Analyst, Fox Sports/Arab News, BeSoccer.
- Doğum: Haaland 21.07.2000 (Leeds doğumlu, Norveç), Mbappé 20.12.1998 (Paris/Bondy) — genel bilgi, Wikipedia + UEFA profilleri.
- Florentino Pérez 2021'den beri ikisini birlikte istedi (Mundo Deportivo via FootballTransfers 2021, Goal, SI); 2022 Mbappé PSG'de uzattı; 2024 Mbappé Real'e geldi; Haaland City'de uzun sözleşme.
- 2026: Pérez Haaland seçeneğini 'hâlâ canlı tutuyor' (Cadena SER via SI, El Gol Digital) -> 'reportedly'.
- Haaland 18 yaşında U20 Dünya Kupası 2019'da Honduras'a 9 gol (Norveç 12-0): FIFA, ESPN, CBS, SI.
- Mbappé 2022 DK finalinde hat-trick yaptı ve kaybetti (3-3, penaltılar 4-2); Hurst 1966'dan sonra finalde hat-trick yapan 2. oyuncu: TSN, NBC, theScore, Goal.
- KULLANILMAYAN (tek kaynak/eskimiş): güncel gol sayıları, maaşlar, bonservis rakamları.

## TUTMA YAPISI (retention)
1. 0-4 sn SOĞUK AÇILIŞ (flash-forward): ikisi AYNI beyaz formayla Bernabéu'da sırt sırta sevinç -> ekran 'THIS NEVER HAPPENED.' (kapak karesi, dev yazı öznenin arkasında = text_behind tekniği). VO: 'This picture never happened. And one man has spent five years trying to make it real.'
2. 4-20 sn ÇATIŞMA: iki canavar, rakamlar düello kartı (50 gol: 49 maç vs 79 maç). 'Remember that number.'
3. %25 YENİDEN KANCA: 'In 2021, Florentino Pérez had a plan. Both of them. In one shirt.'
4. Hikâye (bu yüzden/ama zinciri): plan -> 2022 Mbappé PSG'de kalır (kapı kapanır) -> Haaland City'ye gider -> 2024 Mbappé gelir -> Haaland uzun sözleşme. 'But here's the thing.'
5. WHAT IF (mor alternatif evren): tünel, ortak antrenman, Mbappé hız -> Haaland bitiriş golü, savunmacı yüzleri, kupa odası.
6. ORTA KANCA (~%60): 'So would it actually work?' -> iki yön: hız vs bitiricilik, aynı bölge çatışması (dürüst denge).
7. KIVRIM (sona saklanan bilgi): 'And the strangest part? Five years later, Pérez reportedly still hasn't given up.'
8. KAPANIŞ = açılış karesine dönüş + soru: 'Who would score more?' (evet/hayır değil). Döngü: son kare = ilk kare.
Ritim: sahne 3-6 sn, durgun 7+ sn yok; her 20-30 sn yeni görsel olay (geçiş, kart, flaş). Kesmeler beat'e (beats.py).
Gömülü araçlar: XQ_LESSONS prompt yapısı (kimlik bloğu + kamera + ışık + negatif), text_behind.py kapak, film2.py efektleri (whip/luma/dive, gren, ışık sızması, kinetik Anton), STORY_CRAFT kontrol listesi, ESPN armaları, animation-direction kamera kuralları.

## REVİZYON (kullanıcı 06.12 'patlama yapacak, ortalama izlenme yüksek, içerik olmalı')
- Cümleler kısa (≤12 kelime), her 10-15 sn'de yeni 'bilgi bombası' (9 gol tek maçta / finalde hat-trick ama kaybetti / 49 vs 79).
- Açık döngüler: 'Remember those numbers' (ödeme x04), 'the strangest part?' (ödeme r03), açılış resmi (ödeme e01).
- Ayrıca 30 sn Shorts kesiti: a01 a04 a06-a07 a09 b02 w04 r03 e02 (döngü: son kare = ilk kare).
