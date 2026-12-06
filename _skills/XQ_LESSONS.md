# X referansları (kullanıcı 06.12 'kaliteyi gör, örnek al') — Seedance 2.5 / GPT Image 2 (ÜCRETLİ, biz KULLANMAYIZ; teknikleri kendi hattımıza çeviriyoruz)
Kaynak tam prompt'lar: prompt_<id>.txt (api.fxtwitter.com). Kareler: <id>_0_sheet.jpg, photo_khan.jpg. (videolar disk için silindi)

1. Goodmanprotocol 2129268611714064413 — 30 sn TEK PLAN: kamera kadının arkasından takip eder, ÇEVRE değişir (sabah sokak -> pazar -> fil -> sonbahar ışığı -> konfeti kalabalık -> kış gece -> havai fişek). Prompt yapısı: zaman kodlu bloklar '0–4s | BAŞLIK: ...', her blokta referans görsel, 'uninterrupted camera motion, seamless environmental transformations'.
   BİZE: 'aynı kahraman sırtı/silueti sabit, dünya değişir' = sezon/yıl/kariyer geçişleri (ör. bir oyuncunun kariyeri: Sporting -> Man Utd -> Real -> Al Nassr). Bizde: aynı arka-plan pozunu her sahnede KORU (sırttan, ortada, aynı ölçek) + luma/morph geçiş -> tek plan illüzyonu.
2. JohnSmith5912 2129207119337652293 — 'gerçek el kamerası anısı + rüya mantığı': çimen hizasında kamera, ön planda net çimen, sığ alan derinliği, lens flare, toz; sabun köpüğü içinde anılar (sürreal ama fiziksel). Prompt: önce GENEL HİS (bright, nostalgic, slightly uncanny), sonra ORTAM/IŞIK/RENK paleti, sonra 'No text. No cartoon look. No plastic CGI. No beauty filter.' negatif listesi, sonra 'Shot 1 — ...' plan plan yönetim.
   BİZE: TEK metafor nesnesi (baloncuk = anı) + gerçekçi doku dili; prompt'larımıza negatif liste ve renk paleti satırı ekle.
3. AIwithkhan 2129227747688128616 (GPT Image 2 poster) — DEV YAZI ÖZNENİN ARKASINDA ('GAME ON' figürün arkasında, figür yazının önünde), yansıyan zemin, tek renk zemin + ikincil küçük yazı listesi.
   BİZE: kapak/thumbnail ve kanca karesi = arka plan + DEV YAZI + kesilmiş özne (rembg/SAM) üstte. (Uygulama HAZIR: `/home/user/.sdvenv/bin/python _engine/tools/text_behind.py in.jpg out.jpg "DEV YAZI" --y 0.3`, rembg isnet ile özne yazının önüne gelir; 06.12 test edildi). Marka logolarını KOPYALAMA.
4. AIwithkhan 2129118999904715087 — 'ultra-realistic personal home video' spor salonu; referans görsel = yüz kimliği; doğal ışık, el kamerası.
5. YourAlphaMom 2129294896087318873 — 30 sn komedi, profesyonel prompt şablonu: CHARACTER (kimlik + tutarlılık kuralları) / CAMERA (DV 16mm el kamerası, küçük sarsıntı, gecikmeli odak, kusurlu kadraj) / LOOK AND LIGHTING / 'Use direct cuts and simple match cuts' / SHOT n — zaman aralığı | başlık / FIRST FRAME (ilk kare tam tarif) / tam DİYALOG + punchline.
   Not: içerikte cinsel çağrışım var -> TOPLULUK KURALI: bu kısmı örnek ALMA; sadece prompt YAPISI.

## Hattımıza aktarılan kurallar (scenes.py / GPU işleri)
- Her sahne prompt'u: [his/ton] + [özne kimlik bloğu, sahneden sahneye AYNI] + [kamera: lens, yükseklik, hareket] + [ışık/renk paleti] + [FIRST FRAME tarifi] + [negatif: no text, no logos, no cartoon (3D için 'no plastic CGI'), no extra people].
- Plan süreleri zaman koduyla yazılır (0–4s ...), toplam 30-45 sn.
- Tek plan/çevre dönüşümü: kahraman kadrajda aynı yer/ölçek, geçiş luma/morph.
- Gerçek oyuncuları gerçekçi/deepfake yapmıyoruz (karikatür kuralı); 'ultra-realistic' sadece kurgusal karakterler (taraftar, çocuk) için.
