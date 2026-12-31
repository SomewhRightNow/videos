# TAIGA1 (Sibirya filmi) - EKRAN KARTI ISI (31.12.2026)
Bu dosyayi okuyan YEREL Claude Code oturumu (Windows, C:\Filmler, AMD RX 9070 XT) tek is yapar: Sibirya filminin EKSIK 3D sahnelerini Blender Cycles ile ekran kartinda cizip GitHub'a gondermek. Kurgu, ses, kapak bulutta. Kullanici Turkce konusur, kisa durum ver, ara adimlar icin izin sorma.

## GENEL KOMUT (kullanici "Sibirya filmine devam et" / "GENEL KOMUTU uygula" derse; istedigi kadar tekrar edebilir)
1. `git -C C:\Filmler\ws pull`
2. `<python> C:\Filmler\ws\kanal4\taiga1\gpu\duzelt.py` (daha once uygulandiysa kendisi "ZATEN UYGULANMIS" der ve hicbir seye dokunmaz)
3. gpu_isci.py calisiyor mu bak (gunluk.txt'nin son satiri son 10 dakikadan yeni mi). Calisiyorsa DOKUNMA; calismiyorsa arka planda baslat.
4. Kullaniciya uc satir soyle: duzeltme uygulandi mi, kac sahne kaldi, hata var mi (gunluk.txt'de HATA / GONDERILEMEDI). Baska hicbir sey yapma, yayin/yukleme yapma.

## DUZELTME 31.12 (kullanici "duzeltmeyi yap" derse, bir kez)
Insanlarin kumas dokusu Windows'ta bulunamadigi icin giysiler pembe/duz cikti. Yapilacak tek is:
`git -C C:\Filmler\ws pull` , sonra `<python> C:\Filmler\ws\kanal4\taiga1\gpu\duzelt.py`
gpu_isci.py'yi DURDURMA. Betik o an cizilen sahnenin bitmesini bekler (en cok birkac dakika), kumasi yanlis sahneleri siler; gpu_isci.py eksikleri bitirince onlari kendisi yeniden cizer. gpu_isci.py calismiyorsa (HEPSI BITTI yazip kapandiysa) yeniden baslat. Kullaniciya betigin son iki satirini soyle.

## Kullanicinin istegi (aynen uy)
- "En bastan yapma. Geriden donuk olarak tara. Eksik olan yerleri tamamla sadece. Ekran kartini cok yorma."
- Bu yuzden: biten sahne yeniden CIZILMEZ (betik bakar), sira filmin SONUNDAN basa dogrudur (bulut bastan sona gidiyor, ortada bulusulur), her kareden sonra kart dinlendirilir, ayni anda TEK Blender calisir.

## Adimlar
1. Paket: `git clone -b gpu-in-taiga1 --single-branch --depth 1 https://github.com/SomewhRightNow/videos C:\Filmler\taiga_paket`
   Dal henuz yoksa bulut hala yukluyor demektir: 2 dakikada bir yeniden dene (en cok 40 dk).
2. Kur ve calistir (Python: `C:\Filmler\comfy\ComfyUI_windows_portable\python_embeded\python.exe`, yoksa sistemdeki Python 3.10+):
   `<python> C:\Filmler\taiga_paket\kur.py`      -> C:\Filmler\taiga kurulur (Blender 5.2.5 zip ~406 MB indirilir, kutuphaneler, dosyalar)
   `<python> C:\Filmler\taiga\gpu_isci.py dene`  -> tek kare: ekran karti (HIP) goruluyor mu, kare suresi kac sn, goruntu dogru mu. Cikan C:\Filmler\taiga\shm\deneme.png dosyasina BAK: karli gece, isikli kulube olmali.
   `<python> C:\Filmler\taiga\gpu_isci.py`       -> butun eksikler, arka planda calistir (saatler surebilir). Durum: C:\Filmler\taiga\gunluk.txt
3. Betik her biten sahneyi `gpu-taiga1` dalina kendisi gonderir (sahne basina bir mp4). Gonderim hata verirse (parola penceresi vb.) bir kez elle `git -C C:\Filmler\taiga\cikti push origin gpu-taiga1` dene, betik sonraki sahnede yine dener.
4. Kesilirse ayni komutu yeniden ver: kaldigi yerden devam eder. Durdurmak icin: C:\Filmler\taiga\dur.txt adinda bos dosya olustur (o anki sahne bitince durur).
5. Bitince kullaniciya "bitti" de, gunluk.txt'deki kare surelerini soyle. C:\Filmler\taiga ve C:\Filmler\taiga_paket klasorlerini bulut "aldim" demeden silme.

## Ayar (gpu_isci.py basinda)
- DINLEN = 0.6 : her kareden sonra, o karenin suresinin %60'i kadar bekleme. Kullanici "bilgisayar kasti / fan cok ses yapti" derse 1.2 yap. "Hizlandir" derse 0.2.
- HIP gorulmezse: Adrenalin surucusunu guncellemek gerekir, kullaniciya bunu soyle; ISLEMCIYLE CIZMEYE GECME.
