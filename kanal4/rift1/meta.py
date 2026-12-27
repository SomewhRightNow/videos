# rift1 metadata in 9 languages -> out/meta.json + out/KUNYE_rift1.txt
import json, os
O = '/dev/shm/rift/out'; os.makedirs(O, exist_ok=True)
CR = ('Deep-sea footage: NOAA Ocean Exploration (public domain; the animals were filmed on other dives, not inside this crack). 3D scenes: The World Amazes, built on real NOAA NCEI depth data and NASA Blue Marble; plate boundaries: Peter Bird 2003 / Hugo Ahlenius, Nordpil. '
      'Expedition facts: Schmidt Ocean Institute, "Life at the Romanche Fracture Zone", 2026. Music: "Impact Prelude" and "Echoes of Time v2" Kevin MacLeod (incompetech.com), licensed under CC BY 4.0. Narration uses an AI-generated voice.')
M = {
'en': ("There's a 950 km Crack Between Brazil and Africa. What Did the Robot Find Inside?",
"Between Brazil and Africa, the bottom of the ocean is split open for 950 kilometres. For years, scientists dropped nets into it and pulled up almost nothing. Then, in 2026, a robot went down with its lights on, and the strangest thing it found had no business being there at all. 🌊",
"We'll follow the same way down, past the last sunlight at 1,000 metres, past animals that spit light and snow that isn't snow, to an earthquake that turned around and came back, and an invisible river bigger than the Amazon. And the robot had to stop at 4,500 metres. The crack goes down to 7,856. So what is living in the part the robot couldn't reach? 🤖"),
'tr': ("Brezilya ile Afrika Arasında 950 km'lik Bir Yarık Var. Robot İçinde Ne Buldu?",
"Brezilya ile Afrika arasında okyanusun dibi 950 kilometre boyunca yarılmış durumda. Bilim insanları yıllarca içine ağ attı ve neredeyse hiçbir şey çıkaramadı. Sonra 2026'da bir robot ışıklarını yakıp aşağı indi ve bulduğu en tuhaf şeyin orada hiç işi yoktu. 🌊",
"Aynı yoldan aşağı iniyoruz: 1.000 metredeki son güneş ışığını, ışık tüküren hayvanları ve kar olmayan karı geçip geri dönen bir depreme ve Amazon'dan büyük görünmez bir nehre varıyoruz. Robot 4.500 metrede durmak zorunda kaldı. Yarık ise 7.856 metreye iniyor. Peki robotun ulaşamadığı o kısımda ne yaşıyor? 🤖"),
'pt': ("Há uma Fenda de 950 km Entre o Brasil e a África. O Que o Robô Encontrou Lá Dentro?",
"Entre o Brasil e a África, o fundo do oceano está rachado por 950 quilômetros. Durante anos, os cientistas jogaram redes lá dentro e quase nada voltou. Então, em 2026, um robô desceu com as luzes acesas, e a coisa mais estranha que ele encontrou não deveria estar ali. 🌊",
"Vamos descer pelo mesmo caminho, passando pela última luz do sol a 1.000 metros, por animais que cospem luz e por uma neve que não é neve, até um terremoto que deu meia-volta e um rio invisível maior que o Amazonas. O robô teve de parar a 4.500 metros. A fenda desce até 7.856. O que vive na parte que o robô não alcançou? 🤖"),
'es': ("Hay una Grieta de 950 km Entre Brasil y África. ¿Qué Encontró el Robot Ahí Dentro?",
"Entre Brasil y África, el fondo del océano está partido a lo largo de 950 kilómetros. Durante años, los científicos lanzaron redes dentro y casi no sacaron nada. En 2026 un robot bajó con las luces encendidas, y lo más extraño que encontró no debería estar ahí. 🌊",
"Bajaremos por el mismo camino, más allá de la última luz del sol a 1.000 metros, de animales que escupen luz y de una nieve que no es nieve, hasta un terremoto que dio la vuelta y un río invisible más grande que el Amazonas. El robot tuvo que parar a 4.500 metros. La grieta baja hasta 7.856. ¿Qué vive en la parte a la que el robot no pudo llegar? 🤖"),
'de': ("Zwischen Brasilien und Afrika Klafft ein 950 km Langer Riss. Was Fand der Roboter Darin?",
"Zwischen Brasilien und Afrika ist der Meeresboden auf 950 Kilometern aufgerissen. Jahrelang warfen Forscher Netze hinein und holten fast nichts herauf. 2026 tauchte ein Roboter mit eingeschalteten Lampen hinab, und das Seltsamste, was er fand, gehört dort überhaupt nicht hin. 🌊",
"Wir folgen demselben Weg nach unten, vorbei am letzten Sonnenlicht in 1.000 Metern, an Tieren, die Licht spucken, und an Schnee, der kein Schnee ist, bis zu einem Erdbeben, das umkehrte, und einem unsichtbaren Fluss, größer als der Amazonas. Bei 4.500 Metern musste der Roboter stoppen. Der Riss reicht bis 7.856. Was lebt in dem Teil, den der Roboter nicht erreichen konnte? 🤖"),
'fr': ("Une Fissure de 950 km Sépare le Brésil et l'Afrique. Qu'a Trouvé le Robot à l'Intérieur ?",
"Entre le Brésil et l'Afrique, le fond de l'océan est fendu sur 950 kilomètres. Pendant des années, les scientifiques y ont jeté des filets sans presque rien remonter. En 2026, un robot est descendu, lumières allumées, et la chose la plus étrange qu'il a trouvée n'avait rien à faire là. 🌊",
"Nous descendrons par le même chemin, au-delà de la dernière lumière à 1 000 mètres, d'animaux qui crachent de la lumière et d'une neige qui n'en est pas, jusqu'à un séisme qui a fait demi-tour et une rivière invisible plus grande que l'Amazone. Le robot a dû s'arrêter à 4 500 mètres. La fissure descend à 7 856. Qu'est-ce qui vit dans la partie que le robot n'a pas pu atteindre ? 🤖"),
'id': ("Ada Retakan 950 km di Antara Brasil dan Afrika. Apa yang Ditemukan Robot di Dalamnya?",
"Di antara Brasil dan Afrika, dasar samudra terbelah sepanjang 950 kilometer. Bertahun-tahun para ilmuwan menurunkan jaring ke dalamnya dan hampir tidak mendapat apa-apa. Lalu pada 2026, sebuah robot turun dengan lampu menyala, dan hal teraneh yang ditemukannya tidak seharusnya ada di sana. 🌊",
"Kita akan turun lewat jalan yang sama, melewati cahaya matahari terakhir di 1.000 meter, hewan yang meludahkan cahaya, dan salju yang bukan salju, sampai ke gempa yang berbalik arah dan sungai tak kasatmata yang lebih besar dari Amazon. Robot itu harus berhenti di 4.500 meter. Retakannya sampai 7.856. Apa yang hidup di bagian yang tidak bisa dijangkau robot itu? 🤖"),
'hi': ("ब्राज़ील और अफ़्रीका के बीच 950 किमी लंबी दरार है। रोबोट को उसके अंदर क्या मिला?",
"ब्राज़ील और अफ़्रीका के बीच महासागर का तल 950 किलोमीटर तक फटा हुआ है। सालों तक वैज्ञानिकों ने उसमें जाल डाले और लगभग कुछ नहीं निकला। फिर 2026 में एक रोबोट लाइटें जलाकर नीचे गया, और जो सबसे अजीब चीज़ मिली, उसे वहाँ होना ही नहीं चाहिए था। 🌊",
"हम उसी रास्ते से नीचे जाएँगे: 1,000 मीटर पर धूप की आख़िरी किरण, रोशनी थूकने वाले जीव और वह बर्फ़ जो बर्फ़ नहीं है, फिर एक भूकंप जो पलटकर वापस आया, और अमेज़न से बड़ी एक अदृश्य नदी। रोबोट को 4,500 मीटर पर रुकना पड़ा। दरार 7,856 मीटर तक जाती है। जिस हिस्से तक रोबोट पहुँच नहीं सका, वहाँ क्या रहता है? 🤖"),
'ar': ("هناك شق طوله 950 كم بين البرازيل وأفريقيا. ماذا وجد الروبوت في داخله؟",
"بين البرازيل وأفريقيا، قاع المحيط مشقوق على امتداد 950 كيلومترًا. لسنوات ألقى العلماء شباكهم فيه ولم يخرجوا بشيء تقريبًا. ثم في عام 2026 نزل روبوت بأنواره المضاءة، وأغرب ما وجده لم يكن ينبغي أن يكون هناك أصلًا. 🌊",
"سننزل من الطريق نفسه، متجاوزين آخر ضوء للشمس عند 1,000 متر، وحيوانات تبصق الضوء، وثلجًا ليس ثلجًا، وصولًا إلى زلزال استدار وعاد، ونهر خفي أكبر من الأمازون. اضطر الروبوت إلى التوقف عند 4,500 متر، بينما ينزل الشق إلى 7,856. فماذا يعيش في الجزء الذي لم يستطع الروبوت بلوغه؟ 🤖"),
}
HT = {'en': '#ocean #deepsea #romanche #science #documentary', 'tr': '#okyanus #derindeniz #yarık #bilim #belgesel', 'pt': '#oceano #marprofundo #brasil #ciência #documentário', 'es': '#océano #marprofundo #grieta #ciencia #documental', 'de': '#ozean #tiefsee #riss #wissenschaft #doku', 'fr': '#océan #abysses #fissure #science #documentaire', 'id': '#samudra #lautdalam #retakan #sains #dokumenter', 'hi': '#महासागर #गहरासमुद्र #दरार #विज्ञान #डॉक्यूमेंट्री', 'ar': '#المحيط #أعماق_البحر #شق #علوم #وثائقي'}
TAGS = "romanche fracture zone, romanche trench, crack in the ocean floor, atlantic ocean crack, deep sea robot, subastian, deep sea creatures, sea pig, boomerang earthquake, bottom of the ocean, vema deep, fenda no oceano, fundo do mar, grieta del océano, okyanus dibindeki yarık, tiefsee, fond de l'océan, dasar laut, समुद्र की गहराई, قاع المحيط, the world amazes"
LOC = {'pt': 'pt-BR'}; loc = {LOC.get(k, k): dict(title=t, description=f'{a}\n\n{b}\n\n{HT[k]}\n\n{CR}') for k, (t, a, b) in M.items()}
for a_, b_ in (('es', 'es-US'), ('de', 'de-DE'), ('fr', 'fr-FR')): loc[b_] = dict(loc[a_])
for k, v in loc.items(): assert len(v['title']) <= 100 and len(v['description'].encode()) < 4900, (k, len(v['title']), len(v['description'].encode()))
assert len(TAGS) <= 480, len(TAGS)
json.dump(dict(loc=loc, tags=[x.strip() for x in TAGS.split(',')], cat='28'), open(f'{O}/meta.json', 'w'), ensure_ascii=False, indent=1)
alt = ["They Dropped Nets Into This Ocean Crack and Got Almost Nothing. What Did the Robot See?", "Something Down in This Ocean Crack Shouldn't Be There. How Did It End Up 900 Metres Deep?"]
for a in alt: assert len(a) <= 100, len(a)
txt = f"BAŞLIK (EN)\n{loc['en']['title']}\n\nAlternatif 1: {alt[0]}\nAlternatif 2: {alt[1]}\n\nAÇIKLAMA (EN)\n{loc['en']['description']}\n\nEtiketler (YouTube tags):\n{TAGS}\n\nKategori: 28 (Bilim ve Teknoloji)   Dil: İngilizce   Çocuklara özel: Hayır\n\n" + '=' * 60 + '\n'
for k, v in loc.items():
    if k != 'en' and k not in ('es-US', 'de-DE', 'fr-FR'): txt += f"\n[{k}] BAŞLIK\n{v['title']}\n\n[{k}] AÇIKLAMA\n{v['description']}\n\n" + '-' * 60 + '\n'
open(f'{O}/KUNYE_rift1.txt', 'w').write(txt); print({k: len(v['title']) for k, v in loc.items()}, len(TAGS))
