# TALK1 — İLK KONUŞAN ANİMASYON TESTİ (kurgusal karakterler). Dikey 9:16. Stil = ../../wif2/style_3d.txt (her prompt'un sonuna).
# Hikâye: penaltı kaçıran genç oyuncu boş soyunma odasında; yaşlı malzemeci konuşur; diyalog sonucu çocuk ayağa kalkıp topu alır.
KIT = ("the kit man: a stocky 68-year-old man with a short grey beard, bald head with grey hair on the sides, warm brown eyes, "
       "wearing a dark green club training jacket with no logo and reading glasses hanging on a cord around his neck")
KID = ("the young player: a slim 18-year-old boy with short curly black hair, light brown skin, no beard, "
       "wearing a plain white football shirt with no number, no logo, no crest, and white shorts")
V = "VERTICAL 9:16 PORTRAIT FRAME, cinematic composition."
NEG = "no text, no readable letters, no logos, no watermark, no duplicate person, each person appears only once, mouths closed or slightly open, faces clearly visible and well lit"
ROOM = "an empty football locker room at night, wooden benches, hanging shirts, warm tungsten lamp light, quiet mood"
S = {
 # İKİ KİŞİLİK: maske sınırı tam ortada -> malzemeci SOL YARIDA, çocuk SAĞ YARIDA kalmalı, ikisi de kameraya dönük 3/4 açı.
 't1': f"{V} medium two-shot in {ROOM}: on the LEFT half of the frame {KIT} stands holding a folded shirt, looking at the boy; "
       f"on the RIGHT half of the frame {KID} sits on the bench, elbows on knees, looking up sadly. Both faces turned three-quarters toward the camera, clear gap between them. {NEG}",
 't2': f"{V} medium close-up of {KIT} in {ROOM}, leaning slightly forward, a small knowing smile, looking just off camera, shoulders and face fill the frame. {NEG}",
 't3': f"{V} low angle medium shot of {KID} standing up in {ROOM}, holding a football against his hip, determined eyes, the start of a smile, looking just off camera. {NEG}",
 'a1': f"{V} {KID} on the bench in {ROOM} reaching down to a single football on the floor next to his boots, seen from the side, the kit man out of focus in the background. {NEG}",
}
# Konuşma YOK, sadece hareket (sd-cli Wan, turbo yok, 20 adım): diyaloğun SONUCU olan eylem.
M = {
 'a1': "the boy picks up the football from the floor with both hands and starts to stand up, slow push in, the ball stays one single ball in his hands",
}
