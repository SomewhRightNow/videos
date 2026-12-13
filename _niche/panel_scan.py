#!/usr/bin/env python3
"""NİŞ RADARI v3 (8 dil + gelir/üretim/risk + model kanallar + büyüme). v2 (anahtarsız; yt-dlp arama + kanal About sayfaları). Kullanıcı 13.12:
'eskiden beri yükseliyorsa zaten çok kanal vardır; AZ kanal var ve patlamaya meyilli ise onu getir;
veri doğruluğu ve çeşitliliği kıymetli'.

Her niş (arama sorgusu) için 4 arama:
  M = bu ay, izlenmeye göre ilk 30      -> talep: 100K+ video, bunları yapan FARKLI kanallar
  Y = bu yıl, izlenmeye göre ilk 25     -> yenilik hesabı için
  A = tüm zamanlar, izlenmeye göre ilk 20 -> yenilik (kaçı bu yıl) + yerleşik dev kanallar
  W = bu hafta, yükleme tarihine göre ilk 60 -> arz/rekabet: bu hafta video yükleyen farklı kanal sayısı
Kanal bilgisi (abone, açılış tarihi, video sayısı) kanalın About sayfasından okunur.
Keşif: 1. turda genç/küçük kanalların patlayan başlıklarında >=3 farklı kanalda geçen ve listede
olmayan 2-3 kelimelik ifadeler 2. turda ayrı niş olarak taranır (source = 'keşif').
Doğruluk: video değil farklı kanal sayılır; tek kanalın payı ve veri kapsamı (güven) raporlanır.
"""
import json, os, re, subprocess, sys, time, datetime, collections, statistics, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'panel'); os.makedirs(OUT, exist_ok=True)
CACHE = os.path.join(D, 'chan_cache.json')
SP = {'M': ('CAMSBAgEEAE', 30), 'Y': ('CAMSBAgFEAE', 25), 'A': ('CAMSAhAB', 20), 'W': ('CAISBAgDEAE', 60)}
NOW = datetime.datetime.now(datetime.timezone.utc)
YOUNG_DAYS, SMALL_SUBS, HIT = 548, 100000, 100000
LANGS = ['es', 'pt', 'hi', 'ar', 'tr', 'fr', 'de', 'id']
LANG_NAME = {'en': 'İngilizce', 'es': 'İspanyolca', 'pt': 'Portekizce', 'hi': 'Hintçe', 'ar': 'Arapça', 'tr': 'Türkçe', 'fr': 'Fransızca', 'de': 'Almanca', 'id': 'Endonezce'}
LW = {k: set(v.split()) for k, v in {
    'en': 'the and of to is you this that with for how why what was are my your when they',
    'es': 'el los las y del al una es está qué cómo más muy sin hizo nadie todo esto historia niño también cuando pero fue son hay con español historias',
    'pt': 'o os e do da dos das não em um uma é você mais muito sem fez ninguém tudo isso história também quando mas foi são tem ao na no com português portugues histórias',
    'fr': 'le les des du une est et pour avec dans qui ce cette il elle ne pas plus sur au aux histoire comment pourquoi vous je français histoires',
    'de': 'der die das und ist nicht ein eine mit für auf den dem des wie warum was ich du zu im geschichte auch sich deutsch',
    'tr': 'bir ve bu için ile ne nasıl neden çok daha gibi kadar oldu olan hikaye hikayesi değil ama mı mu mü türkçe belgesel',
    'id': 'yang dan di ini itu dengan untuk dari tidak ada ke akan bisa cara kisah cerita apa kenapa jadi indonesia'}.items()}
LMARK = {'es': 'ñ¿¡', 'pt': 'ãõ', 'tr': 'ğış', 'de': 'ßä', 'fr': 'èêàùœ'}
HINGLISH = set('hai hain ka ki ke kya kaise mein aur se ko nahi wala wali kahani ek bhi tha thi kyu kyun kaun apne hindi'.split())

def lang_ok(title, lang):
    t = (title or '').lower()
    if lang == 'ar': return bool(re.search(r'[\u0600-\u06FF]', t))
    if lang == 'hi': return bool(re.search(r'[\u0900-\u097F]', t)) or bool(set(re.findall(r'\w+', t)) & HINGLISH)
    toks = re.findall(r'\w+', t)
    def sc(L): return sum(1 for w in toks if w in LW[L]) + 2 * sum(1 for ch in LMARK.get(L, '') if ch in t)
    me = sc(lang)
    return me >= 1 and me >= max(sc(o) for o in LW if o != lang)

