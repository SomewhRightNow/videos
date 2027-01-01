# TAIGA4: UZUN KLIP + HELIKOPTER denemesi (5 klip, 8 parca)
taiga3 sonucu secildi: insanlarda 14b35, kucuk/ust uste kisilerde 14b25. Simdi iki soru var:
(1) 5 saniyelik sahnede parcalarin ek yeri gorunuyor mu, kisiler ayni kaliyor mu? (2) helikopterde uydurma pervane ve yazi bitti mi?
Yontem: her parca bir oncekinin SON 9 karesini gurultu maskesiyle sabit tutarak baslar. Betik bunu kendi yapar.

| klip | ayar | is |
|---|---|---|
| w1 | 14b25 | helikopter, kaynakta saydam pervane VAR (1 parca) |
| w1m | 14b25 | ayni sahne, pervane bolgesindeki gok maskeyle korunuyor (1 parca); pervane bilerek yok, sonradan eklenecek |
| g3 | 14b25 | yeni istem: soluk koyu pantolon, orgu bere (1 parca) |
| r4 | 14b35 | 130 kare = 49'luk 3 parca, ek yerleri kare 49 ve 89 |
| d8 | 14b35 | 116 kare = 81'lik 2 parca, ek yeri kare 81; ilk 48 karesi ayrica buyutme modeliyle 2560x1408 (_hd) |

1. Yeni model INDIRME. Baska GPU isi calisiyorsa bitmesini bekle.
2. ComfyUI'yi onceki denemedeki komutla baslat (oncelik Normal).
3. Bu klasorde: set FFMPEG=<ffmpeg.exe yolu> ; python gercekci_gpu.py .     Yarida kalirsa AYNI komut kaldigi parcadan surer (ara klasoru; onu gonderme, silme).
   Betik her parcadan sonra ComfyUI bellegini bosaltir. Gecen sefer sure klip basina 4 dk'dan 17 dk'ya cikmisti; bosaltinca 4-8 dk'da kaliyor mu, not.txt'ye yaz.
   Tahmin: parcalar 4-8 dk'da kalirsa toplam ~45-80 dk; yavaslama surerse 2-2,5 saat.
4. d8'de bellek hatasi olursa: is.json'da d8 icin "parca": 81 -> 49 yap, ara\d8_14b35 klasorunu sil, ayni komutu tekrar calistir, not.txt'ye yaz.
   Bir 49'luk parca 25 dk'yi, 81'lik parca 45 dk'yi gecerse dur ve nedenini yaz. "BUYUTME MODELI YOK" cikarsa sorun degil, atla.
5. Her klipten sonra: git add -f out ; git commit -m "taiga4 deneme" ; git push origin HEAD:gpu-taiga4
6. out\not.txt (tam boy karelere bakarak):
   - r4 kare 46-52 ve 86-92, d8 kare 78-84: renk/isik sicramasi, titreme, kisi ya da kiyafet degisimi var mi? Ilk ve son kare yan yana: ayni insanlar mi, renk kaymis mi?
   - w1 ve w1m: uydurma pervane, havada leke, kuyrukta yazi, mavi/gunesli gok, bere mi basortusu mu? w1m'de korunan gok bolgesinin kenari belli oluyor mu? Hangisi daha iyi?
   - g3: kisi sayisi 4 mu, pantolon rengi, canta bez gibi mi? d8: yasli kadin yasli mi, _hd daha keskin mi, yapay cizgi var mi?
7. Bitince ComfyUI'yi kapat. Filmin tamamini BASLATMA. C:\Filmler\taiga, taiga2, taiga3 klasorlerini SILME.
