# GPU İŞİ: wif2 3D HQ (03.12) — kullanıcının PC'si (RX 9070 XT, Vulkan). Önce ../GPU_WORKER.md (kurulum/gönderim), sonra BU dosya.
Amaç (kullanıcı 03.12): hareketli yerlerde yüz KAYMASIN, sahneler birbirini TEKRAR ETMESİN, kalite artsın. Kurgu/ses/kontrol bulutta.

## Girdi
- `ws\wif2\scenes.py`: S = 29 sahne (16 ana + 13 'b' ikinci çekim), M = 14 hareketli çekim. `style_3d.txt` = stil (2D style.txt KULLANMA).
- Prompt okuma: `cd ws\wif2 && python -c "from scenes import S,M; import json; json.dump({'S':S,'M':M}, open('prompts.json','w'), indent=1)"`

## 1) Görseller (29 adet) -> out\img\<k>.png
`sd-cli --diffusion-model ..\..\models\zimg\zimage-Q8_0.gguf --vae ..\..\models\flux\ae.safetensors --llm ..\..\models\zimg\qwen3-4b-Q4_K_M.gguf -p "<S[k]>. <style_3d.txt içeriği>" -W 1280 -H 736 --steps 8 --cfg-scale 1.0 --seed 21 -o out\img\<k>.png`
- 'no people' geçen nesne sahnelerinde (s03 s07 s10 s12 s15 s15b s16b s12b s11b s10b HARİÇ kişi olanlar) stil metninden şu kısmı ÇIKAR: "soft subsurface skin, big expressive eyes, stylised but recognisable caricature proportions, detailed fabric of the football kits, " (yoksa sahneye insan ekliyor). Kural: prompt'ta 'NO people' / 'no people' / 'no faces' geçiyorsa çıkar.
- Her görsele bak: Messi sakallı + kısa kahverengi saç; Ronaldo sakalsız, geriye taranmış siyah saç; DREAM sahnelerinde İKİSİ DE aynı siyah-altın forma (mavi/çizgili/beyaz OLMAZ); top YUVARLAK (rugby topu değil); yazı/logo yok. Hatalıysa seed 22, 23 ile tekrar.

## 2) Hareket (M'deki 14 çekim) -> out\mot\<k>.avi  — TURBO YOK, TAM VAE (yüz kayması buydu)
Başlangıç karesi = out\img\<k>.png 832x480'e küçültülmüş.
`sd-cli -M vid_gen --diffusion-model ..\..\models\wan\ti2v5b-Q8_0.gguf --vae ..\..\models\wan\wan2.2_vae.safetensors --t5xxl ..\..\models\wan\umt5-Q8_0.gguf -i <başlangıç.png> -p "cinematic 3D animated film, <M[k]>, slow smooth consistent motion, same characters, identical faces, stable camera" -n "face morphing, distorted face, extra limbs, duplicate ball, flicker, text" --cfg-scale 5.0 --sampling-method euler --flow-shift 5.0 --steps 20 -W 832 -H 480 --video-frames 49 --seed 9 -o out\mot\<k>.avi`
- `--lora-model-dir` / `<lora:turbo:1>` KULLANMA. VAE tiling gerekirse `--vae-tiling` ekle.
- Her klipten 6 kare çıkar ve BAK: yüz değişiyor/kayıyor, top ikileniyor, uzuv bozuluyorsa seed 10 ile tekrar; yine kötüyse o klibi atla (bulut sabit kare kullanır) ve times.txt'ye 'SKIP <k>' yaz.
- ARA KARE TAHMİNİ (minterpolate/RIFE) YAPMA.

## 3) Büyütme (GPU_WORKER bölüm 6 aracı)
- Sahneler: `realesrgan-ncnn-vulkan -i out\img -o out\up -n realesrgan-x4plus -s 4 -f jpg` (3D görünüm için x4plus; anime modeli değil).
- Klip kareleri: her .avi -> ffmpeg ile kareler (`-vsync 0 f_%03d.png`) -> `realesrgan-ncnn-vulkan -n realesr-animevideov3 -s 4 -f jpg` -> out\clips\<k>\f_001.jpg...

## 4) Gönderim
Orphan dal `gpu-wif2` (GPU_WORKER bölüm 4): out\up, out\clips, out\times.txt (out\img ve out\mot GEREKMEZ, yer kaplamasın). HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-wif2' yaz, workspace push, out\ sil, kullanıcıya 'bitti' de.
Bulut sonra: hd/up <- out/up, hd/clips <- out/clips, film.py (B çekimler satır ortasında geçer) + short.py yeniden render, kare kare QC.