CAT_RPM = {**{c: 3 for c in 'Finance Business Tech Health Cars Law Home'.split()},
           **{c: 1 for c in ['Story', 'Animation', 'AI video', 'Horror', 'Gaming', 'Movies', 'Anime', 'Music', 'Comedy', 'Pets', 'Satisfying', 'Survival', 'Farming']}}
LANG_RPM = {'en': 1, 'de': 1, 'fr': 0.5, 'es': 0, 'pt': 0, 'ar': 0, 'tr': -0.5, 'id': -0.5, 'hi': -0.5}

def revenue(cat, lang):
    t = CAT_RPM.get(cat, 2) + LANG_RPM.get(lang, 0)
    return ('yüksek', 100) if t >= 3.5 else ('orta', 60) if t >= 2.5 else ('düşük', 25)

def has(q, words):  # kelime başından eşleş; 4 harf ve altı kelimeler tam eşleşir (war != award, ai != thai)
    return any(re.search(r'(?<!\w)' + re.escape(w.strip()) + (r'(?!\w)' if len(w.strip()) <= 4 else ''), q) for w in words)

def production(text):
    q = text.lower()
    if has(q, ['recap', 'tv series', 'movie explained']) or (has(q, ['anime']) and has(q, ['explained', 'recap'])): return 55, 'Film/anime görüntüsü + anlatım'
    if has(q, ['tutorial', 'coding', 'ai tools']): return 70, 'Ekran kaydı + seslendirme'
    if has(q, ['roblox', 'minecraft', 'gta', 'gameplay']): return 60, 'Oyun kaydı + seslendirme'
    if has(q, ['funny', 'fails', 'caught on camera', 'footage', 'bodycam', 'dogs', 'cat videos', 'cats', 'interview moments', 'satisfying video']): return 35, 'Derleme: başkasının görüntüsü'
    if has(q, ['recipe', 'cooking', 'street food', 'eating', 'workout', 'calisthenics', 'fitness', 'vlog', 'van life', 'camping', 'fishing',
               'bushcraft', 'primitive', 'survival skills', 'diy', 'craft', 'woodworking', 'renovation', 'restoration', 'makeup', 'fashion',
               'house tour', 'day in the life', 'minimalism', 'asmr', 'farm', 'village', 'skits', 'review', 'timelapse', 'experiment',
               'mitti', 'miniature', 'kitchen', 'wood cutting', 'house making', 'heavy rain', 'useful forest', 'save soap', 'clay']):
        return 40, 'Çekim gerekir (yüz göstermeden de olur)'
    if has(q, ['news']): return 85, 'Yüzsüz: haber + seslendirme, günlük takip ister'
    return 100, 'Yüzsüz: yapay zekâ görsel + seslendirme'

def risks(text, src, newness, week_med=None):
    q = text.lower(); out = []; pen = 0
    if has(q, ['recap', 'funny', 'fails', 'caught on camera', 'footage', 'bodycam', 'interview moments', 'tv series', 'movie explained', 'anime', 'compilation', 'try laugh']):
        out.append('Tekrar kullanılan içerik: para kazanma reddi riski'); pen += 15
    if has(q, ['kids', 'nursery', 'rhymes', 'roblox', 'minecraft', 'meow billi', 'sheru bhai', 'cartoon']):
        out.append('Çocuk kitlesi: "çocuklara özel" sayılırsa gelir düşer'); pen += 10
    if has(q, ['crime', 'war', 'bodycam', 'horror', 'creepy', 'scary', 'court', 'crash', 'killer', 'murder', 'analog horror']):
        out.append('Şiddet/korku: bazı reklamlar kısıtlanabilir'); pen += 5
    if has(q, ['finance', 'crypto', 'stock', 'money', 'side hustle', 'income', 'billionaire']):
        out.append('Finans: "yatırım tavsiyesi değildir" notu ekle')
    if has(q, ['ai']):
        out.append('Gerçekçi yapay zekâ görüntüsü: YouTube etiketi gerekir')
    if src == 'keşif' and newness >= 0.9 and (week_med or 0) < 5000:  # yeni yüklenenler izlenmiyorsa olay bitmiş
        out.append('Yeni olay/trend: kalıcılığı belirsiz'); pen += 20
    return out, pen

