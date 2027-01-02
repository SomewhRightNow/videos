# swing2: Burj Khalifa dev salıncak (seri 2, The World Amazes)
- Tek çekim, kesme yok, 37,5 sn, 900 kare. Zincir 791 m, askı 800 m, hat: 345° yönünde, kulenin 100 m batısı (koridor.py: en dar yerde 51 m boşluk).
- Tepeler: 44, 129, 251, 417, 609, 828 (= bina boyu, başını arkaya çevirip Burj'un ucunu görür), 1.339 m, sonra düşüş.
- Veri: OSM (ODbL) 37 bin bina + Burj katmanları, yollar, göl; Sentinel-2 28.12.2026 (uzak zemin, gölge temizli). Araç/ayakkabı/binici swing1/yedek.
- YUFFLO (02.01 kullanıcı: genellikle POV, ara ara görünsün, tam yüz sonda): son_yuz.py + ek.sh -> ek/ ; a=187-241 arkadan, b=442-502 yandan, son=882-962 yüz; kamera başın saçından çıkıp girer, kesme yok. Ensesi dolu baş: rider/kafa.py -> bas3.blend
- Sıra: overpass json -> sehir2.py -> tci2 + uydu.py -> kur.py -> onizle.sh -> ciz2.sh -> kurgu2.py
