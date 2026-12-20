> **20.12: SIRADAKİ GPU İŞİ = flight1dub (çok dilli dublaj, ~15-20 dk) -> kanal4/flight1/DUB_GPU_JOB.md**
> **15.12: sıradaki GPU işleri (HANDOFF.md en üst): 1) teeth1 (yeni kanal ilk Short, ÖNCELİKLİ, ~30-40 dk) 2) talk1 (ilk konuşan animasyon; önce KONUŞAN KARAKTER kurulumu).**

# GPU İŞÇİSİ (kullanıcının Windows bilgisayarı, AMD RX 9070 XT 16 GB, Vulkan) — 01.12
Bu dosyayı okuyan YEREL Claude Code oturumu (Windows, klasör C:\Filmler) tek iş yapar: bulut oturumunun hazırladığı
animasyon işinin GÖRSELLERİNİ ve HAREKETLİ KLİPLERİNİ ekran kartıyla üretip GitHub'a göndermek. Kurgu/ses/kontrol bulutta.
Kullanıcı Türkçe konuşur; kısa Türkçe durum ver. Ücretli servis yok, hesap/şifre isteme.

## 1. Kurulum (bir kez, ~20 GB)
- Depo: `git clone -b workspace --single-branch https://github.com/SomewhRightNow/videos C:\Filmler\ws` (varsa `git -C C:\Filmler\ws pull`).
- stable-diffusion.cpp Windows **Vulkan** sürümü: github.com/leejet/stable-diffusion.cpp/releases -> en yeni `sd-*-bin-win-vulkan-x64.zip` -> C:\Filmler\sdcpp\ (içinde sd.exe / sd-cli.exe olabilir; adını not et).
  AMD sürücüsü güncel olmalı (Adrenalin). Test: `sd-cli --help` ve küçük bir txt2img.
