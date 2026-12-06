# hm1 QC — WHAT IF #3 Haaland & Mbappé (YATAY 16:9) — GPU 06.12

Ayarlar: görsel Z-Image Q8 1280x736 8 adım; hareket Wan2.2 TI2V-5B Q8 1280x704, 20 adım, cfg 5, tam wan2.2_vae, --vae-tiling, 49 kare @16fps (~3 sn), turbo YOK.
Büyütme: out/up/<k>.jpg = seçilen görsel x4 (realesr-animevideov3); out/clips/<k>/f_NNN.jpg = klip ham kareleri x2; JPG q95. Ara kare yok.
Seçimler: out/picks.txt (sahne -> dosya), out/clipmap.txt (sahne -> avi). out/img tüm tohumları içerir (reddedilenler hariç, aşağıda).
Prompt yapısı XQ_LESSONS'a göre: his/ton + kimlik bloğu + kamera (35mm, yükseklik, hareket) + ışık/palet + TEK eylem + negatifler.

## Görsel seçimleri (out/up/<k>.jpg)
h01=h01_b, h02a=h02a, h02b=h02b_b, c01=c01, c02=c02, c03=c03, c04=c04_d, c05=c05_c, p01=p01_c, p02=p02, p03=p03, p04=p04, p05=p05, p06=p06, p07=p07_b, w01=w01_b, w02=w02, w03=w03_d, w04=w04, w05=w05_c, w06=w06_d, x01=x01_b, x02=x02_b, r01=r01, r02=r02, e01=e01_b

- h02 (bölünmüş yüz) TEK karede gerçekçi Haaland verdi (4 deneme) -> REDDEDİLDİ, dala konmadı. Yerine iki ayrı karikatür yakın plan:
  h02a = Haaland, soğuk mavi ışık soldan; h02b = Mbappé, sıcak turuncu ışık sağdan. BULUT: 50/50 dikey (veya çapraz) bölünmüş ekran kur, ortada ince parlak çizgi, h02a solda / h02b sağda.
- c04: arkadaki skorbord BOŞ ve parlak -> gerçek skoru bulut yazar (NORWAY 12-0 HONDURAS, Haaland 9 gol, U20 DK 2019).
- w05 ve w06 yeniden üretildi (eski w05'te gerçek marka logosu, w06'da arma vardı): w05_c düz kırmızı tişörtler, w06_d boş beyaz tişörtler. Eski w05/w05_b dala KONMADI.
- Küçük kurgusal arma/işaret kalıntıları: c02 (göğüs), r01, c04 (az), h02a (sağ altta küçük rozet), p06 (şort), w02 (küçük işaretler). Gerçek arma rozetini üstüne koy veya kadrajı kırp.

## Klipler (out/clips/<k>, out/mot/<avi>) — kare aralıkları 1-49
| sahne | avi | kullan | not |
|---|---|---|---|
| h01 | h01.avi | 1-49 | temiz, ikisi sırt sırta, kafalar birbirine döner |
| c01 | c01_r.avi | 1-24 | şut + top ve çim fırlar; 25'ten sonra kamera geri çekilir, YÜZ KAYAR -> KES. (eski c01 bacak bozuk, kullanılmadı) |
| c02 | c02.avi | 1-49 | temiz sprint |
| c05 | c05.avi | 1-30 en iyi | Mbappé kupanın yanında diz çökmüş; ~20'den sonra mavi-beyaz konfeti yağar (Arjantin kutlaması gibi okunur, uygun); 31-49 baş öne eğik |
| p01 | p01.avi | 1-30 | Pérez iki boş beyaz forma; ~11'den itibaren istenmemiş konfeti, temiz istenirse 1-10 |
| p04 | p04_r.avi | 1-49 | boş koridor, ışık sızan kapı, kimse girmez (eski p04'te insanlar girdi) — çok durgun, üstüne yavaş push-in ekle |
| w01 | w01.avi | 1-16 temiz | 17-33 arası istenmemiş konfeti, sonrası kullanılabilir |
| w03 | w03_r.avi | 1-40 | DONMUŞ AN (bullet-time): Haaland, top, kaleci havada asılı, kamera yavaş yaklaşır; 41-49 top kalecinin eline düşer -> KES. (eski w03'te top asılı kalıp Haaland düşüyordu) |
| w04 | w04.avi | 1-33 | sonda kollar bulanıklaşır |
| r01 | r01.avi | 1-49 | istenmemiş konfeti; gerçek yan yana geçiş yok, bakışma okunur |
| e01 | e01.avi | 1-49 | istenmemiş konfeti, kapanış/döngü karesi için yeterli |

Wan yatay sahnelerde kendiliğinden konfeti ekliyor (stadyum ışığı + kutlama kelimeleri). Sonraki işlerde NegX ", confetti, particles" standart olsun.

## TAKIM AMBLEMLERİ (kullanıcı 06.12 'takım amblemlerini koy')
Görsellerde formalar BİLEREK düz (AI gerçek arma çizemez, sahte arma/marka üretir). Gerçek armalar BULUTTA ESPN'den (a.espncdn.com/i/teamlogos/soccer/500/<id>.png, CLAUDE.md şablonu) üstüne konur:
- Man City (382): c01, p05, p07, h02a, r01 (Haaland mavi forma) + düello kartında Haaland tarafı
- PSG (160): c02, p03, h02b (Mbappé lacivert forma, 2022 uzatma)
- Real Madrid (86): h01, p01, p06, r02, w01-w06, x02, e01 (beyaz 'ya olsaydı' evreni + Pérez); WHAT IF bölümünün başlığında büyük arma
- Norveç vs Honduras: c04 skorbordunda iki arma (milli takım id'lerini ESPN'de ara)
- Fransa vs Arjantin: c05 (2022 DK finali 3-3, pen. 2-4) köşe rozeti
Yerleşim: köşe rozeti / isim alt bandında isim yanında / rakam düellosu kartında (49 maç vs 79 maç) iki arma. Göğse yapıştırma (3D kumaşta sahte durur) YAPMA.
