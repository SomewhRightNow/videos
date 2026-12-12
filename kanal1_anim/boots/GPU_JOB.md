# GPU İŞİ: boots — "The Gold Boots" (12.12) — KISA ÇEKİM yöntemi testi
Ref: X @thecreativesys kedi yatağı kısası (30 kesme/23 sn). Hedef: 24 çekim, her biri 1-1.3 sn, her çekimde kamera hareketi, yüz ifadesi çekim İÇİNDE değişir. Plan: kanal1_anim/boots/shots.py (S, KID/MOM/CAT kimlik blokları, NEG). Dikey.

## 1) KURULUM (bir kez, ~22 GB) — C:\Filmler\comfy\ComfyUI_windows_portable
- models/unet: Wan2.2 I2V 14B (MoE, iki uzman) GGUF:
  https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/resolve/main/HighNoise/Wan2.2-I2V-A14B-HighNoise-Q4_K_M.gguf (9.65 GB)
  https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/resolve/main/LowNoise/Wan2.2-I2V-A14B-LowNoise-Q4_K_M.gguf (9.65 GB)
- models/loras: 4 adımlık Lightning LoRA (hız):
  https://huggingface.co/lightx2v/Wan2.2-Lightning/resolve/main/Wan2.2-I2V-A14B-4steps-lora-rank64-Seko-V1/high_noise_model.safetensors -> wan22_i2v_light_high.safetensors
  https://huggingface.co/lightx2v/Wan2.2-Lightning/resolve/main/Wan2.2-I2V-A14B-4steps-lora-rank64-Seko-V1/low_noise_model.safetensors -> wan22_i2v_light_low.safetensors
- VAE: mevcut vae/wan_2.1_vae (14B I2V bunu kullanır). Metin kodlayıcı: mevcut umt5_xxl_fp8_e4m3fn_scaled.
- custom_nodes: `git clone https://github.com/Fannovel16/ComfyUI-Frame-Interpolation` + `python_embeded/python.exe -s -m pip install -r requirements-no-cupy.txt` (AMD: cupy YOK). RIFE ağırlığı (rife47.pth) ilk çalıştırmada kendisi iner.

## 2) GRAF (gpu_scripts/i2v14.py, animate.py gibi API betiği yaz)
UnetLoaderGGUF(HighNoise) -> LoraLoaderModelOnly(light_high,1.0) -> ModelSamplingSD3(shift 5) = M_hi
UnetLoaderGGUF(LowNoise)  -> LoraLoaderModelOnly(light_low,1.0)  -> ModelSamplingSD3(shift 5) = M_lo
CLIPLoader(umt5, type wan) -> CLIPTextEncode(pozitif = "<motion>, <keyframe prompt kısa>, smooth natural motion, consistent character" ; negatif = NEG)
WanImageToVideo(start_image = keyframe, width 720, height 1280, length = frames) [son kare verilen çekimde WanFirstLastFrameToVideo]
KSamplerAdvanced(M_hi, steps 4, cfg 1, euler, simple, start 0, end 2, add_noise on, return_with_leftover_noise on)
 -> KSamplerAdvanced(M_lo, steps 4, cfg 1, euler, simple, start 2, end 4, add_noise off) -> VAEDecode
 -> RIFE VFI (rife47, multiplier 2, fast_mode off, ensemble on) -> 32 fps -> VHS/SaveAnimatedWEBP yerine PNG kare dizisi + ffmpeg mp4 (crf 10).
Beklenen: 720x1280, 17-21 kare, ~2-4 dk/çekim (9070 XT). ComfyUI açıkken sd.cpp ÇALIŞTIRMA (RAM).

## 3) ÜRETİM
a) Anahtar kareler (sd.cpp Z-Image, mevcut kurulum): her S[k] için 720x1280, prompt = "<S[k][0]>. <style_3d.txt>", 3 tohum (7, 21, 42) -> out/img/<k>_<seed>.png. KİMLİK: aynı KID/MOM/CAT metni harfiyen. En iyi tohumu seç (yüz tutarlılığı s01/s03/s07/s13/s15/s20/s24 arasında AYNI çocuk olmalı) -> out/picks.txt.
b) Hareket: her k için i2v14.py (motion = S[k][1], length = S[k][2]) -> out/clips/<k>.mp4 (RIFE'li 32 fps) + out/clips_raw/<k>.mp4 (16 fps, RIFE'siz; karşılaştırma için).
c) QC (her klipte 4 kare TAM boy): aynı kişi iki kez YOK, top tek ve ayakta/yerde, yüz kayması YOK, el/parmak bozuk değil, sahnede olmayan nesne yok. Bozuksa tohum 2 kez değiştir; yine bozuksa o çekimi kısalt (bozulma öncesi kareler) ve QC.md'ye yaz.
d) RIFE TESTİ: s07, s11, s20'de 16 fps ham ile 32 fps RIFE'yi yan yana kontrol et; RIFE yüz esnetiyorsa QC.md'ye "RIFE: KULLANMA" yaz (bulut ham klibi kullanır).
e) Büyütme: Real-ESRGAN (realesr-animevideov3-x2) -> 1440x2560.

## 4) TESLİM
Dal gpu-boots: out/img (seçilen 24 kare, jpg q95), out/clips (1440x2560 mp4), out/clips_raw, out/QC.md (çekim başına süre, tohum, sorunlar, RIFE sonucu). HANDOFF'a "GPU İŞİ HAZIR: gpu-boots" yaz. Bulut: kurgu (24 kesme, ses efektleri _sfx/, Kevin MacLeod, sözsüz).
