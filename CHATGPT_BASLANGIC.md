# Başka bir yapay zekâya (ChatGPT / Codex) geçiş: başlangıç notu
13.12.2026. Bu depo (GitHub SomewhRightNow/videos, `workspace` dalı), YouTube kanalı **Somewhere Right Now (@somewhrightnow)** için tek ortak hafızadır. Kanal global, İngilizce futbol Shorts kanalıdır. Kullanıcı Türkçe yazar; ona kısa ve Türkçe cevap ver. Kalıcı bilgi burada, düz dosyalardadır; yapay zekânın kendi hafızasında değildir.

## 1. Önce bunları oku (sırayla)
1. **AGENTS.md**: Kalıcı kurallar, CLAUDE.md'nin birebir kopyasıdır. Kaynak CLAUDE.md'dir; yeni kuralı oraya yaz.
2. **HANDOFF.md**: En üstteki girişler son durumu ve açık işleri gösterir.
3. **OPERASYON.md**: Kullanılan klipler, yüklemeler, strateji ve stil. Bir görüntü yalnızca BİR KEZ kullanılır; bunu buradan kontrol et.
4. İşe göre şunlara bak:
   - GPU_WORKER.md: yerel GPU hattı ve dersler
   - REFS.md: araçlar
   - PLAYLISTS.md: oynatma listeleri
   - _skills/STORY_CRAFT.md: animasyon senaryosu
5. **konusmalar/<son tarih>.md**: Son sohbet. Kaldığın yerden devam et.

