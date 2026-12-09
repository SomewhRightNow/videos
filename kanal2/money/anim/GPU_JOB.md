# GPU İŞİ: money ANİMASYON (09.12) — kullanıcının PC'si (RX 9070 XT, Vulkan). Önce ../../../GPU_WORKER.md, sonra BU dosya.
Amaç (kullanıcı 09.12): finans videosunda anlatım çok, görsel az -> her VO cümlesine sinematik 3D animasyon sahnesi. Ses (VO) aynı kalır; kurgu bulutta.

## Girdi
- `kanal2\money\anim\scenes.py`: S = 54 sahne (vo_line, prompt), M = 17 hareketli çekim. Stil: `style_3d.txt`.
- Prompt dökümü: `cd kanal2\money\anim && python -c "from scenes import S,M; import json; json.dump({'S':{k:v[1] for k,v in S.items()},'M':M}, open('prompts.json','w'), indent=1)"`

## 1) Görseller (54) -> out\img\<k>.png
`sd-cli --diffusion-model ..\..\..\models\zimg\zimage-Q8_0.gguf --vae ..\..\..\models\flux\ae.safetensors --llm ..\..\..\models\zimg\qwen3-4b-Q4_K_M.gguf -p "<S[k]>. <style_3d.txt>" -W 1280 -H 736 --steps 8 --cfg-scale 1.0 --seed 21 -o out\img\<k>.png`
- Prompt'ta 'no people' geçiyorsa stil metninden "soft subsurface skin, big expressive eyes, stylised caricature proportions, " kısmını ÇIKAR (yoksa insan ekliyor).
- KARAKTER TUTARLILIĞI (her görsele bak): Anna = dalgalı kızıl-kahve omuz boyu saç, çil, HARDAL SARISI kazak (her sahnede aynı). Goldsmith = gri kısa sakal, yuvarlak gözlük, deri önlük, yassı siyah şapka. Banker = ince bıyık, lacivert takım, kırmızı kravat. Kral = uzun kıvırcık koyu peruk, kırmızı-ermin kaftan, taç.
- YAZI/RAKAM/LOGO OLMAYACAK (bayrak s35'te serbest). Sahte yazı çıkarsa seed 22, 23 ile tekrar. Elde 6 parmak/bozuk yüz -> tekrar.

## 2) Hareket (M'deki 17 çekim) -> out\mot\<k>.avi — TURBO YOK, TAM VAE, 1280x704 + --vae-tiling (832x480'de yüz kayıyordu)
`sd-cli -M vid_gen --diffusion-model ..\..\..\models\wan\ti2v5b-Q8_0.gguf --vae ..\..\..\models\wan\wan2.2_vae.safetensors --t5xxl ..\..\..\models\wan\umt5-Q8_0.gguf -i out\img\<k>_1280x704.png -p "cinematic 3D animated film, <M[k]>, slow smooth consistent motion, same characters, identical faces, stable camera" -n "face morphing, distorted face, extra limbs, extra fingers, flicker, text, letters" --cfg-scale 5.0 --sampling-method euler --flow-shift 5.0 --steps 20 -W 1280 -H 704 --video-frames 49 --vae-tiling --seed 9 -o out\mot\<k>.avi`
- Her klipten 6 kare çıkar, BAK: yüz değişiyor/kayıyorsa seed 10; yine kötüyse 'SKIP <k>' (bulut sabit kare + kamera hareketi kullanır). Bozulan kısmı kesmek yeterliyse times.txt'ye '<k> keep 1-<son iyi kare>' yaz.
- ARA KARE TAHMİNİ YAPMA.

## 3) Büyütme
- Sahneler: `realesrgan-ncnn-vulkan -i out\img -o out\up -n realesrgan-x4plus -s 2 -f jpg` (2560x1472).
- Klip kareleri: .avi -> `ffmpeg -i <k>.avi -vsync 0 f_%03d.png` -> `realesrgan-ncnn-vulkan -n realesrgan-x4plus -s 2 -f jpg` -> out\clips\<k>\f_001.jpg...

## 4) Gönderim
Orphan dal `gpu-money-anim` (GPU_WORKER bölüm 4): out\up, out\clips, out\times.txt, out\QC.md (hangi sahne kaç denemede, sorunlar). HANDOFF.md'ye '<tarih> GPU İŞİ HAZIR: gpu-money-anim' yaz, workspace push, kullanıcıya 'bitti' de.
