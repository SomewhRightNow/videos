# money-anim GPU QC (10.12, RX 9070 XT)
Araçlar: Z-Image Turbo Q8 (1280x736, 8 adım, seed 21; düzeltmeler seed 22/23), Wan2.2 TI2V-5B Q8 + tam wan2.2_vae (turbo yok, 20 adım, 49 kare 16 fps),
Real-ESRGAN ncnn: sahneler realesrgan-x4plus x4 -> 2560x1472; klipler realesr-animevideov3 (1280x704 x2 / 832x480 x4) -> 2560 geniş. JPG q95. ARA KARE YOK.

## Sahneler: out/up/<k>.jpg (54, 2560x1472)
32 sahne ilk denemede temiz. 22 sahne yeniden çizildi (yazı/rakam, bitcoin işareti, 'insan yok'ta insan, yanlış bayrak vb.):
- s02 seed21 RED (anne yok) -> seed22 yeni tarif (3 kişilik aile) OK
- s04 seed21 RED (parada bitcoin benzeri B) -> seed22 düz boş para OK
- s08 seed21 RED (kavanozda rakamlar) -> seed22 mavi ışık sisi OK
- s12 seed21 RED (roller ters: tüccar yazıyor) -> seed22 kuyumcu yazıyor OK
- s13 seed21 RED (silindir şapka, makbuzda sahte yazı) -> seed22 perukalı, boş kağıt OK
- s19 seed21 RED (fermanda sahte yazı) -> seed22 rulo ferman OK
- s20 seed21 RED ('SALE' tabelası) -> seed22 elinde anahtar OK
- s27 seed21 RED (kartta ve sözleşmede sahte yazı) -> seed22 boş parlayan kart OK
- s28 seed21 RED (iki parada bitcoin işareti) -> seed22 portreli düz paralar OK
- s29 seed21 RED (zincir yansımada değil) -> seed22 aynada zincir yansıması OK
- s32 seed21 RED (makine etiketinde sahte yazı, merkez bankacı yok) -> seed22 iki bankacı kolu çekiyor OK
- s33 seed21 RED (lokomotif plakasında sahte yazı) -> seed22 fabrika buhar makinesi OK
- s35 seed21 RED (iki Japon bayrağı, İngiltere yok) -> seed22 Japonya > İngiltere > Çin OK
- s36 seed21 RED (kağıtlarda sahte yazı) -> seed22 tek boş dev parşömen OK
- s37 seed21 RED (emeklilik belgesinde sahte başlık) -> seed22 OK
- s38 seed21 RED ('insan yok' sahnede şapkalı adam) -> seed22 insansız şehir + altın yansıma OK
- s41 seed21 RED (tuhaf kel çocuk karakter) -> seed22 insansız: altın külçe + zincir + banknot, kıvılcım OK
- s44 seed21 RED (arka planda prenses benzeri kadınlar) -> seed22 insansız çeşme OK
- s46 seed21 RED (matbaa yerine daktilo) -> seed22 döner baskı makineleri OK
- s49 seed21 RED (1923 Berlin'de modern araba + kadın) -> seed22 boş Arnavut kaldırımı OK (banknot az)
- s54 seed21 RED (panoda sahte rakamlar, ifade panik değil) -> seed22 panik ifadesi, pano bulanık OK
- s40 seed21 ve seed22 ikisi de insan eli içeriyor -> seed23 yeniden denenecek
- s40 seed23 yeni tarif (yüzlü Dünya kendi küçük kollarıyla notu veriyor, Mars izliyor) OK
Bilinen küçük kalıntılar: banknotlarda (s05 s25 s29 s41 s45 s47) okunaksız para deseni/portre var (gerçek yazı değil). s49'da banknot az.

## Hareketli klipler: out/clips/<k>/f_001.jpg.. (16 fps oynat; 17 klip)
İnsanlı klipler 1280x704 (-> 2560x1408), nesne klipleri 832x480 (-> 2560x1476). Her klip 6 karede kontrol edildi; bozulan kısım kesildi (kare aralığı aşağıda, klasörde sadece iyi kareler var):
- s07 out/mot/s07.avi 1-30   # 30'dan sonra Anna kalkıp dönüyor, telefon kayboluyor
- s12 out/mot/s12.avi 1-30   # sonrası tüccarın eli bulanık, ikinci tüy kalem
- s15 out/mot/s15.avi 1-12   # sonra tüy kalem uçuyor, bulanık kağıt yüzün önünden geçiyor
- s25 out/mot/s25.avi 1-49   # temiz, yüz sabit
- s30 out/mot/s30.avi 1-49   # temiz, yüzler sabit
- s01 out/mot/s01.avi 1-49   # temiz (hafif hareket)
- s04 out/mot/s04.avi 1-49   # temiz (para çok az hareket ediyor)
- s05 out/mot/s05.avi 1-49   # temiz
- s28 out/mot/s28.avi 1-49   # temiz, paralar az dönüyor (ışık hareketi)
- s33 out/mot/s33.avi 1-49   # temiz
- s43 out/mot/s43.avi 1-49   # temiz
- s54 out/mot/s54.avi 1-40   # sonda adamın yanında fazladan el beliriyor
- s41 out/mot/s41.avi 1-49   # temiz; zincir kopmuyor, sadece kıvılcım (bulut kopmayı kurguda verebilir)
- s44 out/mot/s44.avi 1-49   # temiz
- s13 out/mot/s13_10.avi 1-16   # seed10: tokalaşma + kağıt geçişi temiz; 20'den sonra mavi cüzdan beliriyor (seed9 1-14 daha kötü)
- s46 out/mot/s46.avi 1-20   # sonra üstteki kağıt şeritleri lekeleniyor, koyu çatlak şekiller
- s49 out/mot/s49.avi 1-49   # temiz (banknot az)
- s15 seed10 da tüy kalemi 11. karede eritti -> seed9 1-12 kullanıldı.
Kısa kalanlar (s13 1 sn, s15 0.75 sn, s46 1.25 sn): bulut sahne görselinin üstünde kamera hareketiyle uzatsın veya klibi ilk saniyede kullanıp sabit görsele geçsin.
s41: zincir kopmuyor (sadece kıvılcım) -> kopma anını kurgu efektiyle ver.

## Süre
img s01 seed 21	45.7s
img s02 seed 21	14.1s
img s03 seed 21	40.0s
img s04 seed 21	42.0s
img s05 seed 21	40.0s
img s06 seed 21	40.8s
img s07 seed 21	15.6s
img s08 seed 21	14.1s
img s09 seed 21	39.6s
img s10 seed 21	37.6s
img s11 seed 21	40.8s
img s12 seed 21	39.9s
img s13 seed 21	39.5s
img s14 seed 21	42.7s
img s15 seed 21	41.8s
img s16 seed 21	42.0s
img s17 seed 21	16.1s
img s18 seed 21	38.6s
img s19 seed 21	15.9s
img s20 seed 21	39.4s
img s21 seed 21	14.5s
img s22 seed 21	41.1s
img s23 seed 21	14.5s
img s24 seed 21	41.1s
img s25 seed 21	42.7s
img s26 seed 21	41.9s
img s27 seed 21	16.1s
img s28 seed 21	40.5s
img s29 seed 21	40.1s
img s30 seed 21	38.5s
img s31 seed 21	14.3s
img s32 seed 21	40.6s
img s33 seed 21	15.6s
img s34 seed 21	40.9s
img s35 seed 21	15.6s
img s36 seed 21	39.3s
img s37 seed 21	38.9s
img s38 seed 21	39.8s
img s39 seed 21	39.5s
img s40 seed 21	15.7s
img s41 seed 21	39.1s
img s42 seed 21	15.6s
img s43 seed 21	15.8s
img s44 seed 21	39.4s
img s45 seed 21	15.7s
img s46 seed 21	15.5s
img s47 seed 21	14.3s
img s48 seed 21	14.2s
img s49 seed 21	15.5s
img s50 seed 21	39.4s
img s51 seed 21	39.8s
img s52 seed 21	15.7s
img s53 seed 21	38.4s
img s54 seed 21	38.8s
img s02 seed 22	40.1s
img s04 seed 22	38.4s
img s08 seed 22	14.3s
img s12 seed 22	16.0s
img s13 seed 22	38.6s
img s19 seed 22	38.6s
img s20 seed 22	39.6s
img s27 seed 22	39.7s
img s28 seed 22	38.2s
img s29 seed 22	14.2s
img s32 seed 22	15.7s
img s33 seed 22	14.7s
img s35 seed 22	14.6s
img s36 seed 22	14.5s
img s37 seed 22	40.8s
img s38 seed 22	14.4s
img s40 seed 22	40.8s
img s41 seed 22	42.1s
img s44 seed 22	46.9s
img s46 seed 22	14.8s
img s49 seed 22	41.7s
img s54 seed 22	16.7s
mot s07 seed 9 1280x704	305.8s
mot s12 seed 9 1280x704	301.6s
mot s13 seed 9 1280x704	301.9s
mot s15 seed 9 1280x704	302.2s
mot s25 seed 9 1280x704	302.1s
mot s30 seed 9 1280x704	302.4s
mot s01 seed 9 832x480	98.9s
mot s04 seed 9 832x480	100.6s
mot s05 seed 9 832x480	98.9s
mot s28 seed 9 832x480	100.9s
mot s33 seed 9 832x480	98.9s
mot s43 seed 9 832x480	98.8s
mot s54 seed 9 1280x704	302.6s
mot s41 seed 9 832x480	100.8s
mot s44 seed 9 832x480	100.8s
mot s46 seed 9 832x480	100.8s
mot s49 seed 9 832x480	99.2s
img s40_23 seed 23	43.8s
mot s13_10 seed 10 1280x704	305.8s
mot s15_10 seed 10 1280x704	309.2s
up img x4 (x4plus)	133,9s
up clips (animevideov3)	64,1s
