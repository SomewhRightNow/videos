# GPU İŞİ: mu5 (Man United dibe vurdu — DİKEY 9:16 Short, Pixar tarzı duygusal 3D) — 05.12
- Talimat: GPU_WORKER.md (bölüm 3 hareket ayarı: turbo YOK, --steps 20 --cfg-scale 5.0, tam wan2.2_vae, --vae-tiling, negatif prompt).
- Girdi: mu5/scenes.py (S 8 görsel, M 6 hareket), mu5/style_pixar.txt (style_3d değil!), mu5/job.json (736x1280 görsel; hareket 704x1280).
- İki son sahne var (e_win, e_loss): İKİSİNİ de üret; bulut maç sonucuna göre seçer.
- Çıktı: dal gpu-mu5 -> out/img, out/up (x4), out/mot, out/clips/<k> (x2 ham kareler), out/QC.md (yüz kayması olan klibi kes).
- Blender sahnesi (3D puan tablosu) BULUTTA hazır: mu5/blender/table.py (5.2 LTS, Cycles). PC'de istenirse GPU ile 4K: `blender -b -P table.py -- out 2160 3840 140 64`.