## 2. En önemli kurallar (tamamı AGENTS.md'de)
- Yükleme yalnızca kullanıcı "yükle" deyince yapılır. Teslimde şunlar verilir: dosya + künye (düz kopyalanabilir metin; platform başına başlık, açıklama ve "Playlist:" satırı) + tek satır telif riski + topluluk kuralı riski.
- Başlık her zaman merak kancasıdır; yanlış iddia ve clickbait yok. İstisna: canlı gol kliplerinin başlığı "<İSİM> GOAL! …" biçimindedir.
- Sıralama videoları geri sayım yapar (#N → #1, en büyük en sonda). Altta sabit kırmızı SUBSCRIBE pill'i (zil + sarı vaat satırı) ve @somewhrightnow imza sekmesi bulunur.
- Müzik: şarkı yok, free-stock yok. Yalnızca Kevin MacLeod (CC BY, kredisi açıklamaya yazılır) ya da kaynağın kendi sesi kullanılır. Ses -14 LUFS olur.
- Yükleme kopyası: 1440x2560 (Shorts) veya 2560x1440, crf 16, maxrate 45M, bt709.
- Gerçek oyuncular karikatür olarak çizilir: benzemeli ama açıkça animasyon olmalı. Bilgiler 2 kaynakla doğrulanır.
- Yayın görüntüsünde Content ID riski yüksektir. UEFA ihtarı 24.02.2027'ye kadar geçerli, ayrıntısı AGENTS.md'de.
- Yasaklar:
  - ücretli servis
  - kullanıcıdan şifre veya çerez istemek
  - X'e giriş yapmak, X'te paylaşım, beğeni ya da yorum
  - bot korumasını aşmak
  - Content ID atlatma hileleri
  - kullanıcının e-postasını dış servislere göndermek
- Her iş bitince kullanıcıya kısa bir bildirim at: ne bitti + telif riski.

## 3. İki çalışma ortamı
**Bulut (Linux):** `/home/user/Filmler` (bu depo).
- Kurulum betikleri: `setup.sh`, `setup_ml.sh`, `setup_anim.sh`, `setup_tts.sh`, `setup_cine.sh`
- Video motoru: `_engine/engine.py`

**Yerel PC (Windows, GPU işçisi):** `C:\Filmler\ws` = aynı depo.
- GPU: AMD RX 9070 XT 16 GB (Vulkan).
- Görsel ve hareket: `C:\Filmler\sdcpp\sd-cli.exe`
  - Z-Image Turbo Q8 ile görsel üretilir.
  - Wan2.2 TI2V-5B Q8 ile hareket üretilir: 49 kare, 20 adım, `--vae-tiling`. Yerel çözünürlük kullanılır (1280x704 / 704x1280).
- Büyütme: `C:\Filmler\esrgan` (Real-ESRGAN, animevideov3 x2).
- Ses: `C:\Filmler\ttsvenv` (Chatterbox Turbo). Her satır faster-whisper ile kontrol edilir; bozuk satır farklı tohumla yeniden üretilir.
- GPU betikleri: `C:\Filmler\gpu_scripts\*.ps1/.py` (gen_anim, mot_anim, up_anim…). **Bunlar GitHub'da yok**, yalnızca o bilgisayarda (ve aktarım paketinde) bulunur.
- Python: `Python312\python.exe -I -X utf8`.
- GPU üretimi ile Chatterbox'ı aynı anda çalıştırma; RAM yetmez.

## 4. Üretim hatları (örnek klasörlerle)
- **Canlı gol (birinci öncelik):** Tribünden telefonla çekilmiş video düz klibe çevrilir (`pm1/deniz.py`, `cmb1/plain.py`, `_live/hizli.py`). Yayın görüntüsü kullanılmaz; görüntü yoksa video da yok.
- **Animasyon "What If":** Z-Image ile sahne → Wan ile hareket (GPU) → ESRGAN → Chatterbox seslendirme + whisper ile kelime zamanları → `film.py` (tam ekran, dev #numara, isim + arma kartı, aktif kelime sarı kutuda). Örnekler: `hm1/`, `tbf1/`.
- **Gerçek formalı karikatür (13.12, `tbf1/`):**
  1. `kitcomp.py`: Commons'tan oyuncu fotoğrafı + resmi forma ürün fotoğrafı gövdeye birleştirilir. Oyuncu fotoğrafı önden çekilmiş olmalı.
  2. `kit_i2i.py`: iki geçiş, 0.55 + 0.50.
  3. `logo_fix.py`: bozuk sponsor ya da arma yazısını gerçek fotoğraftan düzeltir.
- **Haber / maç önü Short:** `bca1/film2.py`. Fotoğraf, puan tablosu ve armalar ESPN API'den gelir; arma adresi `a.espncdn.com/i/teamlogos/soccer/500/<id>.png`.

## 5. Yükleme akışı
1. Video, tek commit'lik bir `up-<isim>` dalına konur.
2. Ham adres: `https://raw.githubusercontent.com/SomewhRightNow/videos/up-<isim>/<dosya>.mp4`.
3. Zapier YouTube `youtube_upload_video` çağrılır: category 17, public, made_for_kids false.
4. Zapier bağlantısı hesaba bağlıdır; yeni araçta kullanıcı kendi Zapier + YouTube bağlantısını kurmalıdır.

## 6. Claude'dan kendiliğinden taşınmayanlar (elle yap)
- **Otomatik senkron:** Claude Code kancaları her mesajdan önce `_sync/live.sh`, her cevaptan sonra konuşma kaydı + `srn_sync.sh push` çalıştırıyordu. Başka araçta elle yap:
  - Bulutta: işe başlarken `bash _sync/srn_sync.sh pull`; iş bitince konuşma özetini `konusmalar/<tarih>.md`'ye ekle, sonra `bash _sync/srn_sync.sh push`.
  - Yerel Windows'ta: düz `git pull` / `git add <dosyalar>` / `git commit` / `git push`. `_sync` betikleri Linux yolu kullanır, orada çalışmaz.
- **Medya:** Videolar ve görseller senkron edilmez. Bitmiş videolar `up-*` dallarında, yerel çıktılar `<proje>/out/` klasörlerindedir.
- **Beceriler (`_skills/`):** Okunabilirler ama otomatik tetiklenmezler; gerektiğinde dosyayı aç ve oku.
- **Hafıza kuralı:** Yeni kural CLAUDE.md'ye (AGENTS.md senkronda kendiliğinden kopyalanır), yeni bilgi OPERASYON.md'ye, durum HANDOFF.md'ye yazılır.
