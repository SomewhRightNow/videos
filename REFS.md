# REFERANS ARAÇLAR (kullanıcı ekledi, 21.11) — /home/user/Filmler/_refs/
Bootstrap her oturumda arka planda klonlar (GitHub'a senkron edilmez, 690 MB). Hepsi ücretsiz/açık kaynak. Python betiklerini `python3 <yol>` ile çalıştır (`-I` ile değil: modüller betik klasöründen yükleniyor).

## 1. ffmpeg-skill (kajisho5, MIT) — EN ÇOK KULLANILACAK
42 yerel FFmpeg aracı, sadece Python stdlib, bulut yok. Betikler: _refs/ffmpeg-skill/scripts/
- check.py <video> --platform youtube-shorts : TESLİM ÖNCESİ ZORUNLU KONTROL (9:16, 1080x1920, fps, -14 LUFS, true peak). Keeper videosunda denendi: hepsi PASS.
- scenes.py <video|mp3> --beats : vuruş ızgarası (hype edit kesmeleri için; FSM Acceleration'da güven 0.28 çıktı -> bu parçada kendi enerji analizimiz daha iyi). --highlights N --target 60 : uzun özetten en iyi anları seçer. --shots : sahne kesmeleri.
- cut.py --segments ... --snap beats : kesmeleri vuruşa oturtur.
- caption.py --srt / --transcribe --animate pop --karaoke : altyazı yakma (Whisper varsa).
- fit.py --aspect 9:16 : dikey çerçeve (bizde ZOOM YOK kuralı: --fit pad kullan, crop değil).
- speedramp.py, freeze.py : yavaş çekim / donma karesi. loudness.py : -14 LUFS.
- references/gotchas.md : yaygın hatalar.

## 2. rea-video (JuneYaooo, Apache-2.0) — REFERANS VİDEO ÇÖZÜMLEME
Bir videoyu sahne sahne çözer: çekim mi, yapay zekâ mı, kodla mı yapılmış, nasıl yeniden yapılır. Çıktı: report.html + VIDEO.md. Çevrimdışı mod ücretsiz (görüntü modeli API'si opsiyonel, KULLANMA - ücretli).
Kullanım: kullanıcı "şu tarz yap" diye TikTok/X referansı verince -> indir -> rea-video ile kesme süreleri, kurgu ritmi, yazı yerleşimi çıkar -> şablona uygula (ör. HYPE EDIT ŞABLONU). Kurulum: cd _refs/rea-video && pip install -e . (skills/rea-video/ talimatları).

## 3. lemo-opuscar (lemomo-ai) — 99 KOD FİLM STİLİ
Her stil = styles/<ad>/STYLE.md (kodla film tarifi). Kanal için uygun olanlar: news-package, caption-news, briefing-board, telestrator (taktik çizimi!), map-explainer, transit-map, text-flash-cuts, countdown (TOP 5 için), game-show (quiz için), halftone-dossier, newsreel (ON THIS DAY / CLASSIC için), dataviz, hardcore-info, spy-titles, kino-montage.
Kullanım: yeni seri/format tasarlarken ilgili STYLE.md'yi oku, kendi motorumuza (_engine) uyarla. Lisans: LICENSE dosyası parça parça; stil fikri serbest, demo varlıkları kopyalama.

## 4. OpenMontage (OpenMontageInc, AGPLv3) — AJAN VİDEO ÜRETİM HATTI
Araştırma -> senaryo -> varlık -> kurgu -> render (Remotion). pipeline_defs/: documentary-montage, clip-factory (uzun videodan çok kısa çıkarma), cinematic, animated-explainer, localization-dub (TR dublaj için fikir). Ücretsiz stok görüntü/arşivden gerçek hareketli klip korpusu kurabiliyor.
Kullanım: belgesel/uzun format ve "clip-factory" mantığı için referans; doğrudan kurmak ağır (Node + Remotion). AGPL: kodu değiştirip dağıtmıyoruz, sadece içeride kullanım -> sorun yok.

## 5. last30days-skill (mvanhorn, MIT) — SON 30 GÜNDE İNSANLAR NE KONUŞUYOR (kullanıcı ekledi 22.11)
Reddit, X, YouTube, TikTok, HN, Polymarket, web'deki son 30 günlük gönderileri etkileşime (upvote/beğeni) göre puanlayıp özet çıkarır. Kanal için: hangi futbolcu/olay şu an viral (video fikri), taraftar yorumlarından başlık/yorum sorusu, "tribün videosu" var mı araştırması.
Kurulum: bootstrap _refs/last30days-skill olarak klonlar ve ~/.claude/skills/last30days'e kopyalar -> /last30days <konu> ile çağrılır.
Kullanım (ajan içinde): engine önce bir sorgu planı ister (references/research-runbook.md Step 0.75, --plan - <<'PLAN_EOF' ... ) ya da --auto-resolve. HER ZAMAN --no-browser-cookies (kural: cookie yok).
SINIRLAR (22.11 test): bu ortamda Reddit/HN/DuckDuckGo/Startpage proxy'de KAPALI -> sonuç 0. Ortam izni eklenmek istendi ama servis reddetti; kullanıcı Ayarlar > ortam ağ izinlerinden www.reddit.com, old.reddit.com, hn.algolia.com, html.duckduckgo.com, www.startpage.com ekleyebilir. X/TikTok/Instagram ücretli anahtar (ScrapeCreators 10k ücretsiz kayıt, XAI) veya tarayıcı cookie istiyor -> cookie KULLANMA, ücretli servis yok. YouTube yt-dlp ile çalışır (bot korumasını aşma yok).

## 6. OpenCreator (krillinai, eski adı KrillinAI, Apache-2.0) — İÇERİK ÜRETİCİ ÇALIŞMA ALANI (kullanıcı ekledi 22.11)
Codex CLI tabanlı masaüstü/web uygulaması: video çevirisi (Whisper + LLM, iki dilli altyazı, dublaj, dikey/yatay render), indirici (yt-dlp), kapak/görsel/video üretimi, TTS, kısa video senaryosu, çöp adam animasyonu (packages/stickman-remotion), otomatik klip (geliştirmede).
Yol: _refs/opencreator. Ajan becerileri: skills/krillinai-{cli,subtitle,tts,render-vertical,render-horizontal,cover,pipeline}/SKILL.md.
SINIRLAR: çeviri/görsel/video üretimi/bulut TTS ÜCRETLİ anahtar ister (OpenAI, Aliyun, MiniMax, Kling, Veo...) -> KULLANMA. Ücretsiz kısımlar bizde zaten var (yt-dlp, Whisper/ffmpeg-skill, Kokoro/Supertonic, kendi motorumuz). Cookie gerektiren indirmeler YOK.
İşe yarayan fikirler: dikey videoda İKİ DİLLİ altyazı düzeni (render-vertical: üstte EN, altta TR), altyazı zamanlama/bölme mantığı (references/), stickman-remotion formatı (anlatımlı çizgi animasyon) fikir olarak.

## Editroom (github.com/robbietilton/Editroom, MIT) — 25.11 incelendi
macOS/Swift masaüstü editörü (Apple silicon, Xcode); bulutta ÇALIŞMAZ. İşe yarayan algoritmalar Python'a taşındı:
- `_engine/tools/beats.py şarkı.mp3 [out.json]` -> bpm, beat'ler, bar başları, beat enerjisi, DROP zamanı. HYPE EDIT kesmelerini beat/bar'a oturtmak için (Volatile Reaction testi: 155 BPM, drop ~30.4 sn).
- `_engine/tools/moments.py klip.mp4 [uzunluk=1.0] [adet=8]` -> netlik/pozlama/renk/sarsıntı skoruyla en iyi, çakışmayan anlar. Uzun kaynaktan en güçlü 0.3–1.3 sn kesmeleri seçmek için.
- Fikir olarak alınacaklar: shot uzunluğu = tam sayı beat, kapanış bar sonunda, şarkı bar başında girer; speed ramp (log-hız yumuşatma) — ama gol edit'inde slow-mo kuralı geçerli.
- Diğerleri (Claude MCP ile timeline düzenleme, LUT, loudness) bizde zaten var (ffmpeg loudnorm -14 LUFS, engine.py) veya Mac gerektiriyor.

## every-frame-is-code (motion-kit) — kiselas/every-frame-is-code (MIT) — eklendi 28.11
- Kod ile çizilen hareketli grafik/kısa film kiti: "her kare zamanın saf fonksiyonu" draw(ctx,t); HTML/Canvas/WebGL/Three.js -> headless Chrome ile MP4 (render/render.mjs), kontakt sayfası QA (render/contact-sheet.sh), referans video çözümleme (node render/analyze.mjs ref.mp4 out/ -> çekim/tempo/kesme raporu).
- Kullanım alanımız: kinetik tipografi (08), geçişler (05: iris, push, luma, whip pan), efektler (07: parçacık, glow, grain), beat senkronu (09), 1-3 dk açıklayıcı (14 + runtime/film.js). Yol: _refs/every-frame-is-code ; beceri: ~/.claude/skills/motion-kit.
- Not: chiptune/sentez müzik (16) KULLANMA (kural: sentez müzik yok). Pikselli/retro stil kanal stiline uymaz; sadece kullanıcı isterse.

## cinematic-video-skill — mylxsw/cinematic-video-skill (MIT) — eklendi 28.11
- Remotion (React) ile sinematik hareketli grafik video iş akışı: brief -> araştırma/doğrulanmış zaman çizelgesi -> hikâye (perdeler, sahneler) -> timeline.json -> sahneler + otomatik yerleşim QA (kırpılan/örtülen yazı yok) -> render. Şablon: template/ (tools/build.sh, contact_sheet.py, audio_check.py, video/qa.mjs). Örnek: examples/openai-2015-2026 (41 sahne).
- Kullanım alanımız: uzun belgesel/tarih videoları (haftada 1 belgesel), şirket/kulüp tarihçesi; timeline.json + yerleşim QA fikri Shorts grafiklerimize de uyar. Yol: _refs/cinematic-video-skill ; beceri: ~/.claude/skills/cinematic-video.
- Not: kendi sentez müzik üreticisi (tools/music.py) KULLANMA (kural); müzik = Kevin MacLeod / orijinal ses. Node + Remotion kurulumu gerekir (template/tools/setup.sh).

## MoneyPrinterTurbo — harry0703/MoneyPrinterTurbo (MIT) — eklendi 29.11
- Ne: konu/anahtar kelime -> LLM senaryo -> stok video (Pexels/Pixabay) -> TTS (Edge/ElevenLabs vb.) -> altyazı (whisper/edge) -> arka plan müziği -> 9:16/16:9 MP4. WebUI + API + CLI (cli.py). Python/moviepy.
- Kullanım alanımız: SADECE parça parça fikir/kod: app/services/subtitle.py (whisper ile kelime zamanlı altyazı + satır düzeltme), video.py (klip birleştirme/kırpma, altyazı yerleşimi), task.py (uçtan uca boru hattı yapısı) -> haber/belgesel şablonlarımızda altyazı zamanlaması için.
- KULLANMA: stok video (Pexels/Pixabay futbolla ilgisiz, kanal kimliğini bozar), içindeki BGM/free-stock müzik (kural: yasak; sadece Kevin MacLeod), Edge TTS (ses yapay; Chatterbox kullanıyoruz), ücretli API'ler (OpenAI/ElevenLabs/Seedance vb. — kural: ücretli servis yok), upload_post (yükleme Zapier ile, sadece 'yükle' deyince). Telif: üretilen içerik bizim kurallarımıza tabi.
- Yol: _refs/moneyprinterturbo
- 29.11 DENEME (mpt1/MPT test.mp4): venv /home/user/.mptvenv; config.toml subtitle_provider=whisper, model small (CPU). Komut: cli.py --video-script "<metin>" --video-source local --video-materials a.mp4,b.jpg --custom-audio-file vo.wav (Chatterbox) --bgm-type none --subtitle-display-mode word_by_word --subtitle-animation pop_spring --font-name BigShoulders-Bold.ttf. ~1 dk'da 1080x1920. Sonuç: kelime kelime altyazı zamanlaması İYİ; ama görsel-senaryo eşleşmesi yok (Fergie yanlış cümlede), siyah boşluklar, 1080p, imza/abone/plaka yok -> tek başına yayınlanmaz; altyazı (subtitle.srt) bizim film.py'lere girdi olarak alınabilir.

## Blender + kodla video (kullanıcı 05.12) — kurulum: `bash setup_blender.sh` (Blender 5.2.5 LTS headless + beceriler), yalnız beceri/ref: `_sync/blender_skills.sh` (bootstrap'ta otomatik)
- _refs/blender: mcp-for-blender (canlı Blender MCP, GPL), blenderwright (MCP + profesyonel iş akışı), blender-skills (28 test edilmiş beceri -> ~/.claude/skills/blender-*), claude-animation-skill (kamera/lens/F-curve kuralları -> 'animation-direction' becerisi), claude-blender-skills (blender-film/forest/car-film), escapement (36 sn film, Blender headless Python, sadece entegre GPU).
- NE İÇİN: insan karakteri DEĞİL (27.11 Blender mankenleri 'robot gibi' bulundu) -> karakterler Z-Image/Wan'da kalır. Blender = veri/obje/ortam sahneleri: 3D puan tablosu (mu5/blender/table.py), skor tabelası, sayaç, kupa/forma/top ürün çekimi, stadyum uçuşu, kamera hareketleri, başlık/kapak 3D yazıları. Bulut CPU: 1080x1920 32spp ~10-20 sn/kare; PC GPU (RX 9070 XT, HIP) çok daha hızlı.
- _refs/video8 (X @lwssfxhj 04.12): awesome-opus5-5-videos (700+ video prompt), lemo-opuscar (99 stil), mg-styles-15 (15 MG efekti + kod), pdoom-video/PDoomVideo (kodla müzik klibi 4K60), ClaudeAnimationBase (31 ifadeli çizgi karakter), awesome-claude-5-5-videos, opus-video-prompts. Kullanım: yeni format/efekt ararken önce buradaki prompt ve kodlara bak.

## SİNEMATİK / ANİMASYON KALİTE ARAÇLARI (12.12, kullanıcı: 'github araştır, sinematik/film tadında iyileştirme malzemelerini göm; Mbappé'nin kaydığı gibi hareketli şeyleri animasyonla yapabilecek kıvama gel')
_refs/ altında (bootstrap klonlar):
- **wan2.2** (Wan-Video/Wan2.2, Apache-2.0): Wan2.2-**Animate**-14B = HAREKET AKTARIMI. Karakter görseli + sürücü video (gerçek maç anı) -> karakter aynı hareketi yapar (koşu, şut, kayma, sevinç). Mod 'animation/Move'. GPU'da ComfyUI ile: QuantStack/Wan2.2-Animate-14B-GGUF Q4_K_M (11.5 GB, 16 GB VRAM). Sürücü video SADECE hareket kaynağı, videoda gösterilmez. Ayrıntı: kanal1_anim/mbp_emirates/GPU_JOB.md bölüm 3.
- **comfyui-wanvideowrapper** (kijai): Animate/VACE için alternatif ComfyUI düğümleri (pose/depth kontrol, uzun video).
- **comfyui-gguf** (city96): GGUF modelleri ComfyUI'da yükler (AMD 16 GB'ta şart).
- **rtmlib** (Tau-J, Apache-2.0): DWPose iskelet çıkarma, CPU/onnxruntime, bulutta çalışır. Araç: `_engine/tools/pose_video.py in.mp4 out_pose.mp4 [--track-x 0.5]` (modeller HF yzd-v/DWPose -> /dev/shm/dwp; download.openmmlab.com ENGELLİ). Sürücü videoyu dikey takip kırpması + iskelet kontrolü için.
- **comfyui-seedvr2_videoupscaler** (numz): SeedVR2 video büyütme — kare arası tutarlı, ESRGAN'ın 'çizgi film keskinliği' yok. GPU'da klipler için tercih; AMD'de çalışmazsa ESRGAN.
- **depth-anything-v2** (Apache-2.0 small): derinlik. Araç: `_engine/tools/depth_parallax.py in.jpg out.mp4 --w 1440 --h 2560 --dur 4 --move dolly|truck|orbit` = 2.5D '3D Ken Burns' (yakın nesne arka plandan çok kayar; düz zoom yerine). Model HF onnx-community/depth-anything-v2-small -> /dev/shm/dav2/model.onnx. Bulut CPU ~1 sn/kare 1440p.
- **spectral_film_lut** (janlohse): gerçek film stoklarından .cube LUT üretir (GUI; gerekirse). Hızlı yol bizde: `_engine/tools/film_finish.py in.mp4 out.mp4 [--strength 1]` = hafif filmik S-eğri + sıcak ışık/camgöbeği gölge + halation (ışık etrafı kırmızımsı parlama) + ince gren + vinyet. İNCE tut (YouTube sıkıştırması); animasyonda son geçiş.
- Kurulum (13.12): `bash setup_cine.sh` = Depth Anything V2 Small ONNX + DWPose ONNX + rtmlib (bulutta test edildi: depth_parallax 720x1280 24 kare ~4 sn).
- AMD + ComfyUI: resmi ROCm Windows desteği var (ComfyUI Desktop/Portable AMD), RX 9070 XT destekli, `--reserve-vram 3`.

## KISA ÇEKİM + SES EFEKTİ (12.12, kullanıcı 'gerekli bir şey varsa indir'; ref X @thecreativesys kedi kısası)
- Wan2.2 I2V-A14B GGUF Q4_K_M (QuantStack, high+low noise) + Lightning 4-step LoRA (lightx2v Seko-V1): TI2V-5B'den çok daha iyi fizik/yüz; ilk-son kare modu (WanFirstLastFrameToVideo) ile zıplama/şut gibi hareketler parçalara bölünür. PC ComfyUI. Kurulum: kanal1_anim/boots/GPU_JOB.md.
- ComfyUI-Frame-Interpolation (Fannovel16, RIFE 4.7): 16 -> 32 fps. minterpolate yasağı geçerli; RIFE önce testten geçmeli (boots QC).
- _sfx/ (gitignore, CC0): sfx-kit (wyzowl, 320 efekt: whoosh/impact/riser/pop/slam/applause; catalogue.md, sounds.json) + Meta-open-sound (facebookincubator, Oculus audio pack + enstrüman). Eksik: stadyum kalabalığı, düdük, top vuruşu (sfx-kit'te 2 kick var). Kredi gerekmez (CC0).

## 14.12 YENİ DEPOLAR (kullanıcı: 'bunları oku ve işine yarayanları içine göm') — _refs/repos1412 (bootstrap: _sync/blender_skills.sh)
KULLANILACAK:
- **claude-animated-shorts** (mromidev, MIT) -> beceri `cartoon-3d-short`: 55-70 sn dikey çizgi film hikâye kısası (2D karakter + boyalı 3D dünya, mürekkep çizgi, lens bulanıklığı, kayan kamera), three.js + Remotion, yapay zekâ video üreticisi YOK (yüz kayması/ikileşme sorunu olmaz). Senaryo formülü: kanca (saçma gerçek) -> ortam -> 3-4 adım tırmanış -> kırılma anı -> 'Luckily/Unluckily' -> günlük benzetme -> sonuç -> ters köşe. FAKİRDEN ZENGİNE / tarih / futbol tarihi kısaları için aday hat. Gerekir: Node + Remotion + @remotion/three (bulutta kurulabilir). Referans kareleri yalnız stil çalışması; içerik bizim.
- **video-shotcraft** (Vincentwei1021, Apache-2.0) -> beceri `video-shotcraft`: 124 kamera/hareket 'çekim kartı' (Remotion demo kodlu: kart uçuşu, spotlight, panel ızgarası, uzay kamerası, patlatılmış görünüm) + ses efekti yerleştirme kuralları (references/sound-design.md). Kendi grafiklerimizde (plaka, istatistik kartı, kapanış) hazır hareket sözlüğü olarak kullan. sfx-source.py Freesound kullanır: sadece CC0 seç.
- **ACE-Step 1.5** (ACE-Music, MIT): yerel yapay zekâ MÜZİK üretimi (10 sn-10 dk, enstrümantal seçeneği, 4 GB VRAM'de çalışır, 3090'da şarkı <10 sn). Ürettiğimiz parça bize ait, Content ID'de yok. Kurulum `bash setup_music.sh` (DENENMEDİ). Tercih PC GPU (ROCm betikleri var). Kural: kullanıcı kodla sentez müziği beğenmedi; bu farklı (gerçek enstrüman sesi) -> önce kullanıcıya 2-3 örnek dinlet, onaysız videoya koyma. Futbol Shorts'ta Kevin MacLeod kuralı geçerli.
- **blender-skills** (arjun988, MIT, 95 beceri): seçilen 12 tanesi kuruldu: blender-director, camera-cinematography, cartoon-style, stylized-style, cozy-wholesome-mood, dark-gritty-mood, noir-style, character-artist, set-dressing, scene-assembly, realistic-style, lookdev. Hepsi Blender MCP varsayar; bizde headless bpy ile aynı kurallar uygulanır. Kalan 83'ü (korku/oyun türü vb.) depoda, gerekirse kopyala.
- **OpenMontage** (AGPLv3): _refs/openmontage 11.12 sürümüne güncellendi ('Paste A Video' = referans videodan üretim, ink-theater, backlot). Sadece fikir/kod parçası.
SADECE REFERANS (kurulmadı):
- **mcp-for-blender** (ahujasid, GPL): zaten _refs/blender'da. Canlı Blender arayüzü gerekir -> yalnız kullanıcının PC'sinde anlamlı; bulutta headless bpy daha hızlı.
- **OpenChatCut** (AGPLv3): Remotion tabanlı ajan video editörü (Electron + MCP). Ağır masaüstü uygulaması; bizim ffmpeg/film.py hattımız aynı işi yapıyor. Pro sürümü ücretli -> kullanma.
- **effectcraft** (MIT/Apache, Rust, alfa): After Effects benzeri 308 efektli kompozitör. Alfa + derleme ağır; ileride başlıksız render CLI'si olgunlaşırsa bak.

## 15.12 KONUŞAN KARAKTER / DİYALOG ARAÇLARI (kullanıcı: 'animasyonda konuşuyorlar, diyalog var; GitHub'dan indir, içine göm') — `bash setup_talk.sh`
Hat: senaryo (dialog.json) -> karakter başına ses -> zaman çizelgesi + iki konuşmacı izi + maske -> PC GPU InfiniteTalk -> bulut kurgu.
- **_engine/talk/dialogue.py** (bulut): Kokoro tınısı + Chatterbox Turbo klonu ile karakter başına AYRI ses (voices: kokoro/ref/default), her satır whisper kontrolü (baş/son kelime yutma + ref metni sızması -> otomatik 3 deneme), çekim başına aud/<k>_mix/s1/s2.wav (konuşmacı izleri tam uzunlukta, karşı taraf konuşurken sessiz), masks/<k>_m1/m2.png, cues/ (Rhubarb ağız şekilleri A-H/X), timeline.json (kim ne zaman ne dedi -> konuşmacı renkli altyazı), talk.json (GPU). Medya senkron olmadığı için girdi 'gpu-in-<iş>' dalına itilir.
- **_engine/talk/talk_gpu.py** (PC): ComfyUI API, resmi InfiniteTalk şablonu + uzun çekim zinciri (81 kare pencere, 9 kare bağlam).
- **_engine/comfy_nodes/srn_talk**: WanInfiniteTalkToVideoPara — çekirdek düğüm iki sesi ARDIŞIK ('add') birleştiriyor; biz 'para' (paralel) yapıyoruz -> gerçek karşılıklı konuşma. Kaynak çekirdek koddan import anında kopyalanır (ComfyUI güncellenince bozulmaz; değişirse hata verir).
- **Rhubarb Lip Sync** (_tools/rhubarb, MIT, CPU): sesten ağız şekli zamanlaması -> Blender shape key (blender-facial-shapekeys becerisi, visemes) ya da 2D ağız; GPU yokken 3D karakteri bulutta konuşturmanın yolu.
- _refs/talk/ (sadece kod): MeiGen-AI/InfiniteTalk + MultiTalk (çok kişili konuşma, 'para' mantığının kaynağı), meituan-longcat/LongCat-Video (Avatar 1.5/1.6: çoklu ses akışı, Whisper-Large kodlayıcı, 8 adım), Lightricks/LTX-2 (LTX-2.5: ses+görüntü birlikte, diyalog üretir; 22B), KwaiVGI/LivePortrait (ifade/kafa hareketi aktarımı), workflow_templates (infinitetalk, s2v, ltx2 a2v/ia2v, humo, chatterbox dialog JSON'ları). workflow_templates DEPOSUNU TAM KLONLAMA: 11 GB, 15.12'de diski doldurdu.
- Bilinen: Chatterbox Turbo prepare_conditionals(norm_loudness=True) float64 hatası verir -> False. Turbo referans wav'ın METNİNİ okuyabiliyor (t2 hatası) -> whisper kontrolü şart. Sistem python'unda faster_whisper'a dosya yolu verme (av sürüm hatası) -> 16 kHz numpy.
- Karşılaştırma (Aralık 2026): Wan2.2-S2V (tek kişi, tüm vücut, 16 fps), InfiniteTalk (1-2 kişi, maske, sınırsız uzunluk, 25 fps) <- SEÇİLEN, LongCat-Avatar 1.6 (çoklu, kaliteli ama ağır), LTX-2.5 (sesi kendi üretir; bizim karakter seslerimizi korumak için A2V gerekir), HuMo (metin+görsel+ses). Ücretli (HeyGen, sync.so, Veo) YOK.

## 15.12 KISA DRAMA (short drama / micro drama) SENARYO BECERİLERİ + video8 güncellemesi
Kullanıcı 15.12 'işine yarayacak bir şey varsa yeri gelirse kullanırsın'. _refs senkron dışı -> başka hesapta şu komutlarla kur:
  git clone --depth 1 --filter=blob:limit=2m https://github.com/UnderleveledBuilder/awesome-short-drama-skills _refs/short-drama  (sonra .git ve evals/ silinebilir)
  mkdir -p _refs/short-drama-skills && cd _refs/short-drama-skills && for r in zenstory-ai/drama-skills jtydhr88/screenwriting-skills Hao0321/ai-short-drama zhu5859243-free/hongguo-shortdrama-screenwriting adoria111/emma-screenwriting-skills; do git clone --depth 1 --filter=blob:limit=1m https://github.com/$r ${r//\//__}; done
- awesome-short-drama-skills: 121 Çin kısa drama/manju becerisinin listesi + Opus/GPT ile kör karşılaştırma sonuçları (README.en.md). İngilizce örnek senaryolar: web/samples/en/ (revenge, contract-marriage, werewolf).
- En iyi çıkanlar (_refs/short-drama-skills, metinler ÇİNCE, SKILL.md biçimi): SENARYO: zenstory drama-skills (kısa replik, her karakter farklı konuşur, duygu nesneyle), jtydhr88 screenwriting-skills (duygu eylemle, iç ses yok), emma (ölçülü diyalog, kanıt merdiveni, her zaferin bedeli); DİZİ PLANI: hongguo-shortdrama-screenwriting (3-5 bölümde bir tur: kanıt -> karşı hamle -> tur sonu); FİKİR: Hao0321 ai-short-drama (en taze öncüller, güçlü görsel kanca).
- KULLANIM: KONUŞAN/DİYALOGLU ANİMASYON hattı (dialog.json) ve aile/intikam dramaları nişi için senaryo yazarken bu kuralları uygula: replik kısa + alt metin, duygu nesne/eylemle, her bölüm sonu kanca, tur yapısı. Taslaktaki numara/kontrol listelerini üretimden önce sil.
- video8 güncellendi (15.12): mg-styles-15 (+34 dosya, 14.12 sürümü), pdoom-video, PDoomVideo. awesome-opus5-5-videos, awesome-claude-5-5-videos, opus-video-prompts, lemo-opuscar değişmemiş.

## 28.12 EKİPSİZ FİLM ARAÇLARI (X @nuannuan_share 2137364463527563705, 12 depo incelendi) -> `bash setup_film12.sh moge|insan|hyper|hepsi` (/dev/shm/film12, ~14 sn)
GÖMÜLEN 4 araç:
- MoGe-2 (microsoft/MoGe, MIT): tek fotoğraftan gerçek 3D geometri. `_engine/tools/moge_move.py` = fotoğrafta gerçek kamera hareketi (dolly/truck/orbit/rise, --shake); CPU'da 90 kare 720p ~18 sn. depth_parallax.py yerine önce bunu dene.
- camera_shakify verisi (EatTheFuture, veri CC0): `_engine/tools/handheld.py` shake()/warp() = gerçek elde çekim titreşimi (shake_data.json). 3D ve foto çekimlerine az miktarda ekle, 'bilgisayar kamerası' hissi gider.
- MPFB2 (makehumancommunity, araç GPL, üretilen insan CC0): `_engine/tools/insan.py` insan(cinsiyet, yas, kas, kilo, yer, renk, iskelet) = Blender'da 163 kemikli insan. Uzak/orta plan işçi, kalabalık, ölçek figürü için; yakın yüz planı Z-Image/Wan'da kalır.
- HyperFrames (heygen-com, Apache-2.0): HTML -> MP4 hareketli grafik (sayaç, şema, yazı). Komut `hf` (kullanım verisi gönderimi kapalı sarmalayıcı). 'events/share/publish' komutları KULLANILMAZ (dışarı veri gönderir).
ALINMAYAN 8: mcp-for-blender (zaten _refs/blender'da) · OpenUSD (Blender'da hazır var) · infinigen (çok ağır, eski Blender 4.2 ister; sadece not) · BlenderGIS (harita sunucusu bu ortamda kapalı, terra.py + NOAA verisi yeterli) · Gaffer (sadece arayüz) · sam-3d-objects (32 GB NVIDIA ister, PC AMD 16 GB) · freemocap (çok kameralı çekim ister; pose_video.py var) · MMAudio (ağırlıklar CC BY-NC = ticari yasak, para kazanacak kanalda KULLANMA).
- `_engine/tools/top_dikis.py`: Blender'da 32 parçalı futbol topu, son panel açık, iplik ve iğne (CPU Cycles).

## 28.12 EKRAN KARTSIZ WEB 3D (X @ignora_xyz 2137624815083332086, 10 depo incelendi) -> `bash setup_web3d.sh` (15 sn, /dev/shm/web3d)
GÖMÜLEN 6: three.js (MIT, motor) · postprocessing (zlib, ışıma + alan derinliği) · paper-design/shaders (Apache-2.0, 30 hareketli arka plan: god-rays, smoke-ring, water, neuro-noise, liquid-metal…) · spark (World Labs, MIT, 3B tarama/gaussian splat içinde gerçek kamera) · threejs-skills (CloudAI-X, MIT, 13 konu notu -> _skills/threejs-video/konular) · webgpu-claude-skill (MIT, TSL notları).
Araç: `_engine/tools/web3d/render.js` (sahne.js -> mp4/png, kare kare, çok işçili). Beceri: threejs-video. ÖLÇÜM (4 çekirdek, GPU yok): ışık huzmesi 720p 0,93 sn/kare, tarama 1,2 sn/kare, ışık+alan derinliği sahnesi 720p 0,43 · 1080p 0,96. Splat dosyalarının LİSANSI ayrıca kontrol edilir (sparkjs örnekleri videoya konmaz).
Blender Cycles hız bulgusu: 8 örnek + OIDN + use_persistent_data = 720p ~6 sn/kare (36 örnek 27 sn idi), görüntü temiz.
ALINMAYAN 4: mcp-for-blender (açık Blender penceresi ister; bulutta doğrudan bpy kullanıyoruz) · react-three-fiber + drei (web sayfası için React katmanı; cartoon-3d-short zaten Remotion ile kullanıyor) · model-viewer (web sayfasında ürün gösterme).

## 28.12 OYUN STÜDYOSU LİSTESİ (X @Ainne_Queen 2137288856588165269, 14 depo) — asıl kazanç: GÖRSEL ÇITA kuralı (CLAUDE.md)
Zaten bizde: mcp-for-blender (bpy doğrudan), ACE-Step 1.5 (setup_music.sh), Kokoro, HyperFrames (setup_film12.sh), infinigen (not).
KULLANILMAZ: HunyuanVideo-Foley + HY-Motion 1.0 -> lisans çıktının AB/İngiltere/G. Kore'de gösterilmesini YASAKLIYOR ('Output … outside the Territory'), YouTube küresel olduğu için uygun değil. TRELLIS.2 (MIT, fotoğraftan 3D) en az 24 GB NVIDIA ister; UniRig (MIT, otomatik iskelet) CUDA ister -> bulutta çalışmaz; iskelet için MPFB2/Rigify, nesne için elle Blender. Unity MCP, Mirror, LLMUnity, Claude-Code-Game-Studios, ramenvr/autopilot sadece oyun motoru için.
Video dersi (15 kare): dev ölçek + insan boyu referans, hız hissi (alçak takip kamerası, bulanıklık), uçuşan parça/duman, tek baskın renk + sıcak-soğuk karşıtlık, birinci şahıs/omuz üstü bakış.

## 28.12 GERÇEKÇİ 3D HATTI (ball1; ekran kartı yok)
- `_engine/tools/polyhaven.py <klasör> hdri:ad:4k tex:ad:2k model:ad:1k`: Poly Haven CC0 ışık (HDRI), doku, eşya indirir. Gerçekçi ortamın ana kaynağı; önce api.polyhaven.com/assets?t=models|textures ile ad ara.
- `kanal4/ball1/kit.py`: basla(HDRI) / pbr(doku+ton+kir) / masa / spot / alan / toz / kamera (el titremesi+odak) / anahtar (şekil dönüşümü) / ciz. `sahne2.py`: cim() gerçek ot, lamba(), yagmur(), insan siluetleri, kale ağı.
- `kanal4/ball1/ara.py` + `splat.c`: Blender 3-12 kare/sn + Vector+Z geçişi -> 24 kare/sn gerçek hareket + hareket bulanıklığı (derinlik testli ileri saçılım). Çizim süresini 3-6 kat azaltır, yüz/nesne esnetmez.
- AYAR: 1280x720, 3 örnek + OIDN, 2 sıçrama, ışık ağacı kapalı, toz ışıması emission_sampling NONE = ~3,3 sn/kare (4 çekirdek). 5 örnekle gözle fark yok.
- `isci.py`: kilitli, kaldığı yerden devam eden çizim işçisi.

## 29.12 FUTBOLCU + GERÇEK GÖVDELİ TRİBÜN (_engine/tools/futbolcu.py)
- Ne yapar: MPFB2 gövdesinden 14 sn'de 12 karakter kütüphanesi (.blend): `oyuncu` (sırtında numara, bol forma), `yatan` (yerde acı çeken kaleci), `sey0-9` (zıplayan/kol kaldıran/yuhalayan seyirci, gömlek ve ten rengi nesneye göre rastgele). İki poz arasında şekil anahtarıyla canlanır.
- Kullanım örneği: live/goal1000/cek.py -> `adam()`, `tribun()` (2.000+ seyirci). ÖNEMLİ: seyirciler KOLEKSİYON ÖRNEĞİ olarak konur (instance_collection); her birine ayrı nesne verilirse şekil anahtarı yüzünden gövde kopyalanır, bellek patlar.
- Yüz gösterilmez: arkadan, tepeden ya da uzaktan. Gerçek kişiye benzetme yok.
- Aynı dosyada: `kale2()` (top çarpınca şişen file), `buyutme()` (yazıyı gerçekten büyüten büyüteç), `p19` (sahaya akan kalabalık), `yaprak()` (yapraklı sayaç).
- Gerçek ses: Mixkit SFX (ücretsiz lisans, https://assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3): yuh 463, stat 2110/2111, zafer 462/3022, flaş patlatan gazeteciler 432, top vuruşu 2099, ıslıklı tribün 436, daktilo 1364/1365.

## 30.12 YÜKLEME YARDIMCILARI
- `_engine/tools/lfs_dal.sh <dal> - "<mesaj>" ad.mp4=/yol ad.jpg=/yol ...`: çalışma ağacına dokunmadan tek commit'lik yükleme dalı kurar (mp4 LFS, diğerleri düz). Önce `mkdir -p /dev/shm/k`. Sonra `git push --force-with-lease=<dal>:<eski sha> origin <dal>`; media.githubusercontent.com bağlantısı 200 + doğru boyut vermeli.
- `_engine/tools/baslik_denet.py "<başlık>" --konu "a,b" --aciklama "<ilk satır>"`: başlık hedefleme denetimi (konu ilk 40 karakterde mi).

## 31.12 İSABET ORANI ARACI
- `_niche/isabet.py ara|kanal|rapor` (~6 dk, arka planda): 18 konu ailesinde 90 günden genç kanalların yüzde kaçı 1B/10B/100B izlenmeyi geçiyor. gece.py'nin tamamlayıcısı: gece.py 'ne patladı', isabet.py 'deneyenlerin kaçı tuttu' sorusunu cevaplar. Konu önermeden önce ikisi de bakılır.

## 31.12 UÇAK / KÜRE / TABLO / DEFTER KİTİ (kanal4/nhfilm)
- ac3d.py + ucak.py: FlightGear .ac modelini Blender'a alır, markasız 8K boya. birles.py: seyrek çizim + hareket vektörü -> 24 fps, gerçek zemin üstüne. kure.js: dünya, rota, tarih çizgisi. tablo.js: yapraklı tablo. defter.js: el yazılı defter. ek3d.py: yelkenli + kargo ambarı.
- SALINCAK SİSTEMİ (kanal4/swing1, yeniden kullanılır): hareket.py (salınım yükseklikleri) -> kur.py (gerçek şehir verisi) -> onizle.sh (270p, ~25 dk) -> ciz2.sh <klasör> 1440 (kaldığı yerden devam eder, ~25 sn/kare) -> kurgu2.py (metre sayacı + ses) -> kapak2.py. Başka yapı/şehir için konum ve veri değişir.
