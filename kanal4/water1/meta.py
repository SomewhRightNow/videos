# water1 metadata in 9 languages -> out/meta.json + out/KUNYE.txt
import json, os
P = os.path.dirname(os.path.abspath(__file__)); O = '/dev/shm/water1/out'; os.makedirs(O, exist_ok=True)
CR = 'Footage: NASA, NOAA, USGS, U.S. National Park Service, U.S. Navy, U.S. Department of Energy (public domain). 3D scenes: The World Amazes. Music: "Ascending the Vale" Kevin MacLeod (incompetech.com), licensed under CC BY 4.0. Narration uses an AI-generated voice.'
M = {
'en': ("Compress Water Hard Enough and It Turns Black. What Happens at the Absolute Limit?",
"One glass of water, and a pressure that never stops rising. At 1,000 atmospheres we are at the bottom of the Mariana Trench. At 4,000, water cuts metal. At 10,000 it freezes in a warm room, and past 24,000 the ice can be hotter than boiling water. 💧",
"Then scientists squeezed it past one million atmospheres with giant lasers, and it turned into black ice that is solid and liquid at the same time. We'll follow the same glass even further, into the heart of Jupiter, a dead star and a neutron star, all the way to the point where water stops being water. How small can one glass get before the universe says no? 🕳️"),
'tr': ("Suyu Yeterince Sıkıştırırsan Simsiyah Olur. Mutlak Sınırda Ne Olur?",
"Bir bardak su ve hiç durmadan artan bir basınç. 1.000 atmosferde Mariana Çukuru'nun dibindeyiz. 4.000'de su metal kesiyor. 10.000'de sıcak bir odada donuyor, 24.000'in ötesinde ise buz kaynar sudan bile sıcak olabiliyor. 💧",
"Sonra bilim insanları onu dev lazerlerle bir milyon atmosferin üstüne çıkardı ve su, aynı anda hem katı hem sıvı olan kara buza dönüştü. Aynı bardağı daha da ileri götürüyoruz: Jüpiter'in kalbine, ölü bir yıldıza, bir nötron yıldızına ve suyun su olmaktan çıktığı noktaya. Bir bardak su, evren 'dur' diyene kadar ne kadar küçülebilir? 🕳️"),
'pt': ("Comprima a Água o Bastante e Ela Fica Preta. O Que Acontece no Limite Absoluto?",
"Um copo de água e uma pressão que nunca para de subir. A 1.000 atmosferas estamos no fundo da Fossa das Marianas. A 4.000, a água corta metal. A 10.000 ela congela em um quarto quente, e acima de 24.000 o gelo pode ser mais quente que água fervendo. 💧",
"Depois, cientistas passaram de um milhão de atmosferas com lasers gigantes, e ela virou um gelo negro que é sólido e líquido ao mesmo tempo. Vamos levar o mesmo copo ainda mais longe, ao coração de Júpiter, a uma estrela morta e a uma estrela de nêutrons, até o ponto em que a água deixa de ser água. Até onde um copo pode encolher antes que o universo diga não? 🕳️"),
'es': ("Comprime el Agua lo Suficiente y Se Vuelve Negra. ¿Qué Pasa en el Límite Absoluto?",
"Un vaso de agua y una presión que nunca deja de subir. A 1.000 atmósferas estamos en el fondo de la fosa de las Marianas. A 4.000, el agua corta metal. A 10.000 se congela en una habitación cálida, y más allá de 24.000 el hielo puede estar más caliente que el agua hirviendo. 💧",
"Después, los científicos superaron el millón de atmósferas con láseres gigantes, y se convirtió en un hielo negro que es sólido y líquido a la vez. Llevaremos el mismo vaso aún más lejos, al corazón de Júpiter, a una estrella muerta y a una estrella de neutrones, hasta el punto en que el agua deja de ser agua. ¿Cuánto puede encogerse un vaso antes de que el universo diga no? 🕳️"),
'de': ("Presst Man Wasser Stark Genug, Wird Es Schwarz. Was Passiert an der Absoluten Grenze?",
"Ein Glas Wasser und ein Druck, der niemals aufhört zu steigen. Bei 1.000 Atmosphären sind wir am Grund des Marianengrabens. Bei 4.000 schneidet Wasser Metall. Bei 10.000 gefriert es in einem warmen Zimmer, und jenseits von 24.000 kann Eis heißer sein als kochendes Wasser. 💧",
"Dann pressten Forscher es mit riesigen Lasern über eine Million Atmosphären, und es wurde zu schwarzem Eis, das fest und flüssig zugleich ist. Wir folgen demselben Glas noch weiter, ins Herz des Jupiter, in einen toten Stern und einen Neutronenstern, bis zu dem Punkt, an dem Wasser kein Wasser mehr ist. Wie klein kann ein Glas werden, bevor das Universum Nein sagt? 🕳️"),
'fr': ("Comprimez Assez l'Eau et Elle Devient Noire. Que Se Passe-t-il à la Limite Absolue ?",
"Un verre d'eau et une pression qui ne cesse jamais de monter. À 1 000 atmosphères, nous sommes au fond de la fosse des Mariannes. À 4 000, l'eau coupe le métal. À 10 000, elle gèle dans une pièce tiède, et au-delà de 24 000, la glace peut être plus chaude que l'eau bouillante. 💧",
"Puis des scientifiques ont dépassé le million d'atmosphères avec des lasers géants, et elle est devenue une glace noire, solide et liquide à la fois. Nous suivrons le même verre encore plus loin, au cœur de Jupiter, dans une étoile morte et une étoile à neutrons, jusqu'au point où l'eau cesse d'être de l'eau. Jusqu'où un verre peut-il rétrécir avant que l'univers dise non ? 🕳️"),
'id': ("Tekan Air Cukup Kuat dan Ia Menjadi Hitam. Apa yang Terjadi di Batas Mutlak?",
"Segelas air dan tekanan yang tidak pernah berhenti naik. Pada 1.000 atmosfer kita berada di dasar Palung Mariana. Pada 4.000, air memotong logam. Pada 10.000 ia membeku di ruangan hangat, dan di atas 24.000 es bisa lebih panas dari air mendidih. 💧",
"Lalu para ilmuwan menekannya melewati satu juta atmosfer dengan laser raksasa, dan ia menjadi es hitam yang padat dan cair sekaligus. Kita akan mengikuti gelas yang sama lebih jauh lagi, ke jantung Jupiter, bintang mati, dan bintang neutron, sampai titik ketika air bukan lagi air. Sekecil apa segelas air bisa menyusut sebelum alam semesta berkata tidak? 🕳️"),
'hi': ("पानी को ज़ोर से दबाइए और वह काला हो जाता है। आख़िरी सीमा पर क्या होता है?",
"एक गिलास पानी और एक दबाव जो बढ़ता ही जाता है। 1,000 वायुमंडल पर हम मारियाना ट्रेंच के तल पर हैं। 4,000 पर पानी धातु काटता है। 10,000 पर वह गर्म कमरे में जम जाता है, और 24,000 के पार बर्फ़ उबलते पानी से भी ज़्यादा गर्म हो सकती है। 💧",
"फिर वैज्ञानिकों ने विशाल लेज़रों से उसे दस लाख वायुमंडल के पार दबाया, और वह काली बर्फ़ बन गया, जो एक ही समय पर ठोस और तरल है। हम उसी गिलास को और आगे ले जाएँगे, बृहस्पति के केंद्र तक, एक मृत तारे और एक न्यूट्रॉन तारे तक, उस बिंदु तक जहाँ पानी पानी नहीं रहता। ब्रह्मांड के मना करने से पहले एक गिलास कितना छोटा हो सकता है? 🕳️"),
'ar': ("اضغط الماء بقوة كافية وسيصبح أسود. ماذا يحدث عند الحد المطلق؟",
"كوب ماء واحد وضغط لا يتوقف عن الارتفاع. عند 1,000 ضغط جوي نحن في قاع خندق ماريانا. عند 4,000 يقطع الماء المعدن. عند 10,000 يتجمد في غرفة دافئة، وبعد 24,000 قد يكون الجليد أسخن من الماء المغلي. 💧",
"ثم ضغطه العلماء بأشعة ليزر عملاقة إلى أكثر من مليون ضغط جوي، فتحول إلى جليد أسود صلب وسائل في الوقت نفسه. سنتابع الكوب نفسه إلى أبعد من ذلك، إلى قلب المشتري، ونجم ميت، ونجم نيوتروني، حتى النقطة التي لا يعود فيها الماء ماءً. إلى أي حد يمكن أن ينكمش كوب واحد قبل أن يقول الكون لا؟ 🕳️"),
}
HT = {'en': '#water #pressure #blackhole #space #science', 'tr': '#su #basınç #karadelik #uzay #bilim', 'pt': '#água #pressão #buraconegro #espaço #ciência', 'es': '#agua #presión #agujeronegro #espacio #ciencia', 'de': '#wasser #druck #schwarzesloch #weltraum #wissenschaft', 'fr': '#eau #pression #trounoir #espace #science', 'id': '#air #tekanan #lubanghitam #luarangkasa #sains', 'hi': '#पानी #दबाव #ब्लैकहोल #अंतरिक्ष #विज्ञान', 'ar': '#ماء #ضغط #ثقب_أسود #فضاء #علوم'}
TAGS = "compress water, what happens if you compress water, water under pressure, black ice, superionic ice, ice VII, mariana trench pressure, neutron star, black hole, water limit, science documentary, água comprimida, comprimir el agua, suyu sıkıştırmak, сжатие воды, wasser zusammendrücken, comprimer l'eau, tekanan air, पानी पर दबाव, ضغط الماء, the world amazes"
LOC = {'pt': 'pt-BR'}; loc = {LOC.get(k, k): dict(title=t, description=f'{a}\n\n{b}\n\n{HT[k]}\n\n{CR}') for k, (t, a, b) in M.items()}
for a_, b_ in (('es', 'es-US'), ('de', 'de-DE'), ('fr', 'fr-FR')): loc[b_] = dict(loc[a_])     # YouTube's auto-dub rows use these codes; without ours it writes its own title cut with '...'
for k, v in loc.items(): assert len(v['title']) <= 100 and len(v['description']) < 4900, (k, len(v['title']))
assert len(TAGS) <= 480, len(TAGS)
json.dump(dict(loc=loc, tags=[x.strip() for x in TAGS.split(',')], cat='28'), open(f'{O}/meta.json', 'w'), ensure_ascii=False, indent=1)
alt = ["They Told You Water Can't Be Compressed. What Happens If You Never Stop Squeezing It?", "Squeezed Hard Enough, Water Turns Into Black Ice. What Happens at Its Absolute Limit?"]
txt = f"BAŞLIK (EN)\n{loc['en']['title']}\n\nAlternatif 1: {alt[0]}\nAlternatif 2: {alt[1]}\n\nAÇIKLAMA (EN)\n{loc['en']['description']}\n\nEtiketler (YouTube tags):\n{TAGS}\n\nKategori: 28 (Bilim ve Teknoloji)   Dil: İngilizce   Çocuklara özel: Hayır\n\n" + '=' * 60 + '\n'
for k, v in loc.items():
    if k != 'en' and k not in ('es-US', 'de-DE', 'fr-FR'): txt += f"\n[{k}] BAŞLIK\n{v['title']}\n\n[{k}] AÇIKLAMA\n{v['description']}\n\n" + '-' * 60 + '\n'
open(f'{O}/KUNYE_water1.txt', 'w').write(txt); print({k: len(v['title']) for k, v in loc.items()}, len(TAGS))
