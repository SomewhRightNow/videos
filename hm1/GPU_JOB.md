# GPU İŞİ: hm1 (WHAT IF #3 Haaland & Mbappé, YATAY) — 06.12
- Talimat: GPU_WORKER.md bölüm 3 (turbo YOK, --steps 20 --cfg-scale 5.0, tam wan2.2_vae, --vae-tiling, negatif prompt).
- Girdi: hm1/scenes.py (S 23 görsel x 2 seed, M 10 hareket), hm1/style.txt (Pixar duygusal 3D), hm1/job.json.
- Kimlik: HAAL/MBAP/PEREZ tarifleri her sahnede aynı; karikatür (açıkça çizim), gerçekçi yüz YOK. Forma armasız/logosuz.
- Çıktı: dal gpu-hm1 -> out/img, out/up (x4), out/mot, out/clips/<k> (x2 ham), out/QC.md (yüz kayan klibi kes, seed seçimi).
