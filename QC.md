# wif1h (What If #1 YATAY 16:9) — GPU işi 02.12, kullanıcının PC'si (RX 9070 XT)

## Görseller — img/ 1280x736 (Z-Image Q8_0, 8 adım), up/ x4 5120x2944 jpg (Real-ESRGAN animevideov3)
İlk turda 5 sahne reddedildi ve yeniden çizildi (scenes.py güncellendi, workspace'e push):
- s12: arka planda TANINAN ÇİZGİ FİLM KARAKTERİ (pembe deniz yıldızı) çıktı -> telif riski, reddedildi. Yeni: sadece kaleci bacağı + top.
- s06: tarif 'no people' dediği halde topu tutan eller çizildi (2 kez). Tarif baştan yazıldı (penaltı noktasından boş kale, top çizgide), seed 21 seçildi.
- s02, s04: Martínez şişman/göbekli çizildi (stildeki 'exaggerated caricature proportions' vücudu şişiriyor). EMI'ye 'athletic fit, NOT fat', s04'e 'slim lean, FLAT stomach, long legs' eklendi; s04 seed 33 seçildi (hâlâ hafif dolgun, en iyisi bu).
- s05: arkadaki takım arkadaşları pembe giysiliydi -> 'light blue and white striped Argentina shirts' eklendi.
Not: s04 seed 33, s06 seed 21; diğerleri seed 11.

## Klipler — mot/ 832x480 16 fps 49 kare (TURBO YOK: 20 adım, cfg 5, euler, flow-shift 5, negatif prompt, tam wan2.2_vae)
| sahne | sonuç |
|---|---|
| s06 | temiz: top kale çizgisi boyunca yuvarlanıyor, ağ parlıyor, top bozulmuyor |
| s11 | temiz: Messi tünelden yürüyor, yüz 49 kare boyunca aynı (480px tam boy 3 kare kontrol) |

clips/<k>/f_*.jpg = mot karelerinin ham hali x2 (1664x960), ARA KARE YOK (CLAUDE.md: minterpolate yüz esnetiyor) -> 16 fps oynat.
