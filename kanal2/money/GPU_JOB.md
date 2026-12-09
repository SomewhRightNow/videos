# GPU İŞİ: money (finans kanalı video 1 "Where Did All The Money Come From?") — CİLALAMA (kullanıcı 09.12)
PC işçisi (GPU_WORKER.md genel kurallar) şunları yapar; video işleme/kurgu YOK, sonuçları GitHub'a gönderir.

## 0. Araçlar (yoksa bir kez kur, ücretsiz)
- ffmpeg: `winget install Gyan.FFmpeg` (yeni terminal aç).
- Blender 5.2 LTS Windows portable zip: https://www.blender.org/download/ -> C:\Filmler\blender\ (blender.exe). AMD için sürücü güncel (HIP).
- Real-ESRGAN ncnn Vulkan zaten C:\Filmler\esrgan\ (yoksa GPU_WORKER.md bölüm 6). Model: **realesrgan-x4plus** (gerçek görüntü; anime modeli DEĞİL).

## 1. Arşiv klipleri netleştirme (kamu malı Internet Archive filmleri, 1930-60'lar, düşük çözünürlük)
- `ws\kanal2\money\film\assets\clips_src\dl.sh` içindeki 9 dosyayı `curl -L -o <ad> https://archive.org/download/<yol>` ile C:\Filmler\money_src\ içine indir.
- `ws\kanal2\money\film\logs\clips.py` içindeki CLIPS listesindeki 14 parçayı (dosya, başlangıç sn, süre) çıkar:
  `ffmpeg -ss <ss> -i <dosya> -t <süre> -vf "yadif,setsar=1,fps=24" -q:v 2 in\<key>\f_%05d.png`
- Her klasörü büyüt: `realesrgan-ncnn-vulkan.exe -i in\<key> -o out\clips\<key> -n realesrgan-x4plus -s 2 -f jpg`
  (çıktı ~1280-1440 yükseklik; daha büyükse sorun değil, bulut 2560x1440'a oturtur). Bir klasörden 3 kareyi aç, yüz/yazı bozulması var mı bak; varsa out\QC.md'ye yaz.

## 2. Blender altın kasası (3D sahne) GPU render, yüksek kalite
- `C:\Filmler\blender\blender.exe -b -P ws\kanal2\money\film\blender\gold_vault.py -- C:\Filmler\money_out\gold3d 2560 1440 256`
  ÖNCE ortam değişkeni: `set SRN_GPU=1` (aynı terminalde). Çıktı 115 kare JPG -> out\gold3d\. Konsolda 'GPU backend HIP' görünmeli; görünmüyorsa CPU'ya düşmüştür, out\QC.md'ye yaz ve 1440 yükseklik + 128 örnekle yine de bitir.

## 3. Gönder
`ws` içinde orphan dal `gpu-money`: sadece out\clips, out\gold3d, out\QC.md, out\times.txt -> commit -> `git push -f origin gpu-money` -> `git checkout workspace`.
HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-money (<süre>)' ekle, workspace push. Kullanıcıya 'bitti' de. Sonra out\, in\, money_src\ sil.