EMOJI = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF]')

def search(q, sp, n):
    url = 'https://www.youtube.com/results?search_query=' + q.replace(' ', '+') + '&sp=' + sp
    for k in range(3):
        try:
            r = subprocess.run(['yt-dlp', '--no-warnings', '--flat-playlist', '-J', '-I', f'1:{n}', url],
                               capture_output=True, text=True, timeout=120)
            E = [e for e in (json.loads(r.stdout).get('entries') or []) if e.get('id')]
            if E: return E
        except Exception:
            pass
        time.sleep(2 + 3 * k)
    return None  # None = arama başarısız (0 sonuçtan farklı)

def num(t):
    t = (t or '').replace(',', '').strip()
    m = re.match(r'([\d.]+)\s*([KMB]?)', t)
    return int(float(m.group(1)) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m.group(2)]) if m else None

def chan(cid):
    for k in range(2):
        try:
            r = subprocess.run(['curl', '-s', '-m', '25', '-H', 'Accept-Language: en-US,en;q=0.9',
                                f'https://www.youtube.com/channel/{cid}/about'], capture_output=True, text=True, timeout=40)
            s = r.stdout; i = s.find('"aboutChannelViewModel":{')
            if i < 0: time.sleep(2); continue
            s2 = s[i:i + 80000]
            g = lambda key: (re.search(r'"' + key + r'":"([^"]+)"', s2) or [None, None])[1]
            j = re.search(r'"joinedDateText":\{"content":"Joined ([A-Za-z]+ \d+, \d{4})', s2)
            return {'subs': num((g('subscriberCountText') or '').split(' ')[0]),
                    'videos': num((g('videoCountText') or '').split(' ')[0]),
                    'views': num((g('viewCountText') or '').split(' ')[0]),
                    'country': g('country'),
                    'joined': datetime.datetime.strptime(j.group(1), '%b %d, %Y').date().isoformat() if j else None,
                    'ok': True, 'at': NOW.date().isoformat()}
        except Exception:
            time.sleep(2)
    return {'ok': False}

def age(c):
    return (NOW.date() - datetime.date.fromisoformat(c['joined'])).days if c.get('joined') else None

def unread(E):  # YouTube bazen sonuçları izlenme/kanal bilgisi okunamayan bir düzende verir: bu 0 izlenme DEĞİLDİR
    return bool(E) and sum(1 for e in E if e.get('view_count') is None or not e.get('channel_id')) / len(E) > 0.5

def repair(res, rounds=3):  # okunamayan aramaları tekrarla; olmazsa None (= başarısız) yap
    for rnd in range(rounds + 1):
        bad = [(q, k) for q, v in res.items() for k in SP if unread(v.get(k))]
        if not bad: return 0
        if rnd == rounds:
            for q, k in bad: res[q][k] = None
            return len(bad)
        time.sleep(5 * (rnd + 1))
        with cf.ThreadPoolExecutor(4) as ex:
            for (q, k), r in zip(bad, ex.map(lambda j: search(j[0], *SP[j[1]]), bad)):
                if r is not None: res[q][k] = r

def run_searches(queries):
    jobs = [(q, k) for q in queries for k in SP]
    res = collections.defaultdict(dict)
    with cf.ThreadPoolExecutor(8) as ex:
        for (q, k), r in zip(jobs, ex.map(lambda j: search(j[0], *SP[j[1]]), jobs)):
            res[q][k] = r
    n = repair(res)
    print(f'okunamayan arama tekrarlandı; kalıcı okunamayan: {n}', file=sys.stderr)
    return res