- Modeller -> C:\Filmler\models\ (curl.exe -L ile; HF 429 verirse 2 dk bekle tekrar dene):
  - zimg\zimage-Q8_0.gguf  : https://huggingface.co/leejet/Z-Image-Turbo-GGUF  (16 GB kartta Q8_0 seç; yoksa z_image_turbo-Q4_K.gguf)
  - zimg\qwen3-4b-Q4_K_M.gguf : https://huggingface.co/unsloth/Qwen3-4B-GGUF/resolve/main/Qwen3-4B-Q4_K_M.gguf
  - flux\ae.safetensors (FLUX.1 VAE; Comfy-Org Z-Image/Lumina repackaged repolarında split_files/vae/ae.safetensors)
  - wan\ti2v5b-Q8_0.gguf : https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF (Q8_0; yoksa Q5_K_M)
  - wan\umt5-Q8_0.gguf   : https://huggingface.co/city96/umt5-xxl-encoder-gguf (Q8_0)
  - wan\taew2_2.safetensors : https://raw.githubusercontent.com/madebyollin/taehv/main/safetensors/taew2_2.safetensors
  - wan\lora\turbo.safetensors : https://huggingface.co/hum-ma/Wan2.2-TI2V-5B-Turbo-GGUF/resolve/main/Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors
  - wan\wan2.2_vae.safetensors (GPU'da tam VAE daha kaliteli): https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/vae/wan2.2_vae.safetensors

## 2. İş (job) formatı
Bulut, `ws\<iş>\` klasörüne şunları koyar: `scenes.py` (S = {sahne: prompt}, M = {sahne: hareket prompt'u}), `style.txt`, `job.json`
(`{"w":1280,"h":736,"steps":8,"seed":11,"vid_w":832,"vid_h":480,"frames":49}`; yoksa bu varsayılanlar). Sıradaki iş: HANDOFF.md'de 'GPU İŞİ BEKLİYOR: <iş>'.
Python yoksa: python.org Windows sürümü (sadece prompt okumak için; `python -c "from scenes import S,M; ..."`).

## 3. Üretim
- Görsel (her S anahtarı): `sd-cli --diffusion-model zimg\zimage-*.gguf --vae flux\ae.safetensors --llm zimg\qwen3-4b-Q4_K_M.gguf -p "<S[k]>. <style.txt>" -W <w> -H <h> --steps <steps> --cfg-scale 1.0 --seed <seed> -o out\img\<k>.png`
- Hareket (her M anahtarı, başlangıç karesi = out\img\<k>.png): `sd-cli -M vid_gen --diffusion-model wan\ti2v5b-*.gguf --vae wan\wan2.2_vae.safetensors --t5xxl wan\umt5-*.gguf --lora-model-dir wan\lora -i out\img\<k>.png -p "2D cartoon animation, <M[k]>, smooth consistent motion, same characters, same art style<lora:turbo:1>" --cfg-scale 1.0 --sampling-method euler --flow-shift 5.0 --steps 4 -W <vid_w> -H <vid_h> --video-frames <frames> --seed 9 -o out\mot\<k>.avi`
  (Görsel 1280x736 ise hareket için önce 832x480'e küçült: ffmpeg yoksa sd-cli'nin kendi -W/-H'si başlangıç karesini ölçekler.)
- YÜZ KAYMASI (04.12 wif2 bulgusu): KİŞİLİ hareket kliplerini 832x480 yerine Wan2.2 TI2V'nin doğal çözünürlüğü **1280x704 + `--vae-tiling`** ile üret (başlangıç karesi 1280x736'dan ortadan kırpılır; ~5 dk/klip). 832x480'de turbo'suz/tam VAE ile bile 11 kişili klibin 8'inde yüz kaydı; 1280x704'te sabit. Bu klipler -s 2 büyütülür (2560x1408). Nesne sahneleri 832x480 kalabilir. Büyütülmüş JPG'leri kalite 95 ile yeniden kaydet (araç q100 yazıyor, 3 kat büyük; PSNR 46 dB).
- ESRGAN MODEL NOTU (09.12 money): `realesrgan-x4plus` SADECE `-s 4` ile çalışır (-s 2 karoları parçalıyor); 2x gerekiyorsa x4 + alan küçültme. Gerçek arşiv filminde x4plus çok bulanık kaynakta (1930lar haber filmi) yüz/yazı UYDURUR -> her klibi 3 karede tam ölçekte kontrol et, uyduruyorsa Lanczos + hafif keskinleştirme kullan (C:\Filmler\gpu_scripts\money_soft.py, qc_money.py).
- YATAY UYDURMA (05.12 mu5): 1280x704'te Wan sahneye OLMAYAN nesne/kişi ekledi (elde telefon/kumanda, kapıdan çocuk, yüz değişimi, pembe ışık lekesi; dikey 704x1280'de yoktu). Hareket prompt'u TEK yavaş hareket + 'stays still/in place' + negatife 'phone, object in hands, person, people, face change' ekle; her klibi 4 karede kontrol et, bozuksa 2 seed dene. PowerShell'de `foreach ($j in $J)` KULLANMA (büyük/küçük harf aynı değişken, liste ezilir).
- KONFETİ + TOP (06.12 hm1): yatay Wan stadyum/kutlama sahnelerine kendiliğinden konfeti ekliyor -> NegX ', confetti, particles' standart. Top fiziği tutmuyor (top havada asılı kalır, oyuncu düşer): top sahnesini bilerek DONMUŞ AN (bullet-time: 'time is frozen, everything hangs still in mid-air, only the camera slowly dollies in') yaz; w03_r 1-40 temiz çıktı. Gerçek armayı AI çizemez (sahte arma/marka logosu üretir): forma tarifinde 'plain ... with no logo, no crest, no badge' şart, gerçek arma bulutta ESPN'den eklenir. Seçilen görseller out/picks.txt ile <k>.jpg olarak büyütülür (gpu_scripts/up_anim.ps1).
- HER İŞTE (kullanıcı 01.12 'başlar bulanık'): görseller bitince `realesrgan-ncnn-vulkan -n realesr-animevideov3 -s 4 -f jpg` ile out\up\ (sahneler) ve her .avi'nin kareleri (ffmpeg yoksa bulut çıkarır) -s 2 ile out\clips\<k>\ — bölüm 6'daki araç. Bulut bunları doğrudan kullanır.
- Her adımın süresini out\times.txt'ye yaz (platform ölçümü).

## 4. Gönderim (medya workspace'e girmez!)
`ws` içinde: `git checkout --orphan gpu-<iş>` -> sadece out\img, out\mot, out\times.txt ekle -> commit -> `git push -f origin gpu-<iş>` -> `git checkout workspace`.
Sonra HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-<iş> (<süre>)' satırı ekle, workspace'e push. Kullanıcıya 'bitti' de. Bulut oturumu dalı çekip kurguyu yapar.

## 5. Temizlik (kullanıcı 01.12: PC'nin yeri dolmasın)
Gönderim başarılı olunca (git push OK) o işin `out\` klasörünü SİL. Bilgisayarda kalıcı olan sadece sdcpp\, models\ (~20-25 GB, bir kez) ve ws\ (küçük).
Kullanıcı tümden kaldırmak isterse: C:\Filmler klasörünü silmesi yeter (sistemde başka iz yok).

## 6. BÜYÜTME (UPSCALE) İŞİ — 'sıradaki GPU işi' HANDOFF'ta 'GPU UPSCALE BEKLİYOR: <iş>' ise
- Araç (bir kez): github.com/xinntao/Real-ESRGAN/releases -> `realesrgan-ncnn-vulkan-*-windows.zip` -> C:\Filmler\esrgan\ (AMD'de Vulkan ile çalışır; models\ içinde realesr-animevideov3-x2/x3/x4 var).
- Girdi: `git fetch origin gpu-in-<iş>` -> `git worktree add C:\Filmler\up_<iş> origin/gpu-in-<iş>` (in\img\*.png, in\clips\<k>\f_*.jpg).
- Sahneler: `realesrgan-ncnn-vulkan.exe -i in\img -o out\img -n realesr-animevideov3 -s 4 -f jpg` (çıktı ~5120 genişlik jpg).
- Klip kareleri (her klasör): `realesrgan-ncnn-vulkan.exe -i in\clips\<k> -o out\clips\<k> -n realesr-animevideov3 -s 2 -f jpg`.
- Gönder: out\ klasörünü orphan dal `gpu-hd-<iş>`'e commit + `git push -f origin gpu-hd-<iş>`; HANDOFF'a 'GPU UPSCALE HAZIR: gpu-hd-<iş>' yaz, workspace push; worktree'yi ve out\'u sil. Kullanıcıya 'bitti' de.
- YENİ (12.12) HAREKET AKTARIMI + SeedVR2: sd.cpp yanında ComfyUI (AMD ROCm) kurulur; Wan2.2-Animate (GGUF Q4_K_M) ile gerçek maç hareketi karaktere aktarılır, SeedVR2 ile klipler büyütülür. Kurulum/ayar: kanal1_anim/mbp_emirates/GPU_JOB.md bölüm 3-4, araç listesi REFS.md 'SİNEMATİK / ANİMASYON KALİTE ARAÇLARI'.

## ComfyUI + Wan2.2-Animate (hareket aktarımı) — kuruldu 12.12
- C:\Filmler\comfy\ComfyUI_windows_portable (v0.48 AMD portable, torch 2.9.1+rocm7.2.1). Başlat: `PYTHONIOENCODING=utf-8 PYTHONUTF8=1 python_embeded/python.exe -s ComfyUI/main.py --windows-standalone-build --reserve-vram 3 --listen 127.0.0.1 --port 8188` (UTF-8 bayrakları ŞART: Türkçe Windows konsolunda cp1254 hatasıyla çöküyor).
- Modeller: unet/Wan2.2-Animate-14B-Q4_K_M.gguf, text_encoders/umt5_xxl_fp8_e4m3fn_scaled, vae/wan_2.1_vae, clip_vision/clip_vision_h, loras/lightx2v_I2V_14B_480p rank64. Node: ComfyUI-GGUF, KJNodes, controlnet_aux, SeedVR2.
- Betik: C:\Filmler\gpu_scripts\animate.py <ref> <pose.mp4> <prefix> <seed> (API; ANIM_W/ANIM_H/ANIM_P/ANIM_NEGX env). Core WanAnimateToVideo Move modu, 6 adım cfg1 shift8, 33 kare ~11 dk.
- DERSLER: Move modu referansın ARKA PLANINI korur -> referansı hedef zeminde (stadyum) çiz. Top için istem 'single football that stays on the grass at his feet' + negatif 'floating ball, two balls'. Sürücü oyuncu sırtı dönükken kafa dönüşünde yüz kafanın arkasına geçebiliyor -> kare kare QC. Uzunluk 4n+1; iskeletin boş karelerini kes.
- RAM: ComfyUI ~14 GB tutar -> sd.cpp (Z-Image/Wan) ile AYNI ANDA çalıştırma; önce ComfyUI'yi kapat.
- SeedVR2 AMD'de çalışıyor ama çok yavaş (21 kare VAE kodlama 6.5 dk) -> büyütmede ESRGAN.

## 12.12 mbp_emirates hata analizi (kullanıcı: 'top büzülüyor, taraftar bulanık, Mbappé kafası 2 tane')
- Bulanık tribün nedeni: istemlerde 'crowd blur' + stil bloğunda 'shallow depth of field with creamy bokeh'. Düzeltme: 'packed stands full of sharply detailed individual fans, crisp crowd' + 'deep focus, no bokeh, no background blur', 1920x1104 doğal üretim (~100 sn/görsel) -> tribün net çıktı (gpu_scripts/mbph_prompts2.json, gen_mbph.py ZW/ZH/ZP env).
- Top boyu değişmesi + çift kafa: en kötüsü h16 Wan-Animate klibi (top kare kare büyüyüp küçülüyor, bacak toptan geçiyor, 8-12. karelerde kafa bozuk) -> bu tür klip KULLANILMAZ. Wan i2v istemine 'ball keeps exactly the same size, only one ball, each person appears once' + negatif 'two heads, duplicate person, shrinking/growing ball, ball passing through leg' eklendi (mot_mbph.py).
- Kalabalık kutlama sahnelerinde (h18) oyuncular Mbappé'ye benziyordu -> her oyuncuya farklı saç tarifi.
- Kullanıcı yeniden üretimi durdurdu (12.12); iş yarım, devam ettirilmedi.

## KONUŞAN KARAKTER (InfiniteTalk, ComfyUI) — kurulum bir kez (15.12, ~22 GB indirme)
Kullanıcı 15.12: 'animasyonlarda konuşuyorlar, diyalog var, diyaloğa göre bir şeyler oluyor; bizde yok'. Hat: bulut sesi+zamanlamayı
(_engine/talk/dialogue.py) hazırlar, PC ComfyUI'nin YERLEŞİK InfiniteTalk düğümüyle ağız-ses uyumlu, iki kişilik konuşan klipleri üretir.
- ComfyUI güncel olmalı (WanInfiniteTalkToVideo düğümü yerleşik; yoksa update\update_comfyui.bat).
- Eklenti: `xcopy /E /I C:\Filmler\ws\_engine\comfy_nodes\srn_talk C:\Filmler\comfy\ComfyUI_windows_portable\ComfyUI\custom_nodes\srn_talk`
  (iki konuşmacının tam uzunluktaki izlerini PARALEL hizalayan 'WanInfiniteTalkToVideoPara'; çekirdek düğüm 1. kişiyi bitirip 2.'yi başlatıyor -> karşılıklı diyalog olmaz).
  Başlatınca konsolda `srn_talk: WanInfiniteTalkToVideoPara loaded` görünmeli.
- Modeller -> ComfyUI\models\ (curl.exe -L -o):
  - unet\wan2.1-i2v-14b-480p-Q4_K_M.gguf (11.3 GB): https://huggingface.co/city96/Wan2.1-I2V-14B-480P-gguf/resolve/main/wan2.1-i2v-14b-480p-Q4_K_M.gguf
  - model_patches\wan2.1_infiniteTalk_multi_fp16.safetensors (5.1 GB): https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/model_patches/wan2.1_infiniteTalk_multi_fp16.safetensors
  - model_patches\wan2.1_infiniteTalk_single_fp16.safetensors (5.1 GB): https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/main/split_files/model_patches/wan2.1_infiniteTalk_single_fp16.safetensors
  - audio_encoders\wav2vec2-chinese-base_fp16.safetensors (0.2 GB): https://huggingface.co/Kijai/wav2vec2_safetensors/resolve/main/wav2vec2-chinese-base_fp16.safetensors
  - ZATEN VAR (Animate kurulumu): text_encoders\umt5_xxl_fp8_e4m3fn_scaled, vae\wan_2.1_vae, loras\lightx2v I2V 480p rank64. Dosya adı farklıysa betiğe ortam değişkeniyle ver:
    `set TALK_LORA=<lora adı>` / `TALK_TE` / `TALK_VAE` / `TALK_UNET` / `TALK_AENC`.
- Çalıştırma: iş klasöründe `python C:\Filmler\ws\_engine\talk\talk_gpu.py .` (sadece standart kütüphane; ComfyUI'nin python_embeded'i de olur). Çıktı out\talk\<çekim>.mp4 (sesli, 25 fps).
  Ayar: 81 karelik pencere (3.24 sn), 9 kare bağlamla zincir; 6 adım, cfg 1, lightx2v. Grafik bulutta ComfyUI ile doğrulandı (15.12).
- RAM: ComfyUI açıkken sd-cli çalıştırma (önce görseller sd-cli ile, sonra ComfyUI).
- MASKE KURALI: iki kişilik çekimde 1. konuşmacı maskesi = sol yarı (dialog.json 'split'/'boxes'); görselde karakterler maskeyle AYNI tarafta olmalı, yoksa ağızlar karışır.
- Seçenek (henüz denenmedi): LTX-2.5 (Lightricks, açık ağırlık, görüntü+sesi BİRLİKTE üretir, diyalog dahil; 22B, üretici 32 GB fp8 diyor) -> 16 GB'ta GGUF Q4 + ComfyUI 'video_ltx2_5_i2v' / 'video_ltx_2_audio_to_video' şablonları; bizim sesimizle (A2V) dudak uyumu denenebilir. LongCat-Video-Avatar 1.5/1.6 (çoklu ses akışı, Whisper kodlayıcı) GGUF ComfyUI: vantagewithai/LongCat-Video-Avatar-1.5-GGUF-ComfyUI.
