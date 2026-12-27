#!/usr/bin/env python3
"""PATLAYAN KÜÇÜK KANAL TARAMASI (kullanıcı 27.12: 'az abonede ama videoları inanılmaz patlamış kanallar + video konuları, İngilizceye çevirip servis edeceğiz').
python3 patlayan.py ara    -> 19 dil x 20 konu, 'bu ay + izlenme' ilk 40 (ham: /dev/shm/tara/ham.jsonl, kaldığı yerden sürer)
python3 patlayan.py kanal  -> 150K+ videoların kanallarını okur, <=100K abone + izlenme/abone >= 5 olanları seçer, son videolarını listeler (tutarlılık)
"""
import json, os, sys, re, time, subprocess, collections, statistics as st, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import panel_scan as P
T = '/dev/shm/tara'; os.makedirs(T, exist_ok=True); RAW = f'{T}/ham.jsonl'; MONTH = 'CAMSBAgEEAE'
C = 'nasılyapılır neden nasılyaşar tehlikeliis megaproje derindeniz uzay vucut hayvan antik askeri sirket psikoloji felaket ulke teknoloji suc tasit yemek kiyas'.split()
Q = {
'en': 'how it is made inside factory|why does nobody|how do people live there|most dangerous job in the world|megaproject engineering explained|deep sea what happens|what would happen in space|what happens to your body if|animal you never knew|how did ancient people build|inside military aircraft carrier submarine|how this company makes money|psychology of people who|disaster explained what went wrong|strangest country border explained|technology secret explained|how the heist was solved|biggest ship train truck engine|the dark history of food|size comparison 3d',
'es': 'cómo se fabrica por dentro|por qué nadie|cómo vive la gente en|el trabajo más peligroso del mundo|megaproyecto ingeniería explicada|qué pasa en el fondo del mar|qué pasaría en el espacio|qué le pasa a tu cuerpo si|animal que no conocías|cómo construyeron los antiguos|dentro de un portaaviones submarino militar|cómo gana dinero esta empresa|psicología de las personas que|desastre explicado qué salió mal|el país más extraño frontera|secreto de la tecnología explicado|cómo resolvieron el robo|el barco tren camión más grande del mundo|la oscura historia de la comida|comparación de tamaños 3d',
'pt': 'como é feito por dentro da fábrica|por que ninguém|como as pessoas vivem em|o trabalho mais perigoso do mundo|megaprojeto engenharia explicada|o que acontece no fundo do mar|o que aconteceria no espaço|o que acontece com seu corpo se|animal que você não conhecia|como os antigos construíram|por dentro do porta-aviões submarino militar|como essa empresa ganha dinheiro|psicologia das pessoas que|desastre explicado o que deu errado|país mais estranho fronteira|segredo da tecnologia explicado|como o roubo foi resolvido|maior navio trem caminhão do mundo|a história sombria da comida|comparação de tamanho 3d',
'de': 'so wird es hergestellt fabrik|warum niemand|wie leben menschen in|der gefährlichste job der welt|megaprojekt ingenieurskunst erklärt|was passiert in der tiefsee|was würde im weltall passieren|was passiert mit deinem körper wenn|tier das du nicht kanntest|wie bauten die menschen der antike|im inneren flugzeugträger u-boot militär|wie verdient dieses unternehmen geld|psychologie von menschen die|katastrophe erklärt was ging schief|das seltsamste land grenze|technik geheimnis erklärt|wie der raub aufgeklärt wurde|größtes schiff zug lkw der welt|die dunkle geschichte des essens|größenvergleich 3d',
'it': 'come viene prodotto dentro la fabbrica|perché nessuno|come vivono le persone in|il lavoro più pericoloso del mondo|megaprogetto ingegneria spiegata|cosa succede negli abissi|cosa succederebbe nello spazio|cosa succede al tuo corpo se|animale che non conoscevi|come costruivano gli antichi|dentro una portaerei sottomarino militare|come guadagna questa azienda|psicologia delle persone che|disastro spiegato cosa è andato storto|il paese più strano confine|segreto della tecnologia spiegato|come hanno risolto la rapina|la nave treno camion più grande del mondo|la storia oscura del cibo|confronto dimensioni 3d',
'fr': 'comment c\'est fabriqué à l\'intérieur de l\'usine|pourquoi personne|comment vivent les gens à|le métier le plus dangereux du monde|mégaprojet ingénierie expliquée|que se passe-t-il au fond de l\'océan|que se passerait-il dans l\'espace|que se passe-t-il dans votre corps si|animal que vous ne connaissiez pas|comment les anciens ont construit|à l\'intérieur d\'un porte-avions sous-marin militaire|comment cette entreprise gagne de l\'argent|psychologie des gens qui|catastrophe expliquée ce qui a mal tourné|le pays le plus étrange frontière|secret de la technologie expliqué|comment le braquage a été résolu|le plus grand navire train camion du monde|la sombre histoire de la nourriture|comparaison de taille 3d',
'pl': 'jak to jest zrobione fabryka|dlaczego nikt|jak żyją ludzie w|najniebezpieczniejsza praca świata|megaprojekt inżynieria wyjaśnienie|co się dzieje na dnie oceanu|co by się stało w kosmosie|co się stanie z twoim ciałem jeśli|zwierzę którego nie znałeś|jak budowali starożytni|wnętrze lotniskowca okrętu podwodnego|jak zarabia ta firma|psychologia ludzi którzy|katastrofa co poszło nie tak|najdziwniejszy kraj granica|tajemnica technologii|jak rozwiązano napad|największy statek pociąg ciężarówka świata|mroczna historia jedzenia|porównanie wielkości 3d',
'ru': 'как это делают внутри завода|почему никто|как живут люди в|самая опасная работа в мире|мегапроект инженерия объяснение|что происходит на дне океана|что будет в космосе если|что будет с телом если|животное о котором вы не знали|как строили древние|внутри авианосца подводной лодки|как зарабатывает эта компания|психология людей которые|катастрофа что пошло не так|самая странная страна граница|секрет технологии объяснение|как раскрыли ограбление|самый большой корабль поезд грузовик в мире|темная история еды|сравнение размеров 3d',
'uk': 'як це роблять на заводі|чому ніхто|як живуть люди в|найнебезпечніша робота у світі|мегапроєкт інженерія|що відбувається на дні океану|що буде в космосі|що станеться з тілом якщо|тварина про яку ви не знали|як будували стародавні|всередині авіаносця підводного човна|як заробляє компанія|психологія людей які|катастрофа що пішло не так|найдивніша країна кордон|секрет технології|як розкрили пограбування|найбільший корабель потяг у світі|темна історія їжі|порівняння розмірів',
'id': 'cara pembuatan di dalam pabrik|kenapa tidak ada yang|bagaimana orang hidup di|pekerjaan paling berbahaya di dunia|megaproyek teknik dijelaskan|apa yang terjadi di laut dalam|apa yang terjadi di luar angkasa|apa yang terjadi pada tubuhmu jika|hewan yang belum kamu tahu|bagaimana orang kuno membangun|di dalam kapal induk kapal selam militer|bagaimana perusahaan ini menghasilkan uang|psikologi orang yang|bencana apa yang salah|negara paling aneh perbatasan|rahasia teknologi dijelaskan|bagaimana perampokan terpecahkan|kapal kereta truk terbesar di dunia|sejarah kelam makanan|perbandingan ukuran 3d',
'vi': 'cách sản xuất bên trong nhà máy|tại sao không ai|con người sống như thế nào ở|công việc nguy hiểm nhất thế giới|siêu dự án kỹ thuật|điều gì xảy ra dưới đáy biển|điều gì xảy ra trong vũ trụ|điều gì xảy ra với cơ thể nếu|loài vật bạn chưa biết|người cổ đại xây dựng như thế nào|bên trong tàu sân bay tàu ngầm|công ty này kiếm tiền như thế nào|tâm lý học người|thảm họa điều gì đã sai|quốc gia kỳ lạ nhất biên giới|bí mật công nghệ|vụ cướp được phá như thế nào|tàu xe tải lớn nhất thế giới|lịch sử đen tối của món ăn|so sánh kích thước 3d',
'th': 'เบื้องหลังโรงงานผลิต|ทำไมไม่มีใคร|ผู้คนอยู่อย่างไรใน|งานที่อันตรายที่สุดในโลก|โครงการวิศวกรรมยักษ์|เกิดอะไรขึ้นใต้ทะเลลึก|จะเกิดอะไรขึ้นในอวกาศ|เกิดอะไรขึ้นกับร่างกายถ้า|สัตว์ที่คุณไม่เคยรู้จัก|คนโบราณสร้างอย่างไร|ภายในเรือบรรทุกเครื่องบิน เรือดำน้ำ|บริษัทนี้ทำเงินอย่างไร|จิตวิทยา คนที่|ภัยพิบัติ เกิดอะไรผิดพลาด|ประเทศแปลกที่สุด พรมแดน|ความลับเทคโนโลยี|ปล้นครั้งใหญ่ ไขคดี|เรือ รถไฟ รถบรรทุก ใหญ่ที่สุดในโลก|ประวัติศาสตร์มืดของอาหาร|เปรียบเทียบขนาด 3d',
'ja': '工場 製造 裏側|なぜ誰も|どうやって暮らしているのか|世界一危険な仕事|巨大プロジェクト 解説|深海で何が起こる|宇宙で何が起こる|体に何が起こる|知られざる動物|古代人はどうやって建てた|空母 潜水艦 内部|この会社はなぜ儲かる|心理学 人の特徴|事故 原因 解説|世界一奇妙な国 国境|技術の秘密 解説|強盗事件 解決|世界最大の船 列車 トラック|食べ物の闇の歴史|サイズ比較 3d',
'ko': '공장 만드는 과정 비밀|왜 아무도|사람들은 어떻게 살까|세상에서 가장 위험한 직업|초대형 프로젝트 공학|심해에서 무슨 일이|우주에서 무슨 일이|몸에 일어나는 일|몰랐던 동물|고대인은 어떻게 지었을까|항공모함 잠수함 내부|이 회사는 어떻게 돈을 벌까|심리학 사람 특징|참사 원인 분석|세상에서 가장 이상한 나라 국경|기술의 비밀|강도 사건 해결|세계에서 가장 큰 배 기차 트럭|음식의 어두운 역사|크기 비교 3d',
'zh': '工廠 製造 揭秘|為什麼沒有人|人們如何生活在|世界上最危險的工作|超級工程 解析|深海 發生什麼|太空中會發生什麼|身體會發生什麼|你不知道的動物|古人如何建造|航空母艦 潛艇 內部|這家公司如何賺錢|心理學 這種人|災難 原因 解析|最奇怪的國家 邊境|技術 秘密 解析|搶劫案 破案|世界最大 船 火車 卡車|食物的黑暗歷史|大小比較 3d',
'hi': 'फैक्ट्री में कैसे बनता है|क्यों कोई नहीं|लोग कैसे रहते हैं|दुनिया की सबसे खतरनाक नौकरी|मेगा प्रोजेक्ट इंजीनियरिंग|समुद्र की गहराई में क्या होता है|अंतरिक्ष में क्या होगा|शरीर के साथ क्या होता है अगर|जानवर जो आप नहीं जानते|प्राचीन लोग कैसे बनाते थे|एयरक्राफ्ट कैरियर पनडुब्बी के अंदर|यह कंपनी पैसे कैसे कमाती है|मनोविज्ञान लोग जो|हादसा क्या गलत हुआ|दुनिया का सबसे अजीब देश|टेक्नोलॉजी का राज|चोरी कैसे पकड़ी गई|दुनिया का सबसे बड़ा जहाज ट्रेन ट्रक|खाने का काला इतिहास|साइज तुलना 3d',
'ar': 'كيف يصنع داخل المصنع|لماذا لا أحد|كيف يعيش الناس في|أخطر وظيفة في العالم|مشروع هندسي ضخم شرح|ماذا يحدث في أعماق البحر|ماذا يحدث في الفضاء|ماذا يحدث لجسمك إذا|حيوان لم تكن تعرفه|كيف بنى القدماء|داخل حاملة الطائرات الغواصة|كيف تربح هذه الشركة|علم النفس الأشخاص الذين|كارثة ما الذي حدث|أغرب دولة حدود|سر التكنولوجيا|كيف تم حل السرقة|أكبر سفينة قطار شاحنة في العالم|التاريخ المظلم للطعام|مقارنة أحجام',
'fa': 'چگونه ساخته می شود کارخانه|چرا هیچ کس|مردم چگونه زندگی می کنند|خطرناک ترین شغل جهان|پروژه عظیم مهندسی|در اعماق اقیانوس چه می گذرد|در فضا چه اتفاقی می افتد|چه اتفاقی برای بدن می افتد اگر|حیوانی که نمی شناختید|باستانیان چگونه ساختند|داخل ناو هواپیمابر زیردریایی|این شرکت چگونه پول در می آورد|روانشناسی افرادی که|فاجعه چه شد|عجیب ترین کشور مرز|راز تکنولوژی|سرقت بزرگ چگونه حل شد|بزرگترین کشتی قطار جهان|تاریخ تاریک غذا|مقایسه اندازه',
'tr': 'nasıl üretiliyor fabrikanın içi|neden hiç kimse|insanlar orada nasıl yaşıyor|dünyanın en tehlikeli işi|mega proje mühendislik|okyanusun dibinde ne oluyor|uzayda ne olur|vücuduna ne olur|bilmediğin hayvan|eski insanlar nasıl inşa etti|uçak gemisi denizaltı içi|bu şirket nasıl para kazanıyor|psikoloji insanlar|felaket ne ters gitti|en garip ülke sınır|teknolojinin sırrı|soygun nasıl çözüldü|dünyanın en büyük gemisi treni kamyonu|yemeğin karanlık tarihi|boyut karşılaştırma 3d',
}
C2 = 'neden2 nasil2 sir icinde dunya yasam tarih okyanus uzay2 beden hayvan2 ada koy savas para'.split()
Q2 = {
'en': 'why|how it works|secret|inside|the world|daily life|history|ocean|planet|human body|animals|island|village|war explained|money',
'es': 'por qué|cómo funciona|secreto|por dentro|el mundo|la vida en|historia|océano|planeta|cuerpo humano|animales|isla|pueblo|guerra|dinero',
'pt': 'por que|como funciona|segredo|por dentro|o mundo|a vida em|história|oceano|planeta|corpo humano|animais|ilha|vila|guerra|dinheiro',
'de': 'warum|wie funktioniert|geheimnis|im inneren|die welt|leben in|geschichte|ozean|planet|körper|tiere|insel|dorf|krieg|geld',
'it': 'perché|come funziona|segreto|dentro|il mondo|la vita in|storia|oceano|pianeta|corpo umano|animali|isola|villaggio|guerra|soldi',
'fr': 'pourquoi|comment ça marche|secret|à l\'intérieur|le monde|la vie à|histoire|océan|planète|corps humain|animaux|île|village|guerre|argent',
'pl': 'dlaczego|jak działa|tajemnica|wnętrze|świat|życie w|historia|ocean|planeta|ciało|zwierzęta|wyspa|wioska|wojna|pieniądze',
'ru': 'почему|как устроен|тайна|внутри|мир|жизнь в|история|океан|планета|тело человека|животные|остров|деревня|война|деньги',
'uk': 'чому|як працює|таємниця|всередині|світ|життя в|історія|океан|планета|тіло людини|тварини|острів|село|війна|гроші',
'id': 'kenapa|cara kerja|rahasia|di dalam|dunia|kehidupan di|sejarah|laut|planet|tubuh manusia|hewan|pulau|desa|perang|uang',
'vi': 'tại sao|hoạt động như thế nào|bí mật|bên trong|thế giới|cuộc sống ở|lịch sử|đại dương|hành tinh|cơ thể|động vật|hòn đảo|ngôi làng|chiến tranh|tiền',
'th': 'ทำไม|ทำงานอย่างไร|ความลับ|ภายใน|โลก|ชีวิตใน|ประวัติศาสตร์|มหาสมุทร|ดาวเคราะห์|ร่างกาย|สัตว์|เกาะ|หมู่บ้าน|สงคราม|เงิน',
'ja': 'なぜ|仕組み|秘密|内部|世界|暮らし|歴史|海|惑星|人体|動物|島|村|戦争|お金',
'ko': '이유|작동 원리|비밀|내부|세계|생활|역사|바다|행성|인체|동물|섬|마을|전쟁|돈',
'zh': '為什麼|原理|秘密|內部|世界|生活|歷史|海洋|星球|人體|動物|島|村莊|戰爭|錢',
'hi': 'क्यों|कैसे काम करता है|राज|के अंदर|दुनिया|जिंदगी|इतिहास|समुद्र|ग्रह|शरीर|जानवर|द्वीप|गांव|युद्ध|पैसा',
'ar': 'لماذا|كيف يعمل|سر|داخل|العالم|الحياة في|تاريخ|المحيط|كوكب|جسم الإنسان|حيوانات|جزيرة|قرية|حرب|المال',
'fa': 'چرا|چگونه کار می کند|راز|داخل|جهان|زندگی در|تاریخ|اقیانوس|سیاره|بدن انسان|حیوانات|جزیره|روستا|جنگ|پول',
'tr': 'neden|nasıl çalışır|sırrı|içinde|dünya|yaşam|tarih|okyanus|gezegen|insan vücudu|hayvanlar|ada|köy|savaş|para',
}
def ara():
    done = {(r['l'], r['q']) for r in map(json.loads, open(RAW))} if os.path.exists(RAW) else set()
    A = [(l, c, q) for D_, K in ((Q, C), (Q2, C2)) for l, s in D_.items() for c, q in zip(K, s.split('|'))]
    assert all(len(s.split('|')) == len(C) for s in Q.values()) and all(len(s.split('|')) == len(C2) for s in Q2.values())
    jobs = [j for j in A if (j[0], j[2]) not in done]
    t0 = time.time(); n = bad = 0
    with cf.ThreadPoolExecutor(12) as ex, open(RAW, 'a') as f:
        fu = {ex.submit(P.search, q, MONTH, 40): (l, c, q) for l, c, q in jobs}
        for x in cf.as_completed(fu):
            l, c, q = fu[x]; r = x.result(); n += 1
            if not r or P.unread(r): bad += 1; continue
            f.write(json.dumps({'l': l, 'c': c, 'q': q, 'e': [{k: e.get(k) for k in ('id', 'title', 'view_count', 'channel', 'channel_id', 'duration', 'url')} for e in r]}, ensure_ascii=False) + '\n'); f.flush()
            if n % 40 == 0: print(n, '/', len(jobs), 'başarısız', bad, round(time.time() - t0), 'sn', flush=True)
    print('ARAMA BİTTİ', n, 'başarısız', bad, round(time.time() - t0), 'sn', flush=True)