def fill_channels(res, cache):
    need = set()
    for v in res.values():
        for k in ('M', 'A'):
            for e in v.get(k) or []:
                if e.get('channel_id') and (k == 'A' or (e.get('view_count') or 0) >= 50000): need.add(e['channel_id'])
    today = NOW.date().isoformat(); old = (NOW.date() - datetime.timedelta(days=2)).isoformat()
    def stale(c):
        x = cache.get(c, {})
        if not x.get('ok'): return True
        if x.get('at', '') < old: return True
        return x.get('at') != today and (age(x) or 99999) < YOUNG_DAYS  # genç kanallar her gün (büyüme için)
    todo = [c for c in need if stale(c)]
    with cf.ThreadPoolExecutor(12) as ex:
        for c, info in zip(todo, ex.map(chan, todo)):
            cache[c] = info
    return len(need), sum(1 for c in need if cache.get(c, {}).get('ok'))

def niche_row(q, cat, src, v, cache, lang='en', concept=None):
    concept = concept or q
    M, Y, A, W = (v.get(k) for k in 'MYAW')
    if M is None or A is None or W is None: return None, [], [], []
    if lang != 'en':  # sadece o dildeki videolar sayılır
        M = [e for e in M if lang_ok(e.get('title'), lang)]
        A = [e for e in A if lang_ok(e.get('title'), lang)]
        Y = [e for e in (Y or []) if lang_ok(e.get('title'), lang)]
        w_all = len(W); W = [e for e in W if lang_ok(e.get('title'), lang)]
    ids_y = {e['id'] for e in (Y or [])}
    hits_all = [e for e in v.get('M') if (e.get('view_count') or 0) >= HIT]
    hits = [e for e in M if (e.get('view_count') or 0) >= HIT]
    lang_match = round(len(hits) / len(hits_all), 2) if hits_all else None
    hit_ch = collections.Counter(e.get('channel_id') for e in hits if e.get('channel_id'))
    known = [c for c in hit_ch if cache.get(c, {}).get('ok')]
    young_ch = [c for c in known if (age(cache[c]) or 99999) < YOUNG_DAYS]
    small_ch = [c for c in known if cache[c].get('subs') is not None and cache[c]['subs'] < SMALL_SUBS]
    top_share = round(max(hit_ch.values()) / len(hits), 2) if hit_ch else 0
    newness = round(sum(1 for e in A if e['id'] in ids_y) / len(A), 2) if A else 0
    is_news = bool(re.search(r'\bnews\b', concept.lower()))  # haberde 'yeni video' doğal; yenilik ölçüsü anlamsız
    a_ch = {e.get('channel_id') for e in A if e.get('channel_id')}
    big = [c for c in a_ch if cache.get(c, {}).get('ok') and (cache[c].get('subs') or 0) >= 1000000 and (age(cache[c]) or 0) >= 5 * 365]
    big_share = round(len(big) / max(len(a_ch), 1), 2)
    w_ch = len({e.get('channel_id') for e in W if e.get('channel_id')})
    week_ok = len(W) >= (10 if lang == 'en' else 6) and w_ch > 0  # haftalık arama güvenilir mi
    w_views = [e.get('view_count') or 0 for e in W]
    w_med = int(statistics.median(w_views)) if w_views else 0
    m_med = int(statistics.median([e.get('view_count') or 0 for e in M])) if M else 0
    shorts = sum(1 for e in hits if (e.get('duration') or 999) <= 180)
    nh = len(hit_ch)
    young_sh = round(len(young_ch) / nh, 2) if nh else 0
    nw = young_sh if is_news else newness
    small_sh = round(len(small_ch) / nh, 2) if nh else 0
    demand = min(nh / 10, 1)
    low_comp = round(1 - min(w_ch / 50, 1), 2) if week_ok else 0.3  # bilinmiyorsa rekabet az sayılmaz
    underserved = min(w_med / 20000, 1) if week_ok else 0
    score = round(100 * (0.25 * young_sh + 0.20 * nw + 0.20 * (low_comp * 0.6 + (1 - big_share) * 0.4) + 0.20 * demand + 0.15 * underserved))
    coverage = round(len(known) / max(nh, 1), 2) if nh else 1
    conf = 'yüksek' if nh >= 6 and coverage >= 0.9 else 'orta' if nh >= 3 and coverage >= 0.7 else 'düşük'
    if not week_ok: conf = 'düşük'
    if lang != 'en' and lang_match is not None and lang_match < 0.5 and conf == 'yüksek': conf = 'orta'
    if week_ok and nh >= 3 and young_sh >= 0.35 and w_ch <= 38 and big_share <= 0.3 and top_share <= 0.5: label = 'FIRSAT: AZ KANAL, PATLIYOR'
    elif nh >= 3 and (young_sh >= 0.4 or nw >= 0.4): label = 'YENİ KANALLAR GİRİYOR'
    elif nw < 0.2 and young_sh < 0.25 and (w_ch > 35 or big_share > 0.4): label = 'KALABALIK / ESKİ'
    elif nh < 2: label = 'TALEP ZAYIF'
    else: label = 'NORMAL'
    best = max(M, key=lambda e: e.get('view_count') or 0) if M else {}
    # kazanan kalıplar (bu ay 100K+ videolar)
    tl = [e.get('title') or '' for e in hits]
    sh = lambda f: round(sum(1 for t in tl if f(t)) / len(tl), 2) if tl else None
    longs = [(e.get('duration') or 0) / 60 for e in hits if (e.get('duration') or 0) > 180]
    # model kanallar: bu nişte patlayan genç (yoksa küçük, yoksa herhangi) kanallar
    agg = {}
    for e in hits:
        cid = e.get('channel_id')
        if not cid: continue
        a = agg.setdefault(cid, {'views': 0, 'n': 0, 'name': e.get('channel') or e.get('uploader') or ''}); a['views'] += e.get('view_count') or 0; a['n'] += 1
    def kind(cid):
        c = cache.get(cid, {})
        if not c.get('ok'): return 3
        return 0 if (age(c) or 99999) < YOUNG_DAYS else 1 if (c.get('subs') or 10**9) < SMALL_SUBS else 2
    models = []
    for i, cid in enumerate(sorted(agg, key=lambda c: (kind(c), -agg[c]['views']))[:3]):
        c = cache.get(cid, {}); ag = age(c) if c.get('ok') else None
        models.append({'key': q + ' #' + str(i + 1), 'niche': q, 'lang': lang, 'rank': i + 1, 'channel': agg[cid]['name'],
                       'url': 'https://www.youtube.com/channel/' + cid, 'subs': c.get('subs'), 'age_days': ag, 'videos': c.get('videos'),
                       'per_week': round(c['videos'] / (ag / 7), 1) if ag and ag >= 14 and c.get('videos') else None,
                       'subs_per_day': round(c['subs'] / ag) if ag and c.get('subs') else None,
                       'niche_hits': agg[cid]['n'], 'niche_views': agg[cid]['views'], 'young': kind(cid) == 0})
    yp = [m['per_week'] for m in models if m['young'] and m['per_week']]
    rev, rev_s = revenue(cat, lang)
    prod_s, prod = production(concept + ' ' + q)
    rk, pen = risks(concept + ' ' + q, src, newness, w_med)
    if is_news: rk.append('Haber: yenilik ölçüsü yerine genç kanal payı kullanıldı')
    action = max(0, min(100, round(0.7 * score + 0.15 * rev_s + 0.15 * prod_s - pen)))  # veri ağır basar
    row = {'niche': q, 'lang': lang, 'lang_name': LANG_NAME[lang], 'concept': concept, 'lang_match': lang_match,
           'action_score': action, 'revenue': rev, 'production': prod, 'production_score': prod_s, 'risks': ' · '.join(rk),
           'long_minutes': round(statistics.median(longs), 1) if longs else None, 'title_numbers': sh(lambda t: re.search(r'\d', t)),
           'title_question': sh(lambda t: '?' in t or '؟' in t), 'title_caps': sh(lambda t: re.search(r'\b[A-Z]{4,}\b', t)),
           'title_emoji': sh(lambda t: EMOJI.search(t)), 'title_length': int(statistics.median([len(t) for t in tl])) if tl else None,
           'young_per_week': round(statistics.median(yp), 1) if yp else None,
           'category': cat, 'source': src, 'score': score, 'label': label, 'confidence': conf,
           'hit_videos': len(hits), 'hit_channels': nh, 'young_channels': len(young_ch), 'small_channels': len(small_ch),
           'young_share': young_sh, 'small_share': small_sh, 'top_channel_share': top_share,
           'newness': newness, 'week_channels': w_ch if week_ok else None, 'week_uploads': len(W), 'week_median_views': w_med,
           'month_median_views': m_med, 'big_incumbent_share': big_share, 'shorts_share': round(shorts / len(hits), 2) if hits else 0,
           'channel_coverage': coverage, 'example_title': best.get('title') or '',
           'example_url': 'https://www.youtube.com/watch?v=' + best['id'] if best.get('id') else '',
           'scanned': NOW.strftime('%Y-%m-%dT%H:%M:%SZ')}
    ex = []
    for i, e in enumerate(sorted(M, key=lambda e: -(e.get('view_count') or 0))[:6]):
        c = cache.get(e.get('channel_id') or '', {}); dur = e.get('duration') or 0
        ex.append({'key': q + ' #' + str(i + 1), 'niche': q, 'lang': lang, 'rank': i + 1, 'title': e.get('title') or '',
                   'url': 'https://www.youtube.com/watch?v=' + e['id'], 'views': e.get('view_count'),
                   'channel': e.get('channel') or e.get('uploader') or '',
                   'channel_url': 'https://www.youtube.com/channel/' + e['channel_id'] if e.get('channel_id') else '',
                   'subs': c.get('subs') if c.get('ok') else None, 'channel_age_days': age(c) if c.get('ok') else None,
                   'format': 'Shorts' if dur and dur <= 180 else 'Long'})
    row['examples_n'] = len(ex)
    vids = []
    for e in M:
        vc = e.get('view_count') or 0
        if vc < 50000: continue
        c = cache.get(e.get('channel_id') or '', {})
        subs = c.get('subs') if c.get('ok') else None
        dur = e.get('duration') or 0
        vids.append({'title': e.get('title') or '', 'url': 'https://www.youtube.com/watch?v=' + e['id'], 'views': vc,
                     'channel': e.get('channel') or e.get('uploader') or '', 'channel_id': e.get('channel_id'),
                     'subs': subs, 'channel_joined': c.get('joined'), 'channel_age_days': age(c) if c.get('ok') else None,
                     'channel_videos': c.get('videos'), 'outlier': round(vc / max(subs, 1000), 1) if subs else None,
                     'format': 'Shorts' if dur and dur <= 180 else 'Long', 'minutes': round(dur / 60, 1) if dur else None,
                     'niche': q, 'category': cat, 'lang': lang})
    return row, vids, ex, models

