# water1 Shorts: 9-language SRT + metadata. python3 shorts_meta.py [kunye|srt] ; body(k, vid, privacy) -> videos.update JSON
import os, sys, json, re
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); LONG = 'https://www.youtube.com/watch?v=DqtMUcoBfDY'; LANGS = ['en', 'tr', 'pt-BR', 'es', 'de', 'fr', 'id', 'hi', 'ar']; O = 'shorts/out'
OLD = {l: [x[-1] if isinstance(x, list) else x for x in json.load(open(f"lines{'' if l == 'en' else '_' + l[:2]}.json"))] for l in LANGS}
NEW = {
 'n0': ['This is ice. And if you touched it, it would burn you.', 'Bu bir buz. Ve ona dokunsaydın, seni yakardı.', 'Isto é gelo. E se você tocasse nele, ele te queimaria.', 'Esto es hielo. Y si lo tocaras, te quemaría.', 'Das ist Eis. Und wenn du es berührst, würde es dich verbrennen.', 'Ceci est de la glace. Et si tu la touchais, elle te brûlerait.', 'Ini es. Dan kalau kamu menyentuhnya, kamu akan terbakar.', 'यह बर्फ़ है। और अगर आप इसे छूते, तो यह आपको जला देती।', 'هذا جليد. ولو لمسته لأحرقك.'],
 'n1': ['You take a glass of water, and you just keep squeezing.', 'Bir bardak su alıyorsun ve sıkmaya hiç ara vermiyorsun.', 'Você pega um copo de água e não para de espremer.', 'Tomas un vaso de agua y no dejas de comprimirlo.', 'Du nimmst ein Glas Wasser und presst es immer weiter zusammen.', "Tu prends un verre d'eau et tu continues de le comprimer.", 'Kamu ambil segelas air, lalu terus menekannya.', 'आप एक गिलास पानी लेते हैं और उसे दबाते ही जाते हैं।', 'تأخذ كوب ماء وتستمر في ضغطه.'],
 'n2': ['Then scientists hit it with giant lasers. More than one million atmospheres.', 'Sonra bilim insanları ona dev lazerlerle vurdu. Bir milyon atmosferden fazla.', 'Depois, cientistas o atingiram com lasers gigantes. Mais de um milhão de atmosferas.', 'Luego los científicos le dispararon con láseres gigantes. Más de un millón de atmósferas.', 'Dann beschossen Forscher es mit riesigen Lasern. Mehr als eine Million Atmosphären.', "Puis des scientifiques l'ont frappée avec des lasers géants. Plus d'un million d'atmosphères.", 'Lalu para ilmuwan menembaknya dengan laser raksasa. Lebih dari satu juta atmosfer.', 'फिर वैज्ञानिकों ने उस पर विशाल लेज़र दागे। दस लाख वायुमंडल से भी ज़्यादा दबाव।', 'ثم ضربه العلماء بأشعة ليزر عملاقة. أكثر من مليون ضغط جوي.'],
 'n3': ['But keep squeezing, and one level later, it stops being water at all.', 'Ama sıkmaya devam et, bir seviye sonra artık su bile değil.', 'Mas continue espremendo e, um nível depois, já nem é mais água.', 'Pero sigue comprimiendo y, un nivel después, deja de ser agua.', 'Aber press weiter, und eine Stufe später ist es überhaupt kein Wasser mehr.', "Mais continue, et un niveau plus loin, ce n'est plus de l'eau du tout.", 'Tapi terus tekan, dan satu tingkat kemudian, itu bukan air lagi.', 'लेकिन दबाते रहिए, और एक स्तर बाद यह पानी रहता ही नहीं।', 'لكن واصل الضغط، وبعد مستوى واحد لن يعود ماءً أصلًا.'],
 'n4': ['This glass of water could go off like a five megaton bomb. You just have to crush it.', 'Bu bir bardak su, beş megatonluk bir bomba gibi patlayabilir. Tek yapman gereken onu ezmek.', 'Este copo de água poderia explodir como uma bomba de cinco megatons. Você só precisa esmagá-lo.', 'Este vaso de agua podría estallar como una bomba de cinco megatones. Solo tienes que aplastarlo.', 'Dieses Glas Wasser könnte wie eine Fünf-Megatonnen-Bombe hochgehen. Du musst es nur zerdrücken.', "Ce verre d'eau pourrait exploser comme une bombe de cinq mégatonnes. Il suffit de l'écraser.", 'Segelas air ini bisa meledak seperti bom lima megaton. Kamu hanya perlu meremukkannya.', 'यह एक गिलास पानी पाँच मेगाटन के बम की तरह फट सकता है। बस इसे कुचलना होगा।', 'كوب الماء هذا قد ينفجر كقنبلة بقوة خمسة ميغاطن. عليك فقط أن تسحقه.'],
 'l21': ['Inside a dead star, a white dwarf, even the atoms get crushed. And our whole glass is now about as small as a grain of sand.', 'Beyaz cüce denen ölü bir yıldızın içinde atomlar bile ezilir. Bütün bardağımız artık bir kum tanesi kadar.'] + [None] * 7,
 'l22': ["Harder still, and you're inside a neutron star.", 'Daha da sıkıştır, bir nötron yıldızının içindesin.', 'Ainda mais forte, e estamos dentro de uma estrela de nêutrons.', 'Aún más fuerte, y estamos dentro de una estrella de neutrones.', 'Noch stärker, und wir sind in einem Neutronenstern.', 'Encore plus fort, et nous voilà dans une étoile à neutrons.', 'Lebih kuat lagi, dan kita ada di dalam bintang neutron.', 'और ज़ोर से, और हम एक न्यूट्रॉन तारे के अंदर हैं।', 'أقوى من ذلك، ونصبح داخل نجم نيوتروني.']}