def liste(cid):
    out = []
    for tab in ('videos', 'shorts'):
        r = subprocess.run(['yt-dlp', '--no-warnings', '--flat-playlist', '-J', '-I', '1:30', '--extractor-args', 'youtubetab:approximate_date', f'https://www.youtube.com/channel/{cid}/{tab}'], capture_output=True, text=True)
        try: out += [{'id': e['id'], 't': e.get('title'), 'v': e.get('view_count') or 0, 'ts': e.get('timestamp'), 'd': e.get('duration'), 's': tab == 'shorts'} for e in json.loads(r.stdout).get('entries') or []]
        except Exception: pass
    return out
def kanal(minv=150000, maxs=100000, ratio=5):
    V = {}
    for r in map(json.loads, open(RAW)):
        for e in r['e']:
            if (e.get('view_count') or 0) >= minv and e.get('channel_id'):
                x = V.setdefault(e['id'], {**e, 'l': r['l'], 'c': r['c']})
    need = {e['channel_id'] for e in V.values()}; cp = f'{T}/kanal.json'
    cache = json.load(open(cp)) if os.path.exists(cp) else {}
    todo = [c for c in need if not cache.get(c, {}).get('ok')]; print('video', len(V), 'kanal', len(need), 'okunacak', len(todo), flush=True)
    with cf.ThreadPoolExecutor(16) as ex:
        for c, i in zip(todo, ex.map(P.chan, todo)): cache[c] = i
    json.dump(cache, open(cp, 'w')); print('okunamayan kanal', sum(1 for c in need if not cache[c].get('ok')), flush=True)
    S = collections.defaultdict(list)
    for e in V.values():
        c = cache[e['channel_id']]
        if c.get('ok') and (c.get('subs') or 0) <= maxs and e['view_count'] / max(c.get('subs') or 1, 100) >= ratio: S[e['channel_id']].append(e)
    print('küçük kanal + patlayan:', len(S), flush=True); lp = f'{T}/liste.json'; L = json.load(open(lp)) if os.path.exists(lp) else {}
    todo = [c for c in S if not L.get(c)]
    with cf.ThreadPoolExecutor(12) as ex:
        for c, x in zip(todo, ex.map(liste, todo)): L[c] = x
    json.dump(L, open(lp, 'w'), ensure_ascii=False); rows = []
    for c, es in S.items():
        i = cache[c]; vs = [x['v'] for x in L.get(c) or []]
        rows.append({'cid': c, 'kanal': es[0]['channel'], 'l': es[0]['l'], 'subs': i.get('subs'), 'yas': P.age(i), 'ulke': i.get('country'), 'nvideo': i.get('videos'), 'toplam': i.get('views'),
                     'med': int(st.median(vs)) if vs else None, 'h100': sum(v >= 100000 for v in vs), 'n': len(vs), 'hit': sorted([[e['view_count'], e['title'], e['id'], e['duration'], e['c'], e['l']] for e in es], reverse=True)})
    rows.sort(key=lambda r: -r['hit'][0][0]); json.dump(rows, open(f'{T}/aday.json', 'w'), ensure_ascii=False, indent=0); print('ADAY', len(rows), flush=True)
if __name__ == '__main__': {'ara': ara, 'kanal': kanal}[sys.argv[1]]()