STOP = set("""the a an of to in and is for on with you your this that it was are how why what when who i my me we our be at by
from as or vs not all new no video videos shorts short viral trending full part episode live now hour hours minutes day days
years year one like just get got can will his her he she him they them out into about after over most every only than then
there their has have had did does top best world but ago were make made old without until nobody never ever here way back
still even these those its off down too very more much many some any first last next thing things know need want look see
watch went goes going came come took take gave give man men people hindi english urdu tamil telugu bangla shorts feed
story stories explained documentary animation""".split())

def phrases(title):
    t = re.sub(r'#\S+', ' ', title.lower())
    t = re.sub(r'[|:\-–—()\[\]!?.,"]', ' | ', t)  # cümle parçalarını ayır; ifadeler sınırı aşmasın
    out = set()
    for part in t.split('|'):
        ws = [w for w in re.findall(r"[a-z][a-z']{2,}", part) if w not in STOP]
        out |= set(' '.join(p) for p in zip(ws, ws[1:])) | set(' '.join(p) for p in zip(ws, ws[1:], ws[2:]))
    return out

def _old_phrases(title):
    ws = [w for w in re.findall(r"[a-z][a-z']{2,}", title.lower()) if w not in STOP]
    return set(' '.join(p) for p in zip(ws, ws[1:])) | set(' '.join(p) for p in zip(ws, ws[1:], ws[2:]))

