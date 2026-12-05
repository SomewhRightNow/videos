# mu5 SENARYO v2 (kullanıcı 05.12: 'çocuk telefona baktığında Man Utd'nin puan durumunu vs görsün, daha detaylı ve ilgi çekici')
Özet: Bir çocuk telefonunda puan tablosunu aşağı kaydırıyor, kaydırıyor... United'ı 19. sırada buluyor. Her yenilgi bildirimi
düştükçe stadyum duvarında yeni bir çatlak açılıyor (TEK METAFOR: bildirim = çatlak). Bugün Coventry maçı. Son bildirim gelir:
kazanırsa çatlaklar altınla dolar, kaybederse yağmur. Döngü: son kare çocuğun tabloyu yeniden açması -> ilk kare.

## TELEFON EKRANI KURALI
Telefonlu sahnelerde ekran DÜZ YEŞİL (#00FF00) üretilir (p01, p02, p03). Bulut: yeşili anahtarla (chroma key), içine GERÇEK veri:
- ESPN puan tablosu (site.api.espn.com eng.1 standings) dikey liste, yukarıdan aşağı KAYAN animasyon, 19. satır kırmızı vurgulu.
- Bildirimler (iOS benzeri ama markasız kart, kendi fontumuz): 'FT  Liverpool 4–0 Man Utd' / Brentford maçı (SIRA/EV-DEPLASMAN ESPN'den doğrula) / 'FT  Newcastle 2–1 Man Utd'.
- Son bildirim = gerçek Coventry sonucu.
Kulüp arması/Premier League logosu kullanma (sadece yazı). Bilgi sadece scenes.py başındaki 2 kaynaklı gerçekler.

## SAHNE PLANI (~50 sn, dikey 9:16; yatay aynı sıra)
| # | sn | görüntü | VO (EN) | ekran yazısı |
|---|---|---|---|---|
| 1 | 0-3 | p01 INSERT: çocuğun elleri + telefon, ekranda tablo AŞAĞI kayıyor (1. Arsenal ... 10. ... 15. ...) | He scrolled past the top four. Past the top ten. And kept scrolling. | KEEP SCROLLING... |
| 2 | 3-5 | p01 devam: kaydırma durur, 19. satır kırmızı: MAN UTD · 13 GP · 8 PTS | (sessizlik + kalp atışı) | 19TH. |
| 3 | 5-8 | s02_b: yüz yakın, gözlerde kırmızı yansıma | Nineteenth. Thirteen games. Eight points. In the relegation zone. One place above the bottom. | |
| 4 | 8-12 | s01 (klip): boş stadyum basamakları, tek başına | Manchester United. Twenty league titles. The Theatre of Dreams. | |
| 5 | 12-15 | s05_b: tozlu kupa vitrini | The trophies are still here. | |
| 6 | 15-19 | p02 (klip): telefon titrer, çocuk irkilir; arkadaki duvarda İLK çatlak açılır + bildirim 'FT Liverpool 4–0 Man Utd' | Then the notifications started. | LIVERPOOL 4–0 |
| 7 | 19-22 | p02 tekrar kesme / s03 (klip): çatlaklar dallanır + 2. ve 3. bildirim | Brentford, four-nil. Newcastle, two-one. | |
| 8 | 22-27 | s04_b (klip): Pochettino yağmurda | Mauricio Pochettino was brought in to fix it. Instead: the worst start of any United manager in about a century. | WORST START IN ~100 YEARS |
| 9 | 27-31 | s03 geniş: çatlaklar tüm duvarı sarmış | Every result, another crack. | |
| 10 | 31-36 | s06 (klip): çocuk elini çatlağa koyar | But today, Coventry come to Old Trafford. And he's still here. | TODAY · 15:00 |
| 11 | 36-40 | p03: çocuk duvarın önünde telefonu iki eliyle tutuyor, ekran yeşil -> 'FT Man Utd ?–? Coventry' bildirimi düşer | The final whistle. One more notification. | |
| 12a | 40-48 | e_win (klip) | And for one afternoon... the cracks filled with light. Is this where it turns? | |
| 12b | 40-48 | e_loss_b (klip) | [gerçek skor]. How far can United fall? | |
| 13 | 48-50 | p01 kısa: tablo tekrar açılıyor (DÖNGÜ -> 1. sahne) | So he checked the table again. | |

Kanca/başlık önerisi (sonucu vermez): ekran 'MAN UNITED. 19TH. HOW?' — YouTube: 'He Kept Scrolling... Where Are Man United?' / Shorts: 'Man United Are 19th. How Did This Happen?'
Kontrol listesi: bildirim -> çatlak (BU YÜZDEN), umut -> son bildirim (AMA), son kare ilk kareye döner. İsim (Pochettino) ortada, çocuk isimsiz.

## YENİ GÖRSELLER (scenes.py'ye eklendi: p01, p02, p03; M'ye p02)
