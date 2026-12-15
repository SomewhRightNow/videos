# GPU İŞİ: talk1 (15.12) — İLK KONUŞAN/DİYALOGLU ANİMASYON TESTİ. Önce ../../GPU_WORKER.md bölüm 'KONUŞAN KARAKTER (InfiniteTalk)' kurulumu (bir kez), sonra bu dosya.
Kurgusal 2 karakter (malzemeci + genç oyuncu), ~16 sn dikey. Ses/diyalog bulutta hazır (aud/, masks/, talk.json). Kurgu/altyazı/QC bulutta.

## 0) Girdiyi çek (ses izleri + maskeler medya olduğu için ayrı dalda)
`cd C:\Filmler\ws\kanal1_anim\talk1` -> `git fetch origin gpu-in-talk1` -> `git archive -o in.zip FETCH_HEAD` -> `tar -xf in.zip` -> `del in.zip`
(aud\*.wav, masks\*.png, talk.json, timeline.json, cues\ gelir. git checkout KULLANMA: workspace index'ine karışır.)

## 1) Görseller — sd-cli Z-Image (ComfyUI KAPALI)
`python -c "from scenes import S,M; import json; json.dump({'S':S,'M':M}, open('prompts.json','w'), indent=1)"`
Her S[k] için (t1 t2 t3 a1): `sd-cli ... -p "<S[k]> <..\..\wif2\style_3d.txt>" -W 736 -H 1280 --steps 8 --cfg-scale 1.0 --seed 31 -o out\img\<k>.png` (janitor3d ile aynı model/ayar).
- BAK: t1'de malzemeci SOL yarıda, çocuk SAĞ yarıda, aralarında boşluk, iki yüz de görünür (maske ortadan bölüyor!). Değilse seed 32, 33...
- Kimlik: malzemeci = kısa gri sakal + kel/yanları gri + koyu yeşil ceket + boynunda gözlük ipi; çocuk = kısa kıvırcık siyah saç + açık kahve ten + numarasız beyaz forma. Yazı/logo yok, kişi ikilenmesi yok.
- Seçilenleri `img\t1.png img\t2.png img\t3.png` olarak KOPYALA (talk.json bunları okur).

## 2) Hareket (a1) — sd-cli Wan, janitor3d ayarı (turbo yok, tam VAE, 20 adım, 704x1280 --vae-tiling) -> out\mot\a1.avi. Topun tek kalmasına bak.

## 3) Konuşan çekimler — ComfyUI (sd-cli KAPALI, RAM)
ComfyUI'yi başlat (GPU_WORKER.md'deki UTF-8 bayraklarıyla), sonra iş klasöründe:
`python ..\..\_engine\talk\talk_gpu.py .`   (tek çekim: `... . t1`)
- t1: 249 kare, 4 pencere (iki konuşmacı, maskeler masks\t1_m1/m2.png = sol/sağ yarı); t2: 81 kare; t3: 61 kare. Toplam 6 pencere, tahmini 60-100 dk.
- Çıktı out\talk\<k>.mp4 (480x832, 25 fps, sesli). BAK (3-4 kare + sesle izle): konuşan kişinin ağzı repliğe uyuyor mu, susan kişinin ağzı kapalı mı (t1'de 0.4-2.4 sn çocuk, 3.0-8.1 sn malzemeci, 8.6-9.4 sn çocuk konuşur), yüz kayması/ikileşme var mı. Ağızlar karışıyorsa (yanlış kişi konuşuyor) maske yanlış taraftadır -> görseli yeniden üret. Ağız hareketi zayıfsa `TALK_AUDIO_SCALE` yerine talk.json'da o çekime "audio_scale": 1.5 yaz.
- Bellek yetmezse (OOM): `set TALK_UNET=wan2.1-i2v-14b-480p-Q3_K_M.gguf` ya da ComfyUI'yi `--lowvram` ile başlat.

## 4) Büyütme + gönderim
Konuşan çekimlerin karelerini (`ffmpeg -i out\talk\t1.mp4 -vsync 0 out\tf\t1\f_%04d.png`) ve a1 karelerini `realesrgan-ncnn-vulkan -n realesr-animevideov3 -s 2 -f jpg` ile out\clips\<k>\ ; görseller out\up (x4plus -s 4).
Orphan dal `gpu-talk1`: out\talk (ham mp4, sesli), out\clips, out\up, out\times.txt. HANDOFF.md'ye 'GPU İŞİ HAZIR: gpu-talk1 (<süre>)', workspace push, out\ sil, kullanıcıya 'bitti' de.
Bulut sonra: talk_edit (konuşmacı renkli altyazı timeline.json'dan, SFX, Kevin MacLeod alçak, kanca), check.py.