def line(l, k):
    v = NEW.get(k, [None] * 9)[LANGS.index(l)]
    if v: return v
    s = OLD[l][int(k[1:])]; return re.split(r'(?<=[.।])\s+', s, maxsplit=1)[1] if k == 'l21' else s
TAG = {'A': '#Science #Physics #Water #Ice #Shorts', 'B': '#Science #Physics #BlackHole #Water #Shorts'}; MUSIC = {'A': 'Mechanolith', 'B': 'Industrial Cinematic'}
F = {'en': ('Footage: our own 3D scenes and public-domain clips from NASA{} (no endorsement implied). Voice: AI-generated narration. Music: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' and U.S. government archives'),
 'tr': ('Görüntüler: kendi 3D sahnelerimiz ve kamu malı NASA{} görüntüleri (bu kurumlar kanalı desteklemez). Ses: yapay zekâ anlatımı. Müzik: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' ve ABD devlet arşivi'),
 'pt-BR': ('Imagens: nossas próprias cenas 3D e clipes de domínio público da NASA{} (sem endosso). Voz: narração gerada por IA. Música: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' e de arquivos do governo dos EUA'),
 'es': ('Imágenes: nuestras propias escenas 3D y clips de dominio público de la NASA{} (sin respaldo). Voz: narración generada por IA. Música: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' y de archivos del gobierno de EE. UU.'),
 'de': ('Bildmaterial: eigene 3D-Szenen und gemeinfreie Clips der NASA{} (keine Unterstützung impliziert). Stimme: KI-generiert. Musik: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' und aus US-Regierungsarchiven'),
 'fr': ('Images : nos propres scènes 3D et des extraits du domaine public de la NASA{} (sans approbation). Voix : narration générée par IA. Musique : "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' et des archives du gouvernement américain'),
 'id': ('Rekaman: adegan 3D buatan kami dan klip domain publik NASA{} (tanpa dukungan resmi). Suara: narasi buatan AI. Musik: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' serta arsip pemerintah AS'),
 'hi': ('फ़ुटेज: हमारे अपने 3D दृश्य और NASA{} के सार्वजनिक डोमेन क्लिप (कोई समर्थन नहीं)। आवाज़: AI से बनी। संगीत: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' तथा अमेरिकी सरकारी अभिलेखागार'),
 'ar': ('اللقطات: مشاهد ثلاثية الأبعاد من إنتاجنا ومقاطع ملكية عامة من ناسا{} (دون أي تأييد). الصوت: سرد مولّد بالذكاء الاصطناعي. الموسيقى: "{}" Kevin MacLeod (incompetech.com), CC BY 4.0', ' وأرشيف الحكومة الأمريكية')}
FULL = {'en': 'Full video', 'tr': 'Videonun tamamı', 'pt-BR': 'Vídeo completo', 'es': 'Video completo', 'de': 'Ganzes Video', 'fr': 'Vidéo complète', 'id': 'Video lengkap', 'hi': 'पूरा वीडियो', 'ar': 'الفيديو الكامل'}
M = {
'A': {'en': ('This Ice Would Burn Your Hand. How Can Ice Be Hotter Than Lava?', "It starts as one glass of water. Squeeze it hard enough and it freezes at room temperature. Squeeze it past a million atmospheres and it turns black, more than 2,000 °C hot, and somehow it is still ice. One level later, it isn't even water. 🧊"),
 'tr': ('Bu Buz Elini Yakardı. Buz Nasıl Lavdan Daha Sıcak Olabilir?', 'Her şey bir bardak suyla başlıyor. Yeterince sıkarsan oda sıcaklığında donuyor. Bir milyon atmosferi geçince simsiyah oluyor, 2.000 °C\'den daha sıcak ve her nasılsa hâlâ buz. Bir seviye sonra ise artık su bile değil. 🧊'),
 'pt-BR': ('Este Gelo Queimaria Sua Mão. Como o Gelo Pode Ser Mais Quente Que a Lava?', 'Tudo começa com um copo de água. Esprema o bastante e ele congela em temperatura ambiente. Passe de um milhão de atmosferas e ele fica preto, a mais de 2.000 °C, e de algum jeito continua sendo gelo. Um nível depois, já nem é água. 🧊'),
 'es': ('Este Hielo Te Quemaría la Mano. ¿Cómo Puede el Hielo Estar Más Caliente Que la Lava?', 'Todo empieza con un vaso de agua. Comprímelo lo suficiente y se congela a temperatura ambiente. Pasa del millón de atmósferas y se vuelve negro, a más de 2.000 °C, y de algún modo sigue siendo hielo. Un nivel después, ya ni siquiera es agua. 🧊'),
 'de': ('Dieses Eis würde deine Hand verbrennen. Wie kann Eis heißer als Lava sein?', 'Alles beginnt mit einem Glas Wasser. Presst man es stark genug, gefriert es bei Zimmertemperatur. Jenseits von einer Million Atmosphären wird es schwarz, über 2.000 °C heiß, und ist trotzdem noch Eis. Eine Stufe später ist es nicht einmal mehr Wasser. 🧊'),
 'fr': ('Cette glace te brûlerait la main. Comment la glace peut-elle être plus chaude que la lave ?', "Tout commence par un verre d'eau. Comprimez-le assez fort et il gèle à température ambiante. Au-delà d'un million d'atmosphères, il devient noir, à plus de 2 000 °C, et reste pourtant de la glace. Un niveau plus loin, ce n'est même plus de l'eau. 🧊"),
 'id': ('Es Ini Bisa Membakar Tanganmu. Bagaimana Es Bisa Lebih Panas dari Lava?', 'Semuanya dimulai dari segelas air. Tekan cukup kuat dan ia membeku di suhu ruang. Lewati satu juta atmosfer dan ia menjadi hitam, lebih panas dari 2.000 °C, tapi entah bagaimana tetap es. Satu tingkat kemudian, itu bahkan bukan air lagi. 🧊'),
 'hi': ('यह बर्फ़ आपका हाथ जला देगी। बर्फ़ लावा से ज़्यादा गर्म कैसे हो सकती है?', 'शुरुआत होती है एक गिलास पानी से। ज़ोर से दबाइए और वह कमरे के तापमान पर जम जाता है। दस लाख वायुमंडल के पार वह काला हो जाता है, 2,000 °C से भी गर्म, और फिर भी बर्फ़ ही रहता है। एक स्तर बाद वह पानी भी नहीं रहता। 🧊'),
 'ar': ('هذا الجليد سيحرق يدك. كيف يكون الجليد أسخن من الحمم؟', 'يبدأ الأمر بكوب ماء واحد. اضغطه بما يكفي فيتجمد في درجة حرارة الغرفة. تجاوز مليون ضغط جوي فيتحول إلى الأسود، بحرارة تفوق 2000 درجة مئوية، ومع ذلك يبقى جليدًا. وبعد مستوى واحد لن يعود ماءً أصلًا. 🧊')},
'B': {'en': ('A Glass of Water Could Go Off Like a Bomb. How Hard Would You Have to Squeeze It?', 'First it shrinks to a grain of sand. Then it is smaller than a bacterium and still weighs exactly the same. One last squeeze, and if Stephen Hawking was right, the whole glass is gone in an instant with the energy of a five megaton bomb. 💥'),
 'tr': ('Bir Bardak Su Bomba Gibi Patlayabilir. Onu Ne Kadar Sıkman Gerekir?', 'Önce bir kum tanesine dönüşüyor. Sonra bir bakteriden bile küçük, ama ağırlığı hiç değişmiyor. Son bir sıkış daha ve Stephen Hawking haklıysa bütün bardak beş megatonluk bir bombanın enerjisiyle bir anda yok oluyor. 💥'),
 'pt-BR': ('Um Copo de Água Poderia Explodir Como uma Bomba. Quanto Você Teria Que Espremer?', 'Primeiro ele encolhe até virar um grão de areia. Depois fica menor que uma bactéria e continua pesando exatamente o mesmo. Um último aperto e, se Stephen Hawking estava certo, o copo inteiro some num instante com a energia de uma bomba de cinco megatons. 💥'),
 'es': ('Un Vaso de Agua Podría Estallar Como una Bomba. ¿Cuánto Tendrías Que Comprimirlo?', 'Primero se encoge hasta ser un grano de arena. Luego es más pequeño que una bacteria y sigue pesando exactamente lo mismo. Un último apretón y, si Stephen Hawking tenía razón, todo el vaso desaparece al instante con la energía de una bomba de cinco megatones. 💥'),
 'de': ('Ein Glas Wasser könnte wie eine Bombe hochgehen. Wie stark müsste man es zusammenpressen?', 'Erst schrumpft es auf ein Sandkorn. Dann ist es kleiner als ein Bakterium und wiegt immer noch genau gleich viel. Ein letzter Druck, und wenn Stephen Hawking recht hatte, verschwindet das ganze Glas in einem Augenblick mit der Energie einer Fünf-Megatonnen-Bombe. 💥'),
 'fr': ("Un verre d'eau pourrait exploser comme une bombe. À quel point faudrait-il le comprimer ?", "D'abord, il rétrécit jusqu'à un grain de sable. Puis il devient plus petit qu'une bactérie, sans rien perdre de son poids. Une dernière pression et, si Stephen Hawking avait raison, tout le verre disparaît en un instant avec l'énergie d'une bombe de cinq mégatonnes. 💥"),
 'id': ('Segelas Air Bisa Meledak Seperti Bom. Seberapa Kuat Kamu Harus Menekannya?', 'Awalnya ia menyusut jadi sebutir pasir. Lalu lebih kecil dari bakteri, tapi beratnya tetap sama persis. Satu tekanan terakhir, dan jika Stephen Hawking benar, seluruh gelas lenyap seketika dengan energi bom lima megaton. 💥'),
 'hi': ('एक गिलास पानी बम की तरह फट सकता है। इसे कितना दबाना होगा?', 'पहले यह रेत के एक दाने जितना रह जाता है। फिर एक बैक्टीरिया से भी छोटा, पर वज़न बिल्कुल उतना ही। एक आख़िरी दबाव, और अगर स्टीफ़न हॉकिंग सही थे, तो पूरा गिलास पाँच मेगाटन के बम की ऊर्जा के साथ पल भर में ग़ायब। 💥'),
 'ar': ('كوب ماء قد ينفجر كقنبلة. ما مدى قوة الضغط المطلوبة؟', 'أولًا ينكمش إلى حبة رمل. ثم يصبح أصغر من بكتيريا، ووزنه لا يتغير أبدًا. ضغطة أخيرة، وإن كان ستيفن هوكينغ محقًا، يختفي الكوب كله في لحظة بطاقة قنبلة من خمسة ميغاطن. 💥')}}
ALT = {'A': ['Never Touch This Ice. What Happens When You Crush Water a Million Times?', 'It Was Just a Glass of Water. Why Did It Turn Black?'], 'B': ['You Only Need One Glass of Water. How Does It Become a Black Hole?', 'This Glass Is Now Smaller Than a Germ. Why Does It Still Weigh the Same?']}
TAGS = {'A': 'black ice, superionic ice, hot ice, ice vii, compressed water, extreme pressure, what happens if, water experiment, physics, science shorts, giant lasers, states of matter, hotter than lava, gelo negro, hielo negro, siyah buz, schwarzes eis, glace noire, es hitam',
 'B': 'black hole, hawking radiation, neutron star, white dwarf, compressed water, what happens if, glass of water, five megaton, atomic bomb energy, physics, space facts, science shorts, buraco negro, agujero negro, kara delik, schwarzes loch, trou noir, lubang hitam'}
def desc(k, l): c, x = F[l]; return f"{M[k][l][1]}\n\n{FULL[l]}: {LONG}\n\n{TAG[k]}\n{c.format(x if k == 'B' else '', MUSIC[k])}: https://creativecommons.org/licenses/by/4.0/"
def body(k, vid, privacy): return {'id': vid, 'snippet': {'title': M[k]['en'][0], 'description': desc(k, 'en'), 'tags': TAGS[k].split(', '), 'categoryId': '28', 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'}, 'status': {'privacyStatus': privacy, 'selfDeclaredMadeForKids': False, 'embeddable': True, 'license': 'youtube', 'publicStatsViewable': True}, 'localizations': {l: {'title': M[k][l][0], 'description': desc(k, l)} for l in LANGS}}
def ts(x): m = round(x * 1000); return '%02d:%02d:%02d,%03d' % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000)
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    for k in M: assert set(M[k]) == set(LANGS); [print('LONG TITLE', k, l, len(M[k][l][0])) for l in LANGS if len(M[k][l][0]) > 97]; assert len(TAGS[k]) < 480, len(TAGS[k])
    for k, v in NEW.items(): assert len(v) == 9, k
    a = sys.argv[1:]
    if 'kunye' in a:
        o = ['The World Amazes: 2 Shorts (su videosundan dikey). Kategori: Bilim ve Teknoloji (28). Çocuklara özel değil.', 'Studio notu: her Short -> İlgili video = su videosu (DqtMUcoBfDY), elle seçilir.', '']
        for k, n in (('A', '1) KARA BUZ'), ('B', '2) BİR BARDAK BOMBA')):
            o += ['=' * 60, n, '=' * 60, 'Yedek başlıklar: ' + ' | '.join(ALT[k]), '']
            for l in LANGS: o += [f'[{l}] BAŞLIK: {M[k][l][0]}', f'[{l}] AÇIKLAMA:', desc(k, l), '']
            o += ['Etiketler (YouTube tags): ' + TAGS[k], '']
        open(f'{O}/KUNYE_shorts.txt', 'w', encoding='utf-8').write('\n'.join(o))
    if 'srt' in a:
        def split(s, m=42):
            out = []
            for p in re.split(r'(?<=[.!?؟।,،])\s+', s):
                if out and len(out[-1]) + len(p) + 1 <= m: out[-1] += ' ' + p
                else: out.append(p)
            res = []
            for p in out:
                while len(p) > m + 16: c = p.rfind(' ', 0, m + 1); res.append(p[:c]); p = p[c + 1:]
                res.append(p)
            return res
        for k in 'AB':
            for l in LANGS:
                n = 0; o = []
                for id_, a_, b_ in json.load(open(f'shorts/timing_{k}.json')):
                    ps = split(line(l, id_)); tot = sum(map(len, ps)); acc = 0
                    for q in ps: x0 = a_ + (b_ - a_) * acc / tot; acc += len(q); x1 = a_ + (b_ - a_) * acc / tot; n += 1; o.append(f'{n}\n{ts(x0)} --> {ts(x1 - .02)}\n{q}\n')
                open(f'{O}/water_{k}_{l}.srt', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
    print('meta ok')
