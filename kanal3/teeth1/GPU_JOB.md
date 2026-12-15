# GPU İŞİ: teeth1 (15.12) — yeni "100 yıl önce" kanalının İLK SHORT'u: "1925'te dişler nasıl temizlenirdi" (~55 sn DİKEY).
Önce ../../GPU_WORKER.md (kurulum/gönderim), sonra BU dosya. Kurgu/ses/QC bulutta. ComfyUI açıksa KAPAT (RAM), sd-cli kullan.
GÖRÜNÜM: FOTOGERÇEKÇİ dönem filmi karesi (3D animasyon DEĞİL). KULLANICI 15.12: "görüntüler KALİTELİ olsun, HİNTLİ şeyler olmasın" -> Amerika/Avrupa 1920-40 (s05 hariç: bugünkü Kuzey Afrika pazarı). Hint kıyafeti/mimarisi/yüz tipi görünen kare = RED, yeni seed. Rakip referansı: Past Unlocked (yakın plan, sığ alan derinliği, sıcak ışık, ifadeli yüz).

## Girdi
`ws\kanal3\teeth1\scenes.py`: S = 12 sahne, M = 4 hareketli çekim. Stil = `ws\kanal3\teeth1\style_period.txt` (her prompt'un SONUNA ekle).
Prompt okuma: `python -c "from scenes import S,M; import json; json.dump({'S':S,'M':M}, open('prompts.json','w'), indent=1)"`

## 1) Görseller (12) -> out\img\<k>.png — DİKEY
`sd-cli --diffusion-model ..\..\models\zimg\zimage-Q8_0.gguf --vae ..\..\models\flux\ae.safetensors --llm ..\..\models\zimg\qwen3-4b-Q4_K_M.gguf -p "<S[k]> <style_period.txt>" -W 864 -H 1536 --steps 10 --cfg-scale 1.0 --seed 21 -o out\img\<k>_21.png` ve AYNISI --seed 22 ile (<k>_22.png): HER SAHNE 2 ADAY. En iyisini seç -> out\img\<k>.png (seçilen seed times.txt'ye). İkisi de kötüyse 23, 24.
- Kalite ölçütü: yüz/göz/diş/el net ve doğal, plastik cilt yok, gerçek film karesi gibi; bulanık/yumuşak, yapay zekâ parlaklığı olan kare = RED.
- s04, s06, s08 (yüz yok, nesne) için stilden "realistic skin texture and pores, natural imperfect teeth, " kısmını ÇIKAR.
- Her görsele BAK. Tutarlılık: çiftçi = kahverengi yandan ayrık kısa saç + kalın kahverengi bıyık + yakasız kirli beyaz gömlek + kahverengi deri pantolon askısı (s01, s03, s12 AYNI kişi). Eş = koyu topuz + çil + mavi çiçekli elbise + beyaz önlük. Yazı/logo YOK (s06 teneke kapağı ve s09 dükkân rafları yazısız), eller 5 parmak, bir karede aynı kişi 2 kez yok, 1925 karelerinde modern eşya yok. Hatalıysa seed 22, 23, 24.

## 2) Hareket (M'deki 4) -> out\mot\<k>.avi — TURBO YOK, TAM VAE, 20 adım
Başlangıç = out\img\<k>.png 480x832'ye küçültülmüş.
`sd-cli -M vid_gen --diffusion-model ..\..\models\wan\ti2v5b-Q8_0.gguf --vae ..\..\models\wan\wan2.2_vae.safetensors --t5xxl ..\..\models\wan\umt5-Q8_0.gguf -i <başlangıç.png> -p "photorealistic period film, <M[k]>, slow smooth consistent motion, same people, identical faces, each person appears once, stable camera" -n "face morphing, distorted face, extra limbs, extra fingers, two heads, duplicate person, flicker, text" --cfg-scale 5.0 --sampling-method euler --flow-shift 5.0 --steps 20 -W 480 -H 832 --video-frames 49 --seed 9 -o out\mot\<k>.avi`
- Her klipten 6 kare çıkar, BAK: yüz kayıyor, ağız/diş bozuluyor, el/fırça eriyorsa seed 10; yine kötüyse atla, times.txt'ye 'SKIP <k>'. ARA KARE TAHMİNİ YOK.

## 3) Büyütme
- Görseller: `realesrgan-ncnn-vulkan -i out\img -o out\up -n realesrgan-x4plus -s 4 -f jpg` (3456x6144; bulut 1440x2560'a küçültür = çok keskin)
- Klipler: kareler (`-vsync 0 f_%03d.png`) -> `realesrgan-ncnn-vulkan -n realesrgan-x4plus -s 2 -f jpg` (fotogerçekçi, anime modeli DEĞİL) -> out\clips\<k>\f_001.jpg...

## 4) Gönderim
Orphan dal `gpu-teeth1`: out\up, out\clips, out\times.txt (süreler + SKIP + her görselin seed'i). HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-teeth1 (<süre>)' yaz, workspace push, out\ sil, kullanıcıya 'bitti' de.
Bulut sonra: depth_parallax (hareketsiz sahneler), Wan klipler (en çok ~1.5 sn), Chatterbox VO (vo/), film_finish, kelime kelime altyazı, sonda takip CTA, check.py, vo_mix.py (müzik varsa).
