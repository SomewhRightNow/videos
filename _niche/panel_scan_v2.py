#!/usr/bin/env python3
"""NİŞ RADARI v2 (anahtarsız; yt-dlp arama + kanal About sayfaları). Kullanıcı 13.12:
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

def run_searches(queries):
    jobs = [(q, k) for q in queries for k in SP]
    res = collections.defaultdict(dict)
    with cf.ThreadPoolExecutor(8) as ex:
        for (q, k), r in zip(jobs, ex.map(lambda j: search(j[0], *SP[j[1]]), jobs)):
            res[q][k] = r
    return res

def fill_channels(res, cache):
    need = set()
    for v in res.values():
        for k in ('M', 'A'):
            for e in v.get(k) or []:
                if e.get('channel_id') and (k == 'A' or (e.get('view_count') or 0) >= 50000): need.add(e['channel_id'])
    todo = [c for c in need if not cache.get(c, {}).get('ok')]
    with cf.ThreadPoolExecutor(12) as ex:
        for c, info in zip(todo, ex.map(chan, todo)):
            cache[c] = info
    return len(need), sum(1 for c in need if cache.get(c, {}).get('ok'))

def niche_row(q, cat, src, v, cache):
    M, Y, A, W = (v.get(k) for k in 'MYAW')
    if M is None or A is None or W is None: return None, [], []
    ids_y = {e['id'] for e in (Y or [])}
    hits = [e for e in M if (e.get('view_count') or 0) >= HIT]
    hit_ch = collections.Counter(e.get('channel_id') for e in hits if e.get('channel_id'))
    known = [c for c in hit_ch if cache.get(c, {}).get('ok')]
    young_ch = [c for c in known if (age(cache[c]) or 99999) < YOUNG_DAYS]
    small_ch = [c for c in known if cache[c].get('subs') is not None and cache[c]['subs'] < SMALL_SUBS]
    top_share = round(max(hit_ch.values()) / len(hits), 2) if hits else 0
    newness = round(sum(1 for e in A if e['id'] in ids_y) / len(A), 2) if A else 0
    a_ch = {e.get('channel_id') for e in A if e.get('channel_id')}
    big = [c for c in a_ch if cache.get(c, {}).get('ok') and (cache[c].get('subs') or 0) >= 1000000 and (age(cache[c]) or 0) >= 5 * 365]
    big_share = round(len(big) / max(len(a_ch), 1), 2)
    w_ch = len({e.get('channel_id') for e in W if e.get('channel_id')})
    week_ok = len(W) >= 10 and w_ch > 0  # haftalık arama güvenilir mi
    w_views = [e.get('view_count') or 0 for e in W]
    w_med = int(statistics.median(w_views)) if w_views else 0
    m_med = int(statistics.median([e.get('view_count') or 0 for e in M])) if M else 0
    shorts = sum(1 for e in hits if (e.get('duration') or 999) <= 180)
    nh = len(hit_ch)
    young_sh = round(len(young_ch) / nh, 2) if nh else 0
    small_sh = round(len(small_ch) / nh, 2) if nh else 0
    demand = min(nh / 10, 1)
    low_comp = round(1 - min(w_ch / 50, 1), 2) if week_ok else 0.3  # bilinmiyorsa rekabet az sayılmaz
    underserved = min(w_med / 20000, 1) if week_ok else 0
    score = round(100 * (0.25 * young_sh + 0.20 * newness + 0.20 * (low_comp * 0.6 + (1 - big_share) * 0.4) + 0.20 * demand + 0.15 * underserved))
    coverage = round(len(known) / max(nh, 1), 2) if nh else 1
    conf = 'yüksek' if nh >= 6 and coverage >= 0.9 else 'orta' if nh >= 3 and coverage >= 0.7 else 'düşük'
    if not week_ok: conf = 'düşük'
    if week_ok and nh >= 3 and young_sh >= 0.35 and w_ch <= 38 and big_share <= 0.3 and top_share <= 0.5: label = 'FIRSAT: AZ KANAL, PATLIYOR'
    elif nh >= 3 and (young_sh >= 0.4 or newness >= 0.4): label = 'YENİ KANALLAR GİRİYOR'
    elif newness < 0.2 and young_sh < 0.25 and (w_ch > 35 or big_share > 0.4): label = 'KALABALIK / ESKİ'
    elif nh < 2: label = 'TALEP ZAYIF'
    else: label = 'NORMAL'
    best = max(M, key=lambda e: e.get('view_count') or 0) if M else {}
    row = {'niche': q, 'category': cat, 'source': src, 'score': score, 'label': label, 'confidence': conf,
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
        ex.append({'key': q + ' #' + str(i + 1), 'niche': q, 'rank': i + 1, 'title': e.get('title') or '',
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
                     'niche': q, 'category': cat})
    return row, vids, ex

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
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    res = run_searches([q for _, q in seeds])
    n1, k1 = fill_channels(res, cache)
    print(f'tur1 {len(seeds)} niş, kanal {k1}/{n1}, {round(time.time()-t0)} s', file=sys.stderr)
    # keşif: genç/küçük kanalların 100K+ başlıklarında >=3 farklı kanalda geçen yeni ifadeler
    ph = collections.defaultdict(lambda: [set(), 0, collections.Counter()])
    seedtxt = ' '.join(q for _, q in seeds)
    for q, v in res.items():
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
        res2 = run_searches([q for _, q in disc])
        for c, q in disc: cat_of[q] = c; src_of[q] = 'keşif'
        res.update(res2)
        n2, k2 = fill_channels(res2, cache)
        print(f'tur2 keşif {len(disc)} niş, kanal {k2}/{n2}, {round(time.time()-t0)} s', file=sys.stderr)
    json.dump(cache, open(CACHE, 'w'))
    niches, videos, failed, examples = [], {}, [], []
    for q, v in res.items():
        row, vids, ex = niche_row(q, cat_of[q], src_of[q], v, cache)
        if row is None: failed.append(q); continue
        niches.append(row); examples.extend(ex)
        for vd in vids: videos.setdefault(vd['url'], vd)
    # yeni kanallar: 18 aydan genç, bu ay 100K+ videosu olan kanallar
    chans = collections.defaultdict(lambda: {'hit_videos': 0, 'month_views': 0, 'niches': set()})
    for vd in videos.values():
        if vd['channel_age_days'] is not None and vd['channel_age_days'] < YOUNG_DAYS and vd['views'] >= HIT:
            c = chans[vd['channel_id']]; c['hit_videos'] += 1; c['month_views'] += vd['views']; c['niches'].add(vd['niche'])
            c.update({'channel': vd['channel'], 'subs': vd['subs'], 'joined': vd['channel_joined'], 'age_days': vd['channel_age_days'],
                      'videos': vd['channel_videos'], 'url': 'https://www.youtube.com/channel/' + vd['channel_id'], 'category': vd['category']})
    channels = sorted(({**{k: v for k, v in c.items() if k != 'niches'}, 'niches': ', '.join(sorted(c['niches']))} for c in chans.values()),
                      key=lambda r: -r['month_views'])[:150]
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
    hist = [h for h in hist if h['date'] != today] + [{'date': today, 'niche': n['niche'], 'category': n['category'], 'score': n['score'],
            'hit_channels': n['hit_channels'], 'young_channels': n['young_channels'], 'week_channels': n['week_channels']} for n in niches]
    json.dump(hist, open(hp, 'w'))
    kw = sorted(({'phrase': p, 'channels': nch, 'views': vw, 'category': cat, 'scanned_as_niche': p in {q for _, q in disc}}
                 for p, nch, vw, cat in cands), key=lambda r: (-r['channels'], -r['views']))[:80]
    vids = sorted((v for v in videos.values()), key=lambda r: -(r['outlier'] or 0))[:400]
    meta = [{'label': 'panel_scan.py', 'value': open(os.path.abspath(__file__)).read(), 'type': 'code', 'lang': 'python'},
            {'label': 'Input', 'value': 'seeds_general.txt (' + str(len(seeds)) + ' niş) + keşif: ' + '; '.join(q for _, q in disc)},
            {'label': 'Scanned', 'value': NOW.strftime('%Y-%m-%d %H:%M UTC')},
            {'label': 'Failed searches', 'value': ', '.join(failed) or 'none'}]
    for name, rows in (('niches', sorted(niches, key=lambda r: -r['score'])), ('videos', vids), ('keywords', kw),
                       ('history', hist), ('channels', channels), ('examples', examples)):
        json.dump({'rows': rows, 'meta': meta}, open(os.path.join(OUT, name + '.json'), 'w'), ensure_ascii=False)
    print(f'bitti: {len(niches)} niş ({len(failed)} başarısız), {len(vids)} video, {len(channels)} yeni kanal, {round(time.time()-t0)} s', file=sys.stderr)

if __name__ == '__main__':
    main()
