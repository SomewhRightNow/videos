# TAIGA3: 14B ile IKINCI DENEME, daha dusuk guc (4 klip x 2 ayar = 8 klip, her biri 2 sn)
Neden: ilk denemede (gpu-taiga2) 14B cok gercekciydi ama icerigi degistirdi. ComfyUI 'denoise' gurultu orani degildir:
shift 5 ile 0.45 -> ilk gurultu 0.83, 0.65 -> 0.93 (sahne neredeyse bastan cizilmis). Bu denemede 0.25 -> 0.63, 0.35 -> 0.74.
Istemlerde kisi sayisi, donem ve kiyafet rengi tek tek yazildi. Kaynak klipler ve tohumlar ayni: sonuc ilk denemeyle dogrudan karsilastirilir.
Helikopterin pervanesi kaynakta BILEREK yok; sonradan 2D katman olarak eklenecek. Pervane yok diye hata sayma, uydurulmus pervane varsa yaz.

1. Yeni model INDIRME: ilk denemedeki 14B dosyalari yeter. Baska GPU isi calisiyorsa bitmesini bekle.
2. ComfyUI'yi ilk denemedeki komutla baslat. Onceligi 'Idle' YAPMA: gecen sefer adim basi sure ~67 sn'den ~200 sn'ye cikti (neden kesin degil). PC kasarsa 'BelowNormal' dene.
3. Bu klasorde: set FFMPEG=<ffmpeg.exe yolu> ; python gercekci_gpu.py .     (once 14b25, sonra 14b35; biten klibi atlar, kaldigi yerden surer)
   Beklenen: klip basi ~8 dk, toplam ~1 saat 10 dk. Bir klip 25 dakikayi gecerse ya da bellek hatasi olursa dur, nedenini out\not.txt'ye yaz.
4. Her klipten sonra: git add -f out ; git commit -m "taiga3 deneme" ; git push origin HEAD:gpu-taiga3
5. out\not.txt: her klip icin tam boy karelere bakarak yaz -> kisi sayisi ayni mi (g3 4, r4 5, d8 3, w1 1), kiyafet/baslik ayni mi, klip icinde renk/yuz degisiyor mu,
   olmayan nesne var mi, eller ve yuzler duzgun mu, yuruyus dogal mi, 3D/plastik gorunum ne kadar kalmis.
6. Bitince ComfyUI'yi kapat. Filmin tamamini BASLATMA; bu dalda baska is yok. C:\Filmler\taiga ve taiga2 klasorlerini SILME.
