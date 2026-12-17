# GPU İŞİ: xmas1926 (17.12) — Four Generations Ago #1 "Christmas 1926", YENİ SİSTEM (rakip kanalların sistemi)
Kullanıcı 17.12: "sadece fotoğraflarla olan şeyi insanlar izlemez, örnek aldığın kanalların sistemi gibi olmalı, Prof video".
Önce ../../../GPU_WORKER.md (kurulum/gönderim), sonra BU dosya. Kurgu/ses/QC bulutta. ComfyUI açıksa KAPAT (RAM), sd-cli kullan.
Kurulum teeth1 ile aynı (Z-Image Q8 + Wan2.2 TI2V-5B Q8 + tam wan2.2_vae + realesrgan). Yeni model indirme YOK.

GÖRÜNÜM: FOTOGERÇEKÇİ dönem dizisi karesi (prestij TV, 3D animasyon DEĞİL), 1926 Vermont çiftlik evi, Batılı aile.
Tekrar eden aile (her karede AYNI görünüm, tarifler scenes.py FAMILY): Walter (baba: yandan ayrık kahverengi kısa saç, kalın bıyık,
yakasız kirli beyaz gömlek, kahverengi yün yelek, pantolon askısı), Ruth (anne: koyu topuz, çil, mavi elbise + beyaz önlük),
Annie (7 yaş kız: iki sarı örgü, kırmızı yün elbise beyaz yaka), Tom (9 yaş oğlan: kısa kumral saç, çil, gri örgü kazak, diz altı pantolon).

## Girdi
`ws\kanal3\xmas1926\v3\scenes.py`: S = 31 sahne (None olanlar ATLA: bunlar bulutta gerçek arşiv fotoğrafı), M = 10 hareketli çekim, NEG = negatif.
Stil = `ws\kanal3\teeth1\style_period.txt` (her prompt'un SONUNA ekle).
Prompt okuma: `python -c "from scenes import S,M,NEG; import json; json.dump({'S':{k:v for k,v in S.items() if v},'M':M,'NEG':NEG}, open('prompts.json','w'), indent=1)"`

## 1) Görseller (31) -> out\img\<k>_<seed>.png — YATAY 16:9
`sd-cli --diffusion-model C:\Filmler\models\zimg\zimage-Q8_0.gguf --vae C:\Filmler\models\flux\ae.safetensors --llm C:\Filmler\models\zimg\qwen3-4b-Q4_K_M.gguf -p "<S[k]>, <style_period.txt>" -n "<NEG>" -W 1536 -H 864 --steps 10 --cfg-scale 1.0 --seed 31 -o out\img\<k>_31.png`
ve aynısı `--seed 32`. HER SAHNE 2 ADAY. En iyisini `out\img\<k>.png` olarak kopyala, seçilen seed'i out\times.txt'ye yaz. İkisi de kötüyse 33, 34.
- Kalite ölçütü (kullanıcı: "yapay zekâ olduğu belli olmasın"): gerçek film karesi gibi; yüz/göz/el/diş net ve doğal; plastik/pürüzsüz cilt,
  aşırı parlaklık, yapay zekâ "parıltısı" = RED. Eller 5 parmak. Bir karede aynı kişi 2 kez yok.
- Tutarlılık: aile üyeleri her karede tarife uymalı (özellikle Annie'nin iki sarı örgüsü + kırmızı elbisesi, Walter'ın bıyığı + yeleği).
- 1926: modern eşya yok (plastik, elektrik prizi, modern şişe/etiket). Yazı/logo/etiket YOK (s15 kutuları, s17-s19 kitap, s24 şişe yazısız).
- s05, s08, s12, s21, s24, s35 nesne sahnesi: stilden "realistic skin texture and pores, natural imperfect teeth, " kısmını ÇIKAR.
- Kural ihlali/çocuk sahnelerinde uygunsuz bir şey çıkarsa o seed'i atla.

## 2) Hareket (M'deki 10) -> out\mot\<k>.avi — TURBO YOK, TAM VAE, 20 adım, 1280x704
Başlangıç = out\img\<k>.png -> 1280x720'ye küçült, ortadan 1280x704 kırp (ffmpeg: `-vf scale=1280:720,crop=1280:704`).
`sd-cli -M vid_gen --diffusion-model C:\Filmler\models\wan\ti2v5b-Q8_0.gguf --vae C:\Filmler\models\wan\wan2.2_vae.safetensors --t5xxl C:\Filmler\models\wan\umt5-Q8_0.gguf -i <başlangıç.png> -p "photorealistic 1920s period film, <M[k]>, slow smooth consistent motion, same people, identical faces, each person appears once, everything else stays still" -n "face morphing, distorted face, extra limbs, extra fingers, two heads, duplicate person, new person, phone, object in hands, face change, flicker, text, confetti, particles" --cfg-scale 5.0 --sampling-method euler --flow-shift 5.0 --steps 20 -W 1280 -H 704 --video-frames 49 --vae-tiling --seed 9 -o out\mot\<k>.avi`
- Her klipten 4 kare çıkar ve BAK: yüz kayıyor, el/nesne eriyor, yeni kişi/nesne beliriyorsa seed 10; yine kötüyse atla, times.txt'ye 'SKIP <k>'. ARA KARE TAHMİNİ YOK.

## 3) Büyütme
- Görseller (sadece seçilen <k>.png): `realesrgan-ncnn-vulkan -i out\img_sel -o out\up -n realesrgan-x4plus -s 4 -f jpg` (6144x3456; bulut 2560x1440'a küçültür). JPG kalite 95 ile yeniden kaydet.
- Klipler: kareler (`-vsync 0 f_%03d.png`) -> x4plus -s 4 -> alan küçültme 2560x1408 -> out\clips\<k>\f_001.jpg... (kalite 95). Yüz uyduruyorsa Lanczos (money_soft.py).

## 4) Gönderim
Orphan dal `gpu-xmas1926`: out\up, out\clips, out\times.txt (süreler + SKIP + seçilen seed'ler). HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-xmas1926 (<süre>)' yaz, workspace push, out\ sil, kullanıcıya 'bitti' de.
Tahmini süre: görseller 62 x ~25 sn ≈ 30 dk, hareket 10 x ~5 dk ≈ 50 dk, büyütme ≈ 20 dk -> ~1,5-2 saat.

Bulut sonra: aynı VO (film/audio/timing.json), satır başına 1 sahne; 9 satırda gerçek arşiv fotoğrafı (Coolidge, Bellevue, baskınlar, zehirli şişeler);
depth_parallax (hareketsiz sahneler), Wan klipler (en çok ~2 sn), film_finish + gren, serif alt yazılar (yıl/yer), ambiyans (şömine, rüzgâr),
Kevin MacLeod müzik, vo_mix kontrolü, 1440p + 60 sn dikey Short.
