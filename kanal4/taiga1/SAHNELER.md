# SAHNELER — taiga1 (cümle -> çekim -> araç)

122 çekim: 92 kendi 3D sahnemiz (442 sn), 30 gerçek görüntü (109 sn). Süre 550 sn.

## Kullanılan gömülü araçlar
- Nesne, kesit, kar, orman: Blender Cycles (motor.py, orman.py, esya.py), 5 örnek + OIDN + ara kare (ara.py: hareket vektörlü, splat.so/su2.so)
- İnsan: insan.py/MPFB2 + kumaş simülasyonu + gerçek kumaş dokusu + saç/sakal teli (koylu.py); Agafya'nın yüzü taklit edilmez (arkadan, başörtüsü, el)
- Işık/doku/eşya: Poly Haven (polyhaven.py)
- Harita: gerçek uydu görüntüsü + yükseklik verisi (Abakan vadisi)
- Gerçek görüntü: mixkit_find.py (30 klip, hepsi ilk kez)
- El kamerası: handheld.py/shake_data (motor.kamera sars)
- Yazı: HyperFrames sayfası (yazi.py, yaziciz.py)
- Kar, toz, gece ışığı: film.py kar/toz/isik (2B, üç derinlik)
- Çekim dili: video-shotcraft + camera-cinematography (her ~60 sn kameranın giremeyeceği yer: l3 tencerenin içi, l6 tuz kristali, c3 torbanın içi, c7 mikrop, s2 uydu)
- Ses: Zonos3 WYATT + sfx-kit + kendi sentez (rüzgâr, kar adımı, ateş, kuş, Mi-8, tren, tüfek yankısı) + Kevin MacLeod + vo_mix
- Abone düğmesi: cagri.py (43 sn, 534 sn)

Kullanılmayan: moge_move (telifsiz gerçek foto yok, telifli aile fotoğrafları gösterilmez), three.js kesit (Cycles sahneleri yetti), depth_parallax (durağan foto yok), PC GPU (kullanıcı açmadı).

