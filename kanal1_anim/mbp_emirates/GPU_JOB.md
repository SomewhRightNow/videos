# GPU İŞİ: mbp_emirates (12.12) — Mbappé'nin Emirates gecesi, DİKEY 9:16 animasyon. Önce ../../GPU_WORKER.md, sonra BU dosya.
Kullanıcı 12.12: "Mbappé'nin kaydığı yer gibi hareketli şeyleri animasyonla yapabilecek kıvama gel". YENİ: Wan2.2-Animate ile GERÇEK hareket aktarımı (s07).

## Girdiler
- `kanal1_anim/mbp_emirates/scenes.py` (S 12 görsel, M 7 i2v hareket, A 1 hareket aktarımı) + `style_3d.txt`.
- Medya dalı `in-mbp-emirates` (git fetch origin in-mbp-emirates): `drive_slide_vertical.mp4` (Mbappé'nin 19' koşu+şut+kayma, 540x960, 30 fps, 2.37 sn; SADECE hareket kaynağı, videoda gösterilmez) + `pose_slide_vertical.mp4` (DWPose iskeleti, bulutta çıkarıldı, kontrol/yedek).

## 1) Görseller -> out\img\<k>.png  (sd.cpp, mevcut kurulum)
Z-Image: `-W 736 -H 1280 --steps 8 --cfg-scale 1.0 --seed 21`, prompt = S[k] + ". " + style_3d.txt. 'NO people' sahnelerde (s01 s11) stilden yüz/kumaş kısmını çıkar (wif2 kuralı).
Kontrol: Mbappé kel/çok kısa saç + ince sakal, koyu YEŞİL düz forma (arma/logo YOK); Arsenal kırmızı-beyaz düz; top yuvarlak.
`ref` = hareket aktarımının karakter görseli: tam boy, A-poz, düz gri zemin. En temiz olanı seç (eller/ayaklar tam görünsün).

## 2) i2v hareket (M, 7 çekim) -> out\mot\<k>.avi  — wif2 GPU_JOB bölüm 2 ayarlarıyla AYNEN (Wan2.2 TI2V 5B Q8, tam VAE, turbo YOK, 49 kare),
ama dikey: başlangıç karesi 480x832, `-W 480 -H 832`. Her klipten 6 kare: yüz kayıyorsa seed 10, yine kötüyse 'SKIP <k>' (times.txt).

## 3) YENİ — Wan2.2-Animate hareket aktarımı (s07) -> out\anim\s07.mp4
sd.cpp Animate'i desteklemiyor -> ComfyUI (AMD resmi ROCm Windows desteği var: ComfyUI Desktop / Portable AMD sürümü, RX 9070 XT RDNA4 destekli).
Kurulum (bir kez, ~20 GB):
1. ComfyUI Desktop (AMD) ya da `ComfyUI_windows_portable_amd` -> C:\Filmler\comfy\ . Başlatma bayrağı: `--reserve-vram 3` (16 GB kart, AMD önerisi).
2. Custom nodes (Manager ile ya da git clone custom_nodes\): `city96/ComfyUI-GGUF`, `kijai/ComfyUI-KJNodes`, `Fannovel16/comfyui_controlnet_aux` (DWPose Estimator), `kijai/ComfyUI-WanVideoWrapper` (yedek yol).
3. Modeller (HF):
   - `QuantStack/Wan2.2-Animate-14B-GGUF` -> `Wan2.2-Animate-14B-Q4_K_M.gguf` (11.5 GB) -> models\unet\  (16 GB VRAM'e sığan; Q5_K_S denenebilir)
   - `Comfy-Org/Wan_2.1_ComfyUI_repackaged`: `umt5_xxl_fp8_e4m3fn_scaled.safetensors` -> models\text_encoders\, `wan_2.1_vae.safetensors` -> models\vae\, `clip_vision_h.safetensors` -> models\clip_vision\
   - Hız için (isteğe bağlı) lightx2v 4-adım LoRA: `Kijai/WanVideo_comfy` -> `Lightx2v/lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` -> models\loras\
4. İş akışı: ComfyUI Templates -> Video -> "Wan2.2 Animate" (resmi şablon, docs.comfy.org/tutorials/video/wan/wan2-2-animate). UNet yükleyiciyi "Unet Loader (GGUF)" ile değiştir.
   MOD = **Move / Animation** (karakteri sürücü videonun hareketiyle canlandır; Mix/Replace DEĞİL).
   - Reference image = out\img\ref.png ; driving video = drive_slide_vertical.mp4 ; çözünürlük 480x832 (dikey) ; fps 16 ; kare = sürücünün tamamı (~38 kare @16fps).
   - Prompt: A['s07']['prompt'] ; negatif: "face morphing, distorted face, extra limbs, extra legs, duplicate ball, flicker, text, logo".
   - Adım: LoRA ile 4-6 adım cfg 1.0; LoRA yoksa 20 adım cfg 5.
5. Kontrol: 6 kare çıkar, bak: yüz her karede aynı mı, bacak sayısı 2 mi, kayma (yerde kayış) hareketi var mı, forma koyu yeşil ve düz mü. Kötüyse seed değiştir (2 deneme), hâlâ kötüyse 'SKIP s07' yaz (bulut sürücü videosunun iskeletinden VACE/kontrol yoluna geçer).
   Arka plan: şablon referansın gri zeminini korur -> sorun değil, ama mümkünse ref.png'yi stadyum zeminli ikinci bir varyantla (S['s03'] zemini) da dene: `ref_bg`.

## 4) Büyütme — YENİ tercih: SeedVR2 (video tutarlı büyütme, ESRGAN'ın 'çizgi film' keskinliği yok)
- `numz/ComfyUI-SeedVR2_VideoUpscaler` (custom node) + model `seedvr2_ema_3b_fp8_e4m3fn` (otomatik iner). Hedef kısa kenar 1440 (dikey 1440x2560 için yükseklik 2560). VRAM taşarsa `blocks_to_swap` artır / batch_size 5.
- Klipler (out\mot\*.avi, out\anim\s07.mp4) -> out\clips\<k>.mp4 (crf 12). Sahne görselleri -> ESRGAN x4plus eskisi gibi out\up\ (SeedVR2 tek kare de büyütebilir; hangisi daha doğal yüz verirse onu kullan, QC.md'ye yaz).
- SeedVR2 AMD'de çalışmazsa: eski yol (realesrgan-ncnn-vulkan, GPU_WORKER bölüm 6) — notu QC.md'ye.

## 5) Gönderim
Orphan dal `gpu-mbp-emirates`: out\up, out\clips, out\QC.md (hangi seed/ayar, SKIP'ler, SeedVR2 çalıştı mı). HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-mbp-emirates', workspace push, kullanıcıya 'bitti' de.
Bulut sonra: VO (hazır: audio/lines) + kurgu (soğuk açılış = s07 hareket aktarımı + kanca), film bitişi (_engine/tools/film_finish.py), kare kare QC.
