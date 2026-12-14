# GPU İŞİ: janitor3d (14.12) — 30 sn DİKEY 3D hikâye Short "The Janitor". Önce ../../GPU_WORKER.md (kurulum/gönderim), sonra BU dosya.
Kullanıcı 14.12: 'ekran kartıyla yapalım, kaliteli olmalı'. Kurgu/ses/QC bulutta. ComfyUI açıksa KAPAT (RAM), sd-cli kullan.

## Girdi
`ws\kanal3_rags\janitor3d\scenes.py`: S = 12 sahne, M = 6 hareketli çekim. Stil = `ws\wif2\style_3d.txt` (her prompt'un SONUNA ekle).
Prompt okuma: `python -c "from scenes import S,M; import json; json.dump({'S':S,'M':M}, open('prompts.json','w'), indent=1)"`
Stil eki için mbph dersi: 'shallow depth of field with creamy bokeh' KALSIN (iç mekân, kalabalık yok).

## 1) Görseller (12) -> out\img\<k>.png — DİKEY
`sd-cli --diffusion-model ..\..\models\zimg\zimage-Q8_0.gguf --vae ..\..\models\flux\ae.safetensors --llm ..\..\models\zimg\qwen3-4b-Q4_K_M.gguf -p "<S[k]> <style_3d.txt>" -W 736 -H 1280 --steps 8 --cfg-scale 1.0 --seed 21 -o out\img\<k>.png`
- s10 (kişi yok) için stil metninden "soft subsurface skin, big expressive eyes, stylised but recognisable caricature proportions, detailed fabric of the football kits, " kısmını ÇIKAR.
- Her görsele BAK. Tutarlılık: hademe = beyaz kısa saç + kısa beyaz sakal + gri tulum (HER sahnede aynı); müdür = siyah geriye taranmış saç + ince bıyık + lacivert takım + kırmızı kravat; stajyer = koyu kıvırcık topuz + yuvarlak gözlük + bej hırka. Bir karede aynı kişi 2 kez olmasın; yazı/logo olmasın; eller düzgün. Hatalıysa seed 22, 23, 24.

## 2) Hareket (M'deki 6) -> out\mot\<k>.avi — TURBO YOK, TAM VAE, 20 adım (yüz kaymasız ayar)
Başlangıç = out\img\<k>.png 480x832'ye küçültülmüş.
`sd-cli -M vid_gen --diffusion-model ..\..\models\wan\ti2v5b-Q8_0.gguf --vae ..\..\models\wan\wan2.2_vae.safetensors --t5xxl ..\..\models\wan\umt5-Q8_0.gguf -i <başlangıç.png> -p "cinematic 3D animated film, <M[k]>, slow smooth consistent motion, same characters, identical faces, each person appears once, stable camera" -n "face morphing, distorted face, extra limbs, two heads, duplicate person, flicker, text" --cfg-scale 5.0 --sampling-method euler --flow-shift 5.0 --steps 20 -W 480 -H 832 --video-frames 49 --seed 9 -o out\mot\<k>.avi`
- Her klipten 6 kare çıkar, BAK: yüz değişiyor/kayıyor, uzuv bozuluyor, kişi ikileniyorsa seed 10; yine kötüyse atla, times.txt'ye 'SKIP <k>'.
- ARA KARE TAHMİNİ YOK.

## 3) Büyütme
- Görseller: `realesrgan-ncnn-vulkan -i out\img -o out\up -n realesrgan-x4plus -s 4 -f jpg` (2944x5120; bulut 1440x2560'a küçültür).
- Klipler: kareler (`-vsync 0 f_%03d.png`) -> `realesrgan-ncnn-vulkan -n realesr-animevideov3 -s 4 -f jpg` -> out\clips\<k>\f_001.jpg... (SeedVR2 AMD'de çok yavaş -> ESRGAN).

## 4) Gönderim
Orphan dal `gpu-janitor3d`: out\up, out\clips, out\times.txt (süreler + SKIP). HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-janitor3d (<süre>)' yaz, workspace push, out\ sil, kullanıcıya 'bitti' de.
Bulut sonra: depth_parallax (hareketsiz sahneler), Wan klipler (en çok ~1.5 sn), Chatterbox VO (hazır: vo/), CC0 SFX, Kevin MacLeod, film_finish, kelime kelime altyazı, check.py.