| sn | çekim | anlatım | araç |
|---|---|---|---|
| 0.0–4.0 | 35055 | in this forest tonight there's a light on | gerçek görüntü (mixkit_find) + optik akışla bağlanan pencere ışığı (film.py isik) |
| 4.0–5.7 | n2 | there's no road to it | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 5.7–9.4 | t1 | the nearest village is about hundred and fifty miles away and | Blender Cycles + gerçek uydu görüntüsü + yükseklik verisi |
| 9.4–14.2 | n3 | sitting next to that light there's a woman she's eighty one years old | Blender Cycles |
| 14.2–16.0 | n4 | and there's nobody else in the house | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 16.0–20.4 | n5 | a few weeks ago a wolf came right up to her door so | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 20.4–22.7 | n6 | she fired a gun to scare it and she | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 22.7–27.8 | n7 | put a red shirt on a scarecrow so the wolf would think there was somebody else out there | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 27.8–31.0 | n8 | there isn't and here's what i don't get she isn't | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 31.0–33.6 | 24596 | lost she's seen our world | gerçek görüntü (mixkit_find) |
| 33.6–37.7 | 26581 | people have begged her to come and live in a warm house with | gerçek görüntü (mixkit_find) |
| 37.7–40.2 | 4390 | she went she had a look and then | gerçek görüntü (mixkit_find) |
| 40.2–43.0 | 38516 | she came back to this so what's out there | gerçek görüntü (mixkit_find) |
| 43.0–44.8 | 24697 | it starts with a pilot | gerçek görüntü (mixkit_find) |
| 44.8–47.4 | 35078 | looking down at something that shouldn't exist | gerçek görüntü (mixkit_find) |
| 47.4–52.0 | 6926 | it's the summer of nineteen seventy eight helicopter's flying over | gerçek görüntü (mixkit_find) |
| 52.0–57.6 | t2 | the mountains in the south of siberia looking for somewhere to land a team of geologists | Blender Cycles + gerçek uydu görüntüsü + yükseklik verisi |
| 57.6–60.0 | 16129 | and there's nothing down there just trees | gerçek görüntü (mixkit_find) |
| 60.0–62.6 | 41380 | for days in every direction | gerçek görüntü (mixkit_find) |
| 62.6–68.3 | g1 | then high up on a slope the pilot sees straight lines somebody's dug a garden | Blender Cycles |
| 68.3–71.5 | g2 | but nobody lives here so who's growing potatoes | Blender Cycles |
| 71.5–76.2 | g3 | four of the geologists pack some presents and start walking uphill | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 76.2–80.4 | g4 | and just in case the woman in charge checks the pistol on her hip | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 80.4–85.2 | g5 | first they find a path then a walking stick leaning on a tree | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 85.2–88.5 | g6 | and then there's a hut it's black with age | Blender Cycles |
| 88.5–91.3 | g7 | and the only window's about the size of a pocket | Blender Cycles |
| 91.3–93.6 | g8 | and the door opens an old man | Blender Cycles |
| 93.6–97.3 | g9 | comes out barefoot in a shirt made of sacking for | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 97.3–103.0 | g10 | about a minute nobody says a word then she tries hello grandfather we've | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 103.0–107.4 | g11 | come to visit he thinks about it and he says well since you've come you'd better come in | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + ışık huzmesi |
| 107.4–112.0 | i1 | it's pitch dark in there and then somebody starts to cry | Blender Cycles + Poly Haven eşya/doku + ışık huzmesi |
| 112.0–117.8 | i2 | it's his two daughters one of out loud that this must be a punishment for their sins | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + ışık huzmesi |
| 117.8–123.2 | i3 | later by the fire the geologists offer them some bread have you ever eaten this | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 123.2–126.1 | 21856 | and the old man says i have | gerçek görüntü (mixkit_find) |
| 126.1–128.2 | i4 | they haven't they've never even seen it | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 128.2–133.8 | 7090 | so what do you have to be running from to raise children who've never seen bread | gerçek görüntü (mixkit_find) |
| 133.8–139.0 | r1 | his name was karp and his family were old believers russian | Blender Cycles + Poly Haven eşya/doku |
| 139.0–143.7 | 28343 | christians who'd been keeping out of everybody's way for three hundred years | gerçek görüntü (mixkit_find) |
| 143.7–150.0 | r2 | in the nineteen thirties that stopped working a patrol shot his brother right in front of him | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + kendi orman/kar dağıtıcısı |
| 150.0–156.3 | r3 | so karp took his wife akulina and their children and some seeds and disappeared into the forest | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 156.3–160.9 | 10086 | you'll often hear that nobody saw them again for forty years | gerçek görüntü (mixkit_find) |
| 160.9–165.2 | 11145 | that's not quite true in the autumn of nineteen forty five | gerçek görüntü (mixkit_find) |
| 165.2–170.5 | r4 | a group of armed men walked out of the trees looking for deserters from the army they | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 170.5–173.9 | r5 | asked a few questions and they left but for karp | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 173.9–179.8 | r6 | that was enough the moment they were over the hill the family was digging up the potatoes | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 179.8–183.9 | t3 | in three weeks they carried everything they had up into the mountains | Blender Cycles + gerçek uydu görüntüsü + yükseklik verisi |
| 183.9–186.6 | r7 | the food the tools and a baby girl | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + kendi orman/kar dağıtıcısı |
| 186.6–191.6 | r8 | her name was agafia and she's the one sitting next to that light tonight | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + ışık huzmesi |
| 191.6–195.8 | 10070 | so how do you grow up in a place where you can't buy one single thing | gerçek görüntü (mixkit_find) |
| 195.8–202.1 | l1 | mostly you watch things run out the shoes go so you make shoes out of birch bark | Blender Cycles |
| 202.1–206.6 | l2 | the clothes go so you grow hemp and weave it and patch it | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + ışık huzmesi |
| 206.6–209.3 | l3 | then the pots rust through and you can make nearly | Blender Cycles + Poly Haven eşya/doku + ışık huzmesi |
| 209.3–212.6 | l4 | anything out of birch bark except something to cook | Blender Cycles |
| 212.6–216.3 | l5 | and they had no salt not a grain years later | Blender Cycles + Poly Haven eşya/doku |
| 216.3–221.6 | l6 | somebody asked karp what the hardest part had been and he didn't say the cold he said salt | Blender Cycles |
| 221.6–229.0 | 45669 | but they noticed things at the end of the nineteen fifties some of the stars started to move | gerçek görüntü (mixkit_find) |
| 229.0–232.0 | s1 | saw it first and her father had a theory | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 232.0–238.0 | s2 | he said people must have thought something up and they're sending up fires that look like stars | Blender Cycles + gerçek uydu görüntüsü + yükseklik verisi |
| 238.0–240.5 | 46100 | his son told him he'd lost his mind | gerçek görüntü (mixkit_find) |
| 240.5–243.5 | s4 | he'd just worked out satellites from a potato field | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 243.5–249.2 | l7 | so they had potatoes and rye and each other and that was just about enough | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 249.2–253.7 | l8 | until one morning in june they opened the door and the garden was white | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + kendi orman/kar dağıtıcısı |
| 253.7–259.2 | d1 | it was snow and then a frost that killed nearly everything they'd planted by | Blender Cycles |
| 259.2–262.9 | 10244 | the middle of that winter there was almost nothing left | gerçek görüntü (mixkit_find) |
| 262.9–266.8 | d2 | and their mother was giving her food to the children | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 266.8–272.9 | d3 | on the sixteenth of february nineteen sixty one she died her last words were | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 272.9–277.4 | d4 | how will you manage without me remember that date because it comes back | Blender Cycles |
| 277.4–282.8 | d5 | that spring they ate straw they ate bark and their leather shoes | Blender Cycles + kendi orman/kar dağıtıcısı |
| 282.8–289.1 | d6 | and the rye was gone every seed of it so even if they lived there'd never be any grain again | Blender Cycles |
| 289.1–295.4 | d7 | and then in the middle of the peas something came up that nobody had planted one single stalk of rye | Blender Cycles |
| 295.4–302.6 | d8 | they built a fence around it and they guarded it day and night from the mice and the chipmunks | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 302.6–306.3 | d9 | five grown people standing guard over one plant | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 306.3–310.6 | d10 | it gave them eighteen grains they wrapped them in a dry cloth | Blender Cycles |
| 310.6–318.2 | d11 | put them in a tiny box and hung it from the ceiling like treasure and it was four years before they let themse | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + ışık huzmesi |
| 318.2–322.0 | 6952 | so those are the people the geologists found in that hut | gerçek görüntü (mixkit_find) |
| 322.0–328.2 | d12 | and now there was salt and medicine and a helicopter you'd think the hard part was over | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 328.2–331.0 | d13 | three years later three of them were dead | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 331.0–335.7 | c1 | at first it goes really well they walk down to visit the camp | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 335.7–340.7 | c2 | and the thing that amazes the most isn't a machine it's a plastic bag | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 340.7–344.6 | c3 | lord he says what have they thought up it's glass but it crumples | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 344.6–349.3 | 25136 | then in the autumn of nineteen eighty one agafia's brother | gerçek görüntü (mixkit_find) |
| 349.3–354.6 | c4 | gets sick it's his lungs the geologists offer to fly him to a hospital | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 354.6–357.7 | c5 | and he says no that's not allowed for us | Blender Cycles + Poly Haven eşya/doku |
| 357.7–367.9 | c6 | he dies on the sixth of october savin the older brother dies on the of december and their sister natalia ten d | Blender Cycles + Poly Haven eşya/doku |
| 367.9–375.0 | c7 | one doctor who studied the family thought so they'd been on their own for so long that their bodies had never  | Blender Cycles |
| 375.0–380.2 | c8 | other people say it was a lifetime of that food and nobody can prove it either way but | Blender Cycles + Poly Haven eşya/doku |
| 380.2–387.4 | c9 | at the end natalia looked at her little sister and said i feel sorry for you you're going to be left alone | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 387.4–391.8 | 19240 | it took a little over six years one winter morning | gerçek görüntü (mixkit_find) |
| 391.8–397.6 | c10 | agafia wakes up before light because the hut's too quiet her father's stopped breathing | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 397.6–402.7 | c11 | and it's the sixteenth of february twenty seven years to the day after her mother | Blender Cycles + Poly Haven eşya/doku |
| 402.7–406.5 | c12 | so she prays she takes down a pair of skis | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 406.5–410.1 | c13 | and she sets off along the frozen river to tell somebody | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 410.1–414.6 | t4 | it's fifteen miles and it takes her eight hours and when she gets there | Blender Cycles + gerçek uydu görüntüsü + yükseklik verisi |
| 414.6–419.2 | c14 | everybody says the same thing you can't go back out there on your own | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + kendi orman/kar dağıtıcısı |
| 419.2–423.0 | 27029 | and you'd expect her to agree because a few years before | gerçek görüntü (mixkit_find) |
| 423.0–429.8 | w1 | that she'd done something nobody saw coming her father said no and she went anyway | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 429.8–434.2 | w2 | she told him i want to see how people live she got on a plane | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 434.2–437.8 | w3 | and then on a train and she couldn't get over the city | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 437.8–441.0 | 4154 | there are as many people as mosquitoes she said | gerçek görüntü (mixkit_find) |
| 441.0–442.8 | 17165 | think how many potatoes they must need | gerçek görüntü (mixkit_find) |
| 442.8–449.8 | w5 | she loved it she even wrote that when her father was gone she'd go and live with her relatives | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 449.8–454.0 | w6 | so when he died they came to get her and she wouldn't go | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 454.0–458.9 | w7 | if you ask her why she'll tell you that our air and our water make her ill | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 458.9–463.8 | w8 | and that her father never gave her his blessing to leave and without it she won't | Blender Cycles + Poly Haven eşya/doku + ışık huzmesi |
| 463.8–468.8 | 34951 | but i think there's something else and it's about where that light is | gerçek görüntü (mixkit_find) + optik akışla bağlanan pencere ışığı (film.py isik) |
| 468.8–472.2 | w10 | because it isn't the hut that the geologists found | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 472.2–477.6 | t5 | not long before her father died agafia moved the two of them down to the river | Blender Cycles + gerçek uydu görüntüsü + yükseklik verisi |
| 477.6–481.5 | w11 | to a spot where an old garden had turned back into forest | Blender Cycles |
| 481.5–486.3 | w11b | it was the place they'd run away from in nineteen forty five it's where she was born | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + kendi orman/kar dağıtıcısı |
| 486.3–491.4 | w12 | so all those people telling her to come home had it the wrong way round | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu |
| 491.4–499.6 | w13 | we look at that light and we see somebody lost in a forest and she's the only one in this story who knows exac | Blender Cycles |
| 499.6–505.7 | e1 | these days she's got a newer house and a phone and the rangers check on her | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 505.7–508.5 | 48989 | but this year that forest hasn't been kind | gerçek görüntü (mixkit_find) |
| 508.5–513.2 | 9773 | in september a bear charged at her and stopped about twenty away | gerçek görüntü (mixkit_find) |
| 513.2–515.5 | e2 | then the man who was helping her had to go home | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 515.5–521.4 | e3 | so as we finish this film in the last days of december twenty twenty six | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 521.4–524.4 | 34873 | she's on her own it's twenty below | gerçek görüntü (mixkit_find) |
| 524.4–526.9 | e3b | and she's trying to save firewood | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 526.9–529.3 | e4 | her priest told her to dress warmly and keep | Blender Cycles + insan.py/MPFB2 + kumaş simülasyonu + Poly Haven eşya/doku |
| 529.3–531.0 | 6965 | the cats close | gerçek görüntü (mixkit_find) |
| 531.0–539.3 | e5 | they're looking for somebody to go and stay with her we'll be keeping an eye on that light so subscribe and we | Blender Cycles + Poly Haven eşya/doku + kendi orman/kar dağıtıcısı |
| 539.3–550.4 | e6 | and tell me one thing if you'd grown up out there and then you'd seen all of this what made you stay | Blender Cycles + kendi orman/kar dağıtıcısı |
