---
name: threejs-video
description: Ekran kartı olmadan three.js ile video çekimi üretme (kare kare, 0,5-1 sn/kare) - kesit, açılım, harita, sayaç, ışık huzmesi, duman, 3B tarama (gaussian splat) sahneleri. Hızlı ve hareketli 3B sahne gerektiğinde kullan; en gerçekçi yakın planlar Blender Cycles'ta kalır.
---
1. Kurulum: `bash /home/user/Filmler/setup_web3d.sh` (15 sn, /dev/shm/web3d). Render: `node _engine/tools/web3d/render.js sahne.js cikti.mp4 <sn> 24 1280 720 2` (tek kare: cikti.png).
2. Sahne sözleşmesi: `window.kare=(t)=>{...}` tüm hareketi SADECE t'den hesapla (rastgele/saat yok), sonda `window.hazir=1`. `preserveDrawingBuffer:true` şart. İki işçi parçaları ayrı çizer, sahne kareler arası durum taşımamalı.
3. Görünüm: MeshPhysicalMaterial + RoomEnvironment (0.3) + sıcak ana spot + soğuk kenar ışığı + postprocessing (Bloom, DepthOfField, AgX, SMAA). 1080p ~1 sn/kare, 720p ~0,45.
4. Hangi motor: yakın plan deri/ip/metal -> Blender Cycles 8 örnek + gürültü giderme (720p ~6 sn/kare, use_persistent_data=True). Şema, kesit, kalabalık nesne, uzun kamera yolu -> three.js.
5. Konu notları: konular/*.md (three.js r188, MIT, CloudAI-X), gölgelendirici dili: tsl/*.md (MIT, dgreenheck). WebGPU bu ortamda yok, WebGL2 kullan.
