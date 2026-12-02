# ANİMASYON PLATFORMU (kullanıcı 01.12: 'güzel bir platform kurmaya çalışıyoruz; gerçek animasyon, hareket, bozulma yok; GitHub'dan ne gerekiyorsa indir')
Tamamı açık kaynak, CPU (4 çekirdek), ücretsiz. Modeller /home/user/models (medya senkron edilmez).

## Hat (her bölüm/film)
1. SENARYO: doğrulanmış olaylar (2 kaynak), 3 perde, şimdiki zaman kısa cümleler, kanca + döngülü son. Shorts 20-35 sn / film 2-3 dk.
2. KARAKTER KARTI: FLUX.2 Klein 4B (Apache 2.0, referanslı düzenleme) -> her karakter için kart; sahneler kart referansıyla -> yüz/forma tutarlı. (/home/user/models/flux2, indiriliyor)
3. SAHNE GÖRSELİ: Z-Image Turbo Q4_K (sd-server ile bellekte; ~5 dk/sahne 480x832) — hareketli sahneler için ÖZEL başlangıç karesi (tam boy, önünde boş alan).
4. HAREKET: Wan2.2 TI2V 5B Q5_K_M + Turbo LoRA + taew2_2 (4 adım, 49 kare ~8 dk). Tek basit eylem prompt'u. Bozuk klip -> yeniden üret ya da o sahnede kamera hareketi.
5. NETLEŞTİRME: Real-ESRGAN realesr-animevideov3 (GitHub xinntao, BSD-3) /home/user/models/esrgan/upscale.py x4 -> 1440 genişlik; sonra ffmpeg minterpolate 30 fps.
6. SES: Chatterbox VO (gerçekçi) + whisper kelime zamanı + Kevin MacLeod müzik (incompetech şu an erişilemiyor: _music/ içindekiler) + ses efektleri (TODO: CC0 SFX paketi).
7. KURGU: story*/film.py (Ken Burns / klip, flaş, kelime kelime sarı altyazı, 'FOOTBALL STORIES #N' rozeti, imza, abone pill). Kapak: Zelva formülü (2-3 kelime dev başlık + yakın plan yüz).
## Ölçülen süreler
Z-Image sahne ~5 dk (sunucu) | Wan 3 sn klip ~8 dk | ESRGAN ~10 sn/kare (CPU, sunucu çalışırken) | Shorts 6 sahne + 2 klip ≈ 45-60 dk | film 2-3 dk ≈ 3-4 saat (arka planda).

## animate (GitHub cth9191/animate, MIT) — KURULDU 01.12 (~/.claude/skills/animate + _skills/animate senkron kopya)
- Kullanıcı: 'bizimki kaliteli olacak ama böyle değil' -> kod çizimi stiller (cut-paper, riso, pixel...) ANA GÖRÜNÜM OLARAK KULLANILMAZ.
- Kullanılacak parçalar: grammar/STORY.md + FORMATS.md (hikâye kuralları), craft.md, tools/review.mjs mantığı (yazı kesilme/çakışma, telefon arayüzü altı, LUFS), kit'in ses sentezi (SFX), şekil-dönüşüm geçişleri. Test: anim_test/history-of-ai export 7 dk (60 sn).

## claude-animated-shorts (GitHub mromidev, MIT) + X referansları — KARAR (kullanıcı 01.12)
- Kullanıcı: 'böyle bir şey yapma; önceki çalışmamız 10 numaraydı (Messi-Yamal), sadece hareketlerde sıkıntı var. Bunları işe yarayan bir şey varsa al diye attım.'
- => three.js/Remotion kod çizimi dünya ve 2D fasulye karakterler KULLANILMAZ (prototip silindi). Görünüm = bizim Z-Image çizimlerimiz + Wan hareketi.
- ALINANLAR (sadece bilgi): _skills/claude-animated-shorts/references/STYLE_BIBLE.md senaryo formülü + kamera kuralları; templates/audio/sfx_gen.py (sentez SFX: vuruş, whoosh, file, tribün uğultusu) gerekirse.
- Senaryo formülü (20/20 viral video + @fuckscales 8M kanal): 1) kanca = paradoks, ilk cümle, kurulum yok; 2) 1-2 satır ortam (yıl, yer, sayı); 3) 3-6 tırmanış + kısa karakter replikleri ('Kill him now!' / 'He didn't.'); 4) gizem sorusu; 5) 'You see,' -> asıl neden; 6) ironik kapanış, video son kelimede biter; İSMİ SONA SAKLA ('His name was ...'). 3.7 kelime/sn, duraksız. Süre 45-70 sn.
- Kamera: zamanın çoğu yavaş itme, hareketler ease-out patlama (8-10 kare), sert kesme az; nesne takip geçişi, 6-8 kare çapraz geçiş.
- @fuckscales görünüm notu: AŞIRI yüz ifadeleri, yakın plan yüz / geniş plan dönüşümlü, doygun renk + dramatik ışık, küçük sarı altyazı.

## 02.12 kullanıcı 'içine göm' — AutoClip + Upsampler
- AutoClip (github.com/zhouxiaoka/autoclip, MIT): açık kaynak OpusClip muadili — uzun videodan otomatik an seçme, dikey kadraj, altyazı, kapak, 'ilk 3 saniye' kancası, CapCut/Premiere'e proje çıkışı, Claude Code MCP. Klon: _skills/autoclip (196 MB, senkron DIŞI; yeni makinede `git clone --depth 1 https://github.com/zhouxiaoka/autoclip _skills/autoclip`).
  - Engel: analiz için LLM sağlayıcı ister (DashScope/OpenAI/Gemini anahtarı = ücretli -> YOK) ya da yerel Ollama (bulut CPU'da çok yavaş; kullanıcının PC GPU'sunda olabilir).
  - Hemen işe yarayan: templates-catalog/ (36 HTML/CSS altyazı-başlık şablonu: red_list_hook, impact_red, kinetic_slam_pro, dynamic_word_shout, split_headline_pop, stats_kpi...) -> kendi overlay'lerimiz için tasarım kaynağı; skills/autoclip/SKILL.md 'ilk 3 sn kanca' kuralları.
- Upsampler (upsampler.com/free-video-generator-no-signup): ücretsiz WEB servisi, açık kaynak değil, API yok -> otomatik hattımıza girmez (bot koruması aşma yok). Kullanıcı elle deneyebilir; çıktısı bize gönderilirse kurguda kullanılır (lisans/telif kontrolüyle).
