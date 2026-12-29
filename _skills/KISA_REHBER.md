# KISA VİDEO REHBERİ (Shorts / Reels / TikTok, 30-40 sn)
Kaynak: kullanıcının 29.12 gönderdiği görsel (X @hakan_adiyaman 'İzleyiciyi ekrana kilitleyen kısa video rehberi') + bizim kurallar. Ölçüm: `python3 _engine/tools/kisa_denet.py <video> --kanca "HE HAS ONE SECOND" [--vo vo.wav]`

## Metin (çizimden önce)
1. TEK SORU: 'izleyici sonunda ne öğrenecek?' tek cümleyle yazılır; o soruya hizmet etmeyen cümle atılır.
2. KANCA: 5 seçenek yaz (soru / zıtlık / hata / sonuç), en çok 'nasıl?' dedirteni seç. Ekranda en çok 7 kelime. Selam, tanıtım, tarih yok.
3. MERAK ZİNCİRİ: cevap verilmeden yenisi açılır ('But…', 'So why…'). Açılan her sorunun cevabı videoda verilir. Tek istisna: son cümle uzun filme açılan soru olabilir, ama kısanın kendi sorusu cevaplanmış olmalı.
4. ANA CEVAP SONA: sürenin ~%75'inden önce verilmez.
5. BUDAMA: metin bitince %10'u atılır. 30 sn ≈ 75-80 kelime (Wyatt hız 15).

## Görüntü
| sn | iş |
|---|---|
| 0-1 | en çarpıcı kare + HAREKET (sakin ilk kare yasak) |
| 1-3 | kanca yazısı + soru |
| 3-10 | ilk aksiyon |
| 10-25 | ikinci merak + zirve |
| 25-30 | cevap, son kare ilk kareye bağlanır (döngü) |
- Her 2-4 sn'de kesme / açı / nesne / yazı değişir; tek çekim en çok 4,5 sn.
- ÖNCE GÖSTER SONRA ANLAT: olay görüntüde başlar, cümle arkasından gelir.
- SESSİZ TEST: sesi kapatınca konu ilk 2 saniyede anlaşılmalı (altyazı + kanca + görüntü).
- Cümle araları en çok ~0,2 sn (kisa_vo.py sik()).

## Bitiş
- Veda yok, ayrı kapanış kartı yok. Abone düğmesi son cümlenin ÜSTÜNDE görünür (kendi süresi yok); son kelimeden sonra en çok 0,7 sn.
- Son kare ≈ ilk kare: izleyici fark etmeden başa döner.

## Düşüş nerede? (Studio > Etkileşim > izleyiciyi elde tutma)
- İlk 3 sn: kanca yavaş/karışık -> sonuçla başla. Ortada: cevap erken verilmiş -> araya yeni soru. Sonda: veda uzun -> cevabı ver, hemen kes.
