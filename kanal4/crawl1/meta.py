# final metadata for crawl1 in 10 languages (en default + 9 localizations): title + 2 narrative paragraphs + credit line
import json, sys
TAG = '#NASA #Artemis #Engineering #Space #Machines'
CC = '"Clash Defiant" Kevin MacLeod (incompetech.com), CC BY 4.0: https://creativecommons.org/licenses/by/4.0/'
M = {
'en': ("Every NASA Moon Rocket Starts at 1 MPH. How Does a 1965 Machine Still Carry Them?",
"""Before Artemis II could leave for the Moon at thousands of miles per hour, it had to travel four miles at less than one. The rocket and its launch tower, about 11 million pounds, rode standing up on a machine built in 1965: eight giant tracks, 57 steel shoes on each one, and a gallon of diesel burned every 32 feet. 🚀

In this video we'll follow NASA's crawler-transporter from the mining machine company that built it, to the cab where its drivers steer it, to the hardest part of the road: a ramp where a rocket more than 300 feet tall is not allowed to tilt. How do you keep something that tall level while you drive it uphill? And why, sixty years later, did NASA rebuild it instead of replacing it?""",
"Footage: NASA (public domain; NASA does not endorse this channel). Voice: AI-generated narration. Music: " + CC.replace('CC BY', 'licensed under CC BY')),
'tr': ("NASA'nın Her Ay Roketi Saatte 1,6 km ile Yola Çıkıyor. 1965 Yapımı Makine Bunu Nasıl Taşıyor?",
"""Artemis II, Ay'a saatte binlerce kilometre hızla gitmeden önce 6,4 kilometrelik bir yolu yürüyen bir insandan daha yavaş geçti. Roket ve fırlatma kulesi, toplam yaklaşık 5.000 ton, 1965 yapımı bir makinenin üstünde dimdik taşındı: sekiz dev palet, her palette 57 çelik pabuç ve her 10 metrede yaklaşık 4 litre mazot. 🚀

Bu videoda NASA'nın dev taşıyıcısını, onu yapan maden makinesi şirketinden sürücü kabinine, oradan da yolun en zor kısmına kadar takip ediyoruz: 90 metreden uzun bir roketin eğilmesine izin verilmeyen rampaya. Bu kadar yüksek bir şeyi yokuş yukarı sürerken nasıl düz tutarsınız? Ve NASA 60 yıl sonra neden yenisini yapmak yerine bunu yeniledi?""",
"Görüntüler: NASA (kamu malı; NASA bu kanalı desteklemez). Ses: yapay zekâ anlatımı. Müzik: " + CC),
'pt-BR': ("Todo Foguete Lunar da NASA Começa a 1,6 km/h. Como uma Máquina de 1965 Ainda os Carrega?",
"""Antes de partir para a Lua a milhares de quilômetros por hora, a Artemis II teve que percorrer 6,4 quilômetros mais devagar do que uma pessoa caminhando. O foguete e a torre de lançamento, cerca de 5.000 toneladas, viajaram em pé sobre uma máquina construída em 1965: oito esteiras gigantes, 57 sapatas de aço em cada uma e quase 4 litros de diesel a cada 10 metros. 🚀

Neste vídeo vamos acompanhar o crawler-transporter da NASA desde a empresa de máquinas de mineração que o construiu, passando pela cabine dos motoristas, até a parte mais difícil do caminho: uma rampa onde um foguete com mais de 90 metros não pode inclinar. Como manter algo tão alto nivelado enquanto sobe uma ladeira? E por que, 60 anos depois, a NASA preferiu reformá-lo em vez de substituí-lo?""",
"Imagens: NASA (domínio público; a NASA não endossa este canal). Voz: narração gerada por IA. Música: " + CC),
'es': ("Todo Cohete Lunar de la NASA Arranca a 1,6 km/h. ¿Cómo los Carga Aún una Máquina de 1965?",
"""Antes de salir hacia la Luna a miles de kilómetros por hora, Artemis II tuvo que recorrer 6,4 kilómetros más despacio que una persona caminando. El cohete y su torre de lanzamiento, unas 5.000 toneladas, viajaron de pie sobre una máquina construida en 1965: ocho orugas gigantes, 57 zapatas de acero en cada una y casi 4 litros de diésel cada 10 metros. 🚀

En este video seguiremos al crawler-transporter de la NASA desde la empresa de maquinaria minera que lo construyó, pasando por la cabina de sus conductores, hasta la parte más difícil del camino: una rampa donde un cohete de más de 90 metros no puede inclinarse. ¿Cómo se mantiene nivelado algo tan alto mientras sube una cuesta? ¿Y por qué, 60 años después, la NASA lo renovó en lugar de reemplazarlo?""",
"Imágenes: NASA (dominio público; la NASA no respalda este canal). Voz: narración generada por IA. Música: " + CC),
'de': ("Jede NASA-Mondrakete startet mit 1,6 km/h. Wie trägt eine Maschine von 1965 sie noch heute?",
"""Bevor Artemis II mit Tausenden Kilometern pro Stunde zum Mond aufbrechen konnte, musste die Rakete 6,4 Kilometer zurücklegen, langsamer als ein Fußgänger. Rakete und Startturm, zusammen rund 5.000 Tonnen, fuhren stehend auf einer Maschine aus dem Jahr 1965: acht riesige Raupenketten, je 57 Stahlplatten und fast 4 Liter Diesel alle 10 Meter. 🚀

In diesem Video folgen wir dem Crawler-Transporter der NASA vom Hersteller für Bergbaumaschinen, der ihn gebaut hat, über die Fahrerkabine bis zum schwierigsten Teil der Strecke: einer Rampe, auf der sich eine über 90 Meter hohe Rakete nicht neigen darf. Wie hält man etwas so Hohes waagerecht, während es bergauf fährt? Und warum hat die NASA ihn nach 60 Jahren modernisiert, statt ihn zu ersetzen?""",
"Bildmaterial: NASA (gemeinfrei; die NASA unterstützt diesen Kanal nicht). Stimme: KI-generierte Erzählung. Musik: " + CC),
'fr': ("Chaque fusée lunaire de la NASA démarre à 1,6 km/h. Comment une machine de 1965 la porte-t-elle ?",
"""Avant de partir vers la Lune à des milliers de kilomètres par heure, Artemis II a dû parcourir 6,4 kilomètres plus lentement qu'un piéton. La fusée et sa tour de lancement, environ 5 000 tonnes, ont voyagé debout sur une machine construite en 1965 : huit chenilles géantes, 57 patins d'acier sur chacune et près de 4 litres de diesel tous les 10 mètres. 🚀

Dans cette vidéo, nous suivons le crawler-transporter de la NASA depuis le fabricant d'engins miniers qui l'a construit, en passant par la cabine de ses conducteurs, jusqu'à la partie la plus difficile du trajet : une rampe où une fusée de plus de 90 mètres n'a pas le droit de pencher. Comment garder à l'horizontale quelque chose d'aussi haut en montée ? Et pourquoi, 60 ans plus tard, la NASA l'a-t-elle rénové au lieu de le remplacer ?""",
"Images : NASA (domaine public ; la NASA ne soutient pas cette chaîne). Voix : narration générée par IA. Musique : " + CC),
'id': ("Setiap Roket Bulan NASA Mulai di 1,6 km/jam. Bagaimana Mesin 1965 Masih Mengangkutnya?",
"""Sebelum berangkat ke Bulan dengan kecepatan ribuan kilometer per jam, Artemis II harus menempuh 6,4 kilometer lebih lambat dari orang berjalan kaki. Roket dan menara peluncurnya, sekitar 5.000 ton, berdiri tegak di atas mesin buatan tahun 1965: delapan roda rantai raksasa, 57 pelat baja di setiap rantai, dan hampir 4 liter solar setiap 10 meter. 🚀

Dalam video ini kita mengikuti crawler-transporter milik NASA, dari perusahaan mesin tambang yang membuatnya, ke kabin para pengemudinya, sampai bagian jalan yang paling sulit: tanjakan tempat roket setinggi lebih dari 90 meter tidak boleh miring. Bagaimana menjaga benda setinggi itu tetap rata saat menanjak? Dan mengapa setelah 60 tahun NASA memilih memperbaruinya, bukan menggantinya?""",
"Rekaman: NASA (domain publik; NASA tidak mendukung kanal ini). Suara: narasi buatan AI. Musik: " + CC),
'hi': ("NASA का हर चंद्र रॉकेट 1.6 किमी/घंटा से चलता है। 1965 की मशीन इसे आज भी कैसे ढोती है?",
"""हज़ारों किलोमीटर प्रति घंटे की रफ़्तार से चाँद की ओर जाने से पहले आर्टेमिस II को 6.4 किलोमीटर का रास्ता पैदल चलने से भी धीमी रफ़्तार से तय करना पड़ा। रॉकेट और उसका लॉन्च टावर, कुल लगभग 5,000 टन, 1965 में बनी एक मशीन पर सीधे खड़े होकर गए: आठ विशाल ट्रैक, हर ट्रैक पर 57 स्टील की प्लेटें और हर 10 मीटर पर लगभग 4 लीटर डीज़ल। 🚀

इस वीडियो में हम NASA के क्रॉलर-ट्रांसपोर्टर का सफ़र देखेंगे: इसे बनाने वाली खनन मशीनों की कंपनी से, ड्राइवर के केबिन तक, और फिर रास्ते के सबसे मुश्किल हिस्से तक, यानी वह ढलान जहाँ 90 मीटर से ऊँचा रॉकेट झुक नहीं सकता। इतनी ऊँची चीज़ को चढ़ाई पर सीधा कैसे रखा जाता है? और 60 साल बाद NASA ने इसे बदलने के बजाय आधुनिक क्यों बनाया?""",
"फ़ुटेज: NASA (सार्वजनिक डोमेन; NASA इस चैनल का समर्थन नहीं करता)। आवाज़: AI से बनी। संगीत: " + CC),
'ar': ("كل صاروخ قمري لناسا يبدأ بسرعة 1.6 كم/س. كيف ما زالت آلة من 1965 تحمله؟",
"""قبل أن تنطلق أرتميس 2 نحو القمر بسرعة آلاف الكيلومترات في الساعة، كان عليها أن تقطع 6.4 كيلومترات أبطأ من شخص يمشي. الصاروخ وبرج الإطلاق، نحو 5000 طن، سارا واقفين فوق آلة صُنعت عام 1965: ثمانية جنازير عملاقة، و57 لوحًا فولاذيًا في كل منها، ونحو 4 لترات من الديزل كل 10 أمتار. 🚀

في هذا الفيديو نتابع ناقلة ناسا الزاحفة من شركة آلات التعدين التي صنعتها، إلى مقصورة سائقيها، ثم إلى أصعب جزء من الطريق: منحدر لا يُسمح فيه لصاروخ يزيد ارتفاعه على 90 مترًا بأن يميل. كيف تُبقي شيئًا بهذا الارتفاع مستويًا وهو يصعد؟ ولماذا فضّلت ناسا بعد 60 عامًا تجديدها بدلًا من استبدالها؟""",
"اللقطات: ناسا (ملكية عامة؛ ناسا لا تدعم هذه القناة). الصوت: سرد مولّد بالذكاء الاصطناعي. الموسيقى: " + CC),
}
TAGS = "nasa crawler transporter, crawler transporter, artemis ii, artemis 2 rollout, moon rocket, sls rocket, how nasa moves rockets, saturn v, apollo, space shuttle, launch pad 39b, vehicle assembly building, kennedy space center, giant machines, extreme engineering, biggest machines, foguete da nasa, cohete lunar, nasa roketi, mondrakete, fusée lunaire, roket nasa".split(', ')
def desc(l): t, d, c = M[l]; return f'{d}\n\n{TAG}\n{c}'
def body(vid, privacy):
    return dict(id=vid, snippet=dict(title=M['en'][0], description=desc('en'), tags=TAGS, categoryId='28', defaultLanguage='en', defaultAudioLanguage='en'),
                status=dict(privacyStatus=privacy, selfDeclaredMadeForKids=False, embeddable=True, license='youtube', publicStatsViewable=True),
                localizations={l: dict(title=M[l][0], description=desc(l)) for l in M})
if __name__ == '__main__':
    for l in M: print(l, 'title', len(M[l][0]), 'desc', len(desc(l)), 'bytes', len(desc(l).encode())); assert len(M[l][0]) <= 100 and len(desc(l).encode()) < 5000 and '<' not in desc(l)
    print('tags', sum(len(t) + (2 if ' ' in t else 0) for t in TAGS) + len(TAGS) - 1)
    if len(sys.argv) > 1: json.dump(body(sys.argv[1], sys.argv[2]), open('/dev/shm/body.json', 'w'), ensure_ascii=False); print(open('/dev/shm/body.json').read())
