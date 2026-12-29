# 1.000 gol kısası — çekim planı (dikey, 77 sn ses + 1.5 sn kapanış). Kural: gerçek kişi yalnız arkadan/uzak siluet; yayın görüntüsü yok.
| sn | cümle | çekim | araç |
|---|---|---|---|
| 0-3.4 | best striker in the world | p1: file ARKASINDAN, kalede sırtı dönük 10 numara, karşıda tribün | Blender kiti + futbolcu.py + file |
| 3.4-8.1 | put him in goal. On purpose. | p2: penaltı noktasından alçak; dev kale, küçük adam, kamera yaklaşır | Blender + handheld titreme (kit) |
| 8.1-13 | His name was Pelé... one goal away | p3: karanlık tünel, çıkışta sırtı dönük 10 numara, önü ışık | camera-cinematography (tünel siluet) |
| 13-16.3 | a friendly, far from the big cities | p4: kâğıt harita, iğne João Pessoa'ya saplanır | Natural Earth haritası + Blender |
| 16.3-18.6 | number 999 | p5: top kameraya doğru gelir, fileyi şişirir | Blender 24 kare/sn |
| 18.6-20.6 | stadium screaming | m 9585: file arkasından gerçek tribün | mixkit_find |
| 20.6-24.7 | goalkeeper fell | p6: çimde yatan kaleci, ön planda ot | futbolcu.py poz |
| 24.7-27 | no substitute keeper | p7: uzun boş tahta bank, tek havlu (Poly Haven bankı dolap gibi durdu, kendimiz kurduk) | Blender kutu + kumaş |
| 27-30.7 | Pelé went in goal, crowd booed | p8: kramponların arkasından kale çizgisi ve yuhalayan tribün | futbolcu.py + tribün |
| 30.7-36.3 | never hurt. It was a plan | p9: boş sandalye, eski kamera, tek ışık (itiraf) | Poly Haven kamera + sandalye |
| 36.3-40.5 | wanted the Maracanã | p10: haritada kırmızı ip João Pessoa'dan Rio'ya | Halat/ip |
| 40.5-44.2 | five days later. A penalty | p11: gece, dev stat, top noktada | stat ışıkları |
| 44.2-46.4 | match stopped 20 min | p19: sahaya koşan kalabalık, ortada 10 numara (25476 gazeteci klibi ATILDI: dijital makineler 1969'a uymuyor) | futbolcu.py |
| 46.4-49 | goal one thousand | p12: filedeki top, patlayan flaşlar | Blender ışık anahtarı |
| 49-54.2 | a newspaper checked the list | p13: daktilo listesi, büyüteç aşağı kayar (satırlar kaynaklı: 990-993 Portuguesa ... 1000 Vasco) | PIL doku + büyüteç |
| 54.2-59.8 | forgotten goal, 1959, army team | p14: araya kâğıt şerit düşer: 1959 ARMY TEAM | Blender |
| 59.8-65.8 | 999 was really 1,000 | p15: yapraklı sayaç 0999 -> 1000 | Blender 24 kare/sn |
| 65.8-70 | he had already scored it | p16: kaledeki adamın sırtından filedeki topa iniş | Blender |
| 70-75.2 | Ronaldo eight away | p17: modern statta LED tabela 989->992, 8 TO GO | Blender emisyon |
| 75.2-78.5 | where will he score it? | p18: boş modern stat, top noktada; DON'T MISS GOAL 993 | cagri.py |
Kullanılmayan: MoGe/three.js (foto/şema yok), Wan (GPU kapalı).

## 29.12 çizimde öğrenilenler
- Kale ağı + kamera hareketi ve büyüteç/cam kırılması: ara kare YOK, RF=24 çiz (12'de ağ kenarı tırtıklı ve titreşimli, camda yazı çift görünüyor).
- Seyirci pozlarında tek kol DÜZ ve çapraz uzatılmaz (yanlış selamı andırır); futbolcu.py'de hepsi dirsekten bükülü.
- Forma etek kısmı dışbükey boruyla düz iner; kalça hatları görünmez.
- Üstten gelen nesne (iğne) kameranın ARKASINDAN başlatılır, yoksa saniyelerce havada asılı görünür.
