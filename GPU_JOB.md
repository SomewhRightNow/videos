# TAIGA2 DENEME: 3D sahneleri gercekcilestirme (4 klip x 3 ayar, her biri 2 sn)
Amac: hangi ayarin insan/yuruyus/helikopteri gercekci yaptigini gormek. Filmin tamami SONRA, bulut sonucu inceleyince.
1. Calisan Blender isi (gpu_isci.py) ya da sd-cli varsa bitmesini bekle; ayni anda calistirma.
2. Modeller, C:\Filmler\comfy\ComfyUI_windows_portable\ComfyUI\models\ altinda olmali. Kopyalama yerine sabit baglanti (mklink /H) kullan, zaten varsa atla:
   - unet\ti2v5b-Q8_0.gguf            <- C:\Filmler\models\wan\ (yoksa: https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF , Q8_0; adi farkliysa W5_UNET ile ver)
   - loras\turbo.safetensors           <- C:\Filmler\models\wan\lora\ (yoksa: https://huggingface.co/hum-ma/Wan2.2-TI2V-5B-Turbo-GGUF/resolve/main/Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors)
   - vae\wan2.2_vae.safetensors        <- C:\Filmler\models\wan\
   - vae\wan_2.1_vae.safetensors , text_encoders\umt5_xxl_fp8_e4m3fn_scaled.safetensors  (Animate kurulumundan var)
   - INDIR (9.7 GB): unet\Wan2.2-T2V-A14B-LowNoise-Q4_K_M.gguf  https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/resolve/main/LowNoise/Wan2.2-T2V-A14B-LowNoise-Q4_K_M.gguf
   - INDIR (1.2 GB): loras\wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors  https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/main/split_files/loras/wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors
3. ComfyUI'yi GPU_WORKER.md 'ComfyUI + Wan2.2-Animate' bolumundeki komutla baslat (--reserve-vram 3, UTF-8 bayraklari).
4. Bu klasorde: set FFMPEG=<ffmpeg.exe yolu> ; python gercekci_gpu.py .
   Baska ad verilen model dosyasi: W5_UNET/W5_LORA/W5_VAE/W14_UNET/W14_LORA/W14_VAE/W_TE ortam degiskenleri.
   Bir klip 25 dakikayi gecerse ya da bellek hatasi olursa o ayari durdur, digerlerine gec, nedenini out\not.txt'ye yaz.
5. Biten her klipten sonra out\ klasorunu bu dala ekle ve gonder: git add -f out ; git commit -m "taiga2 deneme" ; git push origin HEAD:gpu-taiga2
6. Bitince ComfyUI'yi kapat. Bu dalda baska is yok; filmin tamamini BASLATMA. C:\Filmler\taiga klasorunu SILME.
