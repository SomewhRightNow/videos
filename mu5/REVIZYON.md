# mu5 REVİZYON 1 (kullanıcı 05.12, teslim edilen videoyu izledikten sonra)
Kullanıcı: 'ilgili çalışmaya takım amblemleri ekle, Cristiano Ronaldo'ya ihanetlerinden dolayı bu söylentilerini söyle, telefondaki maç
skorları güzel ama bir daha ek olarak yazılması anlamsız, içine gömdüğüm birçok şeyi kullan, çok düz video olmuş'.

## 1. Takım amblemleri (ESPN, CLAUDE.md maç önü şablonu: a.espncdn.com/i/teamlogos/soccer/500/<id>.png)
- Telefon tablosunun her satırında küçük arma; bildirim kartlarında iki takımın arması (ui.py notif).
- KANCA: dev Man United arması ekranda, üstünde kızıl ÇATLAK açılır (çatlak maskesi + glow, arma ikiye ayrılır gibi) -> 'MAN UNITED. 19TH. HOW?'. Bu, videonun tek metaforunu (çatlak) armaya bağlar.
- Blender 3D tablo (blender/table.py): satırlara arma dokusu ekle; United satırı havadan düşüp 19.'ya oturur (PC GPU'da 4K render istenirse GPU_WORKER'a iş yaz).

## 2. Ronaldo söylentisi (YENİ bölüm, s05 kupa vitrini ile s04 Pochettino arasına; ~6 sn)
Gerçekler (2+ kaynak, kontrol et): Kasım 2022 Piers Morgan röportajında Ronaldo kulübün kendisine 'ihanet ettiğini' (betrayed) söyledi; 22.11.2022'de karşılıklı anlaşmayla ayrıldı (BBC, Guardian, Al Jazeera). 'Ronaldo laneti / karma' = TARAFTAR SÖYLENTİSİ, gerçek gibi sunma.
VO önerisi: 'In 2022, Cristiano Ronaldo walked out, saying the club had betrayed him. Some fans call what came next... the Ronaldo curse.'
Görsel: GPU dalı gpu-mu5r -> r01 (Ronaldo karikatürü stadyum kapısından çıkıp gidiyor, arkasında duvarda İLK çatlak açılıyor), r02 (röportaj ışığında yakın plan, ciddi bakış). Dikey + yatay, hareketli.
Ekran yazısı: '"I FEEL BETRAYED." — RONALDO, 2022' (gerçek alıntı, tırnaklı) ve 'THE RONALDO CURSE?' (soru işaretiyle).
Ronaldo üzerinden başlık seçeneği (merak, yanlış iddia yok): 'Is This the Ronaldo Curse? Man United Are 19th'.

## 3. Tekrar yazı YOK
Telefonda görünen skor/sıra (19TH, 13 GAMES · 8 POINTS, 'LIVERPOOL 4–0' vb.) ayrıca büyük ekran yazısı olarak TEKRARLANMAZ (film.py label/satır yazıları kaldır). Ekran yazısı sadece telefonda olmayan bilgi: kanca, Ronaldo alıntısı, 'WORST START IN ~100 YEARS'.

## 4. 'Düz video' -> gömülü araçları kullan (REFS.md)
- Geçişler: _refs/every-frame-is-code (motion-kit) 05 = whip pan / luma / iris; bildirim gelince ekran sarsıntısı + kırmızı flaş, çatlak sahnelerine luma (parlaklıkla açılan) geçiş.
- Efektler: _refs/video8/mg-styles-15 (glow, parçacık, ışık sızması), motion-kit 07 (grain, glow, parçacık): çatlak ışığı nabız gibi atsın, kor parçacıkları ön planda.
- Kamera: animation-direction becerisi (yavaş itme + parallax; fotoğraflarda 2.5D derinlik: ön plan/arka plan ayrı kayar).
- Kinetik tipografi (motion-kit 08) sadece kanca ve Ronaldo alıntısında; Anton font (fonts/Anton-Regular.ttf).
- Ritim: kesmeler müziğin vuruşuna (motion-kit 09 beat sync); sahne 2-4 sn, durgun 5+ sn sahne yok.
- Blender 3D tablo sahnesi videoda KULLANILSIN (şu an yok gibi): telefondan 3D tabloya 'içine dal' geçişi.
