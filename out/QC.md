# money (finans video 1) — GPU CİLALAMA QC (09.12.2026, RX 9070 XT)

## Araçlar
- ffmpeg 9.1 (winget Gyan.FFmpeg), Blender 5.2.5 portable (C:\Filmler\blender), Real-ESRGAN ncnn Vulkan (realesrgan-x4plus).

## 1. Arşiv klipleri -> out/clips/<key>/f_00001.jpg.. (24 fps, 1920x1440 4:3, JPG q95)
### İş tanımından iki sapma
- **`realesrgan-x4plus -s 2` BOZUK**: x4plus'ın x2 ağırlığı yok; ncnn aracı -s 2 ile karoları yanlış diziyor (test edildi, görüntü parçalı çıkıyor). Bunun yerine **x4 büyütüp alan ortalamasıyla 1440 yüksekliğe küçültüldü** (daha temiz sonuç).
- Kaynaklar 720x480 anamorfik (SAR 8:9) / 640x480: kareler **doğru en-boyla (640x480 = 4:3)** çıkarıldı (`scale=ih*dar:ih`); iş tanımındaki komut 3:2 basık kare verirdi.
- 1,2 GB'lık darphane filmi (gov.usmint.money.story.mpeg) indirilmedi; papernote'un 4 sn'si doğrudan archive.org'dan doğru konumla okundu. Klip listesinde kullanılmayan gov.frb.fr62.02 ve gov.frb.pa.today (1,6 GB) ile 1933-11-06 Gold Rush indirilmedi.

### Klip başına sonuç (her klipten 3 kare tam ölçekte + kareden kareye titreme ölçümü)
x4plus çok bulanık kaynaklarda (1933 haber filmleri) detay UYDURUYOR: insanlar yağlı boya lekelerine dönüyor, lekeler her karede şekil değiştiriyor (titreme kaynağın 2 katı), yazılarda harf değişiyor. Bu kliplerde model KULLANILMADI: **YUMUŞAK** = Lanczos 1440 + hafif keskinleştirme (doğal arşiv görünümü, uydurma yok).

Titreme = x4plus'ın kareden kareye farkı / Lanczos'unki (1,0 = kaynak kadar sabit).

| klip | kaynak | kare | yöntem | titreme | not |
|---|---|---|---|---|---|
| vaultdoor | Usingthe1947 149,5 sn | 180 | **x4plus** | 1,22 | kasa kapısı mekanizması belirgin şekilde net, temiz |
| loan | Usingthe1947 222 sn | 240 | **x4plus** | 1,44 | ofis + konuşan adam temiz; panjur çizgilerinde hafif kırıklık (küçük) |
| papernote | darphane filmi 307 sn | 96 | **x4plus** | 1,10 | 'Twenty Dollars' yazısı doğru, hafif iyileşme |
| nomoney | 1933 Bank Bill 30 sn | 72 | **x4plus** | 1,83 | 'WHAT HAVE YOU / We will take Any' yazı kartı keskin ve harfler DOĞRU; titreme sayısı keskin kenardan. Sabit kart: bulut istersen tek kareyi dondurarak kullan |
| computers | St. Louis Fed 352 sn | 144 | **x4plus** | 1,17 | bilgisayar odası temiz |
| goldpour | St. Louis Fed 72,6 sn | 31 | **x4plus** | 1,02 | altın paralar, hafif iyileşme, uydurma yok |
| treasury | 1933 Treasury 13 sn | 192 | **YUMUŞAK** | 2,08 | x4plus işçileri yağlı boya lekesine çeviriyor, kafalar her karede şekil değiştiriyor (yarım boy girişle de denendi, olmadı) |
| bankrun | 1933 Bank Bill 56,5 sn | 144 | **YUMUŞAK** | 1,22 | kalabalık ve polis yüzleri lekeleniyor |
| teller | WhatIsMo1947 528 sn | 192 | **YUMUŞAK** | 1,12 | veznedarın yüzü maske gibi kararıyor (97. kare) |
| ledger | Usingthe1947 68 sn | 216 | **YUMUŞAK** | 1,38 | **YAZI BOZULMASI**: 'BALANCE' -> 'BALAMCE', 'DEPOSITS' -> 'OEPOSITS' ('Account No. 28461' doğruydu) |
| dollars | St. Louis Fed 11 sn | 86 | **YUMUŞAK** | 1,58 | banknot gravürü ve 'THE UNITED STATES' yazısı uydurma desene dönüyor (84. kare) |
| cashmachines | St. Louis Fed 208 sn | 156 | **YUMUŞAK** | 1,56 | para tabakaları yağlı boya lekesi |
| shred | St. Louis Fed 278 sn | 84 | **YUMUŞAK** | 1,05 | 43. karede uydurma düz leke |
| counting | St. Louis Fed 282,5 sn | 96 | **YUMUŞAK** | 1,07 | 20$'daki Jackson portresi bloklara bölünüyor |

Özet: 6 klip x4plus (1947 filmleri + temiz Fed çekimleri), 8 klip YUMUŞAK. Kare adları f_00001.jpg.. (24 fps), hepsi 1920x1440; bulut 2560x1440 kadraja ortalayıp yan boşlukları kendi tasarımıyla doldurur. Yumuşak klipler bulutun eski 1280x960 hazırlığından biraz daha temiz ama mucize yok: bu kaynaklar 1933 haber filmi kalitesinde. Bulut isterse YUMUŞAK kliplere film greni ekleyebilir (netlik algısı artar, yapay görünmez).

## 2. Blender altın kasası -> out/gold3d/f_0001.jpg..f_0115.jpg
- 115 kare, 2560x1440, 256 örnek + denoise, Cycles **GPU backend HIP** (RX 9070 XT; betik işlemcinin dahili Radeon GPU'sunu da açtı), 2910 sn (~25 sn/kare; aynı anda ESRGAN da çalıştı).
- Kontrol: 1, 22, 60, 115. kareler tam çözünürlükte — gürültü/ateşböceği yok, kenarlar net, yansımalar ve odak kayması (rack focus) düzgün, son 1 sn sabit duruş var. Sorun yok.
- Not: gelecek işlerde sadece ayrı ekran kartını kullanmak (dahili GPU'yu kapatmak) biraz hızlandırabilir.

## Süre
Toplam ~60 dk duvar saati: Blender 48,5 dk ile ESRGAN (14 klip, 1929 kare, 48,9 dk) aynı anda çalıştı; indirme + kurulum ~5 dk (ayrıntı times.txt). Toplam çıktı: out/clips 769 MB, out/gold3d 43 MB.