def main():
    t0 = time.time()
    seeds = []
    for ln in open(os.path.join(D, 'seeds_general.txt')):
        ln = ln.strip()
        if ln and not ln.startswith('#') and '|' in ln:
            c, q = [x.strip() for x in ln.split('|', 1)]; seeds.append((c, q))
    cat_of = {q: c for c, q in seeds}; src_of = {q: 'liste' for _, q in seeds}
    lang_of, concept_of = {}, {}
    for ln in open(os.path.join(D, 'seeds_lang.tsv'), encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'): continue
        p = ln.rstrip('\n').split('\t')
        for L, qq in zip(LANGS, p[1:]):
            qq = qq.strip()
            if qq and qq not in cat_of: cat_of[qq] = cat_of[p[0]]; src_of[qq] = 'dil'; lang_of[qq] = L; concept_of[qq] = p[0]
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    RES = '/dev/shm/niche_res.json' if os.path.isdir('/dev/shm') else os.path.join(D, 'niche_res.json')
    reuse = '--reuse' in sys.argv and os.path.exists(RES)
    res = collections.defaultdict(dict, json.load(open(RES))['r1']) if reuse else run_searches(list(cat_of))
    if reuse: print('tekrar: kalıcı okunamayan', repair(res), file=sys.stderr)
    if not reuse: json.dump({'r1': res}, open(RES, 'w'))
    n1, k1 = fill_channels(res, cache)
    print(f'tur1 {len(seeds)} niş, kanal {k1}/{n1}, {round(time.time()-t0)} s', file=sys.stderr)
    # keşif: genç/küçük kanalların 100K+ başlıklarında >=3 farklı kanalda geçen yeni ifadeler
    ph = collections.defaultdict(lambda: [set(), 0, collections.Counter()])
    seedtxt = ' '.join(q for _, q in seeds)
    for q, v in res.items():
        if q in lang_of: continue
        for e in v.get('M') or []:
            c = cache.get(e.get('channel_id') or '', {})
            if (e.get('view_count') or 0) < HIT or not c.get('ok'): continue
            if not ((age(c) or 99999) < YOUNG_DAYS or (c.get('subs') or 10**9) < SMALL_SUBS): continue
            for p in phrases(e.get('title') or ''):
                ph[p][0].add(e['channel_id']); ph[p][1] += e.get('view_count') or 0; ph[p][2][cat_of[q]] += 1
    raw = sorted(((p, chs, vw, cats.most_common(1)[0][0]) for p, (chs, vw, cats) in ph.items()
                  if len(chs) >= 3 and p not in seedtxt), key=lambda x: (-len(x[1]), -x[2]))
    cands, kept = [], []  # aynı kanal grubundan çıkan parça ifadeleri ele (Jaccard >= 0.5 ya da alt dize)
    for p, chs, vw, cat in raw:
        if any((p in kp or kp in p) or len(chs & kc) / len(chs | kc) >= 0.5 for kp, kc in kept): continue
        kept.append((p, chs)); cands.append((p, len(chs), vw, cat))
    disc = [(cat, p) for p, nch, vw, cat in cands[:40]]
    if disc:
        saved = json.load(open(RES)) if os.path.exists(RES) else {}
        res2 = saved['r2'] if reuse and 'r2' in saved and set(saved['r2']) == {q for _, q in disc} else run_searches([q for _, q in disc])
        if reuse: repair(res2)
        saved['r2'] = res2; json.dump(saved, open(RES, 'w'))
        for c, q in disc: cat_of[q] = c; src_of[q] = 'keşif'
        res.update(res2)
        n2, k2 = fill_channels(res2, cache)
        print(f'tur2 keşif {len(disc)} niş, kanal {k2}/{n2}, {round(time.time()-t0)} s', file=sys.stderr)
    json.dump(cache, open(CACHE, 'w'))
    niches, videos, failed, examples, models = [], {}, [], [], []
    for q, v in res.items():
        row, vids, ex, mo = niche_row(q, cat_of[q], src_of[q], v, cache, lang_of.get(q, 'en'), concept_of.get(q))
        if row is None: failed.append(q); continue
        niches.append(row); examples.extend(ex); models.extend(mo)
        for vd in vids: videos.setdefault(vd['url'], vd)
    # yeni kanallar: 18 aydan genç, bu ay 100K+ videosu olan kanallar
    chans = collections.defaultdict(lambda: {'hit_videos': 0, 'month_views': 0, 'niches': set()})
    for vd in videos.values():
        if vd['channel_age_days'] is not None and vd['channel_age_days'] < YOUNG_DAYS and vd['views'] >= HIT:
            c = chans[vd['channel_id']]; c['hit_videos'] += 1; c['month_views'] += vd['views']; c['niches'].add(vd['niche'])
            c.update({'lang': vd['lang'], 'channel_id': vd['channel_id'], 'channel': vd['channel'], 'subs': vd['subs'], 'joined': vd['channel_joined'], 'age_days': vd['channel_age_days'],
                      'videos': vd['channel_videos'], 'url': 'https://www.youtube.com/channel/' + vd['channel_id'], 'category': vd['category']})
    channels = sorted(({**{k: v for k, v in c.items() if k != 'niches'}, 'niches': ', '.join(sorted(c['niches']))} for c in chans.values()),
                      key=lambda r: -r['month_views'])[:200]
    chp = os.path.join(D, 'chan_hist.json')
    ch_hist = json.load(open(chp)) if os.path.exists(chp) else {}
    today = NOW.date().isoformat()
    for cid, x in cache.items():  # genç kanalların günlük abone/izlenme kaydı
        if x.get('ok') and x.get('at') == today and x.get('subs') and (age(x) or 99999) < YOUNG_DAYS:
            h = [p for p in ch_hist.get(cid, []) if p[0] != today] + [[today, x['subs'], x.get('views')]]
            ch_hist[cid] = h[-60:]
    json.dump(ch_hist, open(chp, 'w'))
    for c in channels:
        c['subs_per_day_life'] = round(c['subs'] / c['age_days']) if c.get('subs') and c.get('age_days') else None
        h = [p for p in ch_hist.get(c['channel_id'], []) if p[0] < today and p[0] >= (NOW.date() - datetime.timedelta(days=14)).isoformat()]
        if h and c.get('subs'):
            d0 = (NOW.date() - datetime.date.fromisoformat(h[0][0])).days
            c['subs_per_day_recent'] = round((c['subs'] - h[0][1]) / d0); c['growth_days'] = d0
        else:
            c['subs_per_day_recent'] = None; c['growth_days'] = None
    # geçmiş + değişim
    hp = os.path.join(D, 'history.json')
    hist = json.load(open(hp)) if os.path.exists(hp) else []
    today = NOW.date().isoformat()
    prevd = max([h['date'] for h in hist if h['date'] != today], default=None)
    prev = {h['niche']: h for h in hist if h['date'] == prevd}
    for n in niches:
        p = prev.get(n['niche'])
        n['score_change'] = n['score'] - p['score'] if p else None
        n['hit_channels_change'] = n['hit_channels'] - p['hit_channels'] if p else None
    hist = [h for h in hist if h['date'] != today] + [{'date': today, 'niche': n['niche'], 'lang': n['lang'], 'category': n['category'], 'score': n['score'], 'action_score': n['action_score'],
            'hit_channels': n['hit_channels'], 'young_channels': n['young_channels'], 'week_channels': n['week_channels']} for n in niches]
    json.dump(hist, open(hp, 'w'))
    kw = sorted(({'phrase': p, 'channels': nch, 'views': vw, 'category': cat, 'scanned_as_niche': p in {q for _, q in disc}}
                 for p, nch, vw, cat in cands), key=lambda r: (-r['channels'], -r['views']))[:80]
    vids = sorted((v for v in videos.values()), key=lambda r: -(r['outlier'] or 0))[:600]
    meta = [{'label': 'panel_scan.py', 'value': open(os.path.abspath(__file__)).read(), 'type': 'code', 'lang': 'python'},
            {'label': 'Input', 'value': 'seeds_general.txt (' + str(len(seeds)) + ' niş, İngilizce) + seeds_lang.tsv (' + str(len(lang_of)) + ' sorgu, 8 dil) + keşif: ' + '; '.join(q for _, q in disc)},
            {'label': 'Scanned', 'value': NOW.strftime('%Y-%m-%d %H:%M UTC')},
            {'label': 'Failed searches', 'value': ', '.join(failed) or 'none'}]
    for name, rows in (('niches', sorted(niches, key=lambda r: -r['score'])), ('videos', vids), ('keywords', kw),
                       ('history', hist), ('channels', channels), ('examples', examples), ('models', models)):
        json.dump({'rows': rows, 'meta': meta}, open(os.path.join(OUT, name + '.json'), 'w'), ensure_ascii=False)
    print(f'bitti: {len(niches)} niş ({len(failed)} başarısız), {len(vids)} video, {len(channels)} yeni kanal, {round(time.time()-t0)} s', file=sys.stderr)

if __name__ == '__main__':
    main()
