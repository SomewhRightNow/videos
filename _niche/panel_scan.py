#!/usr/bin/env python3
"""NİŞ PANELİ taraması (anahtarsız; yt-dlp arama + kanal /about sayfası).
Kullanıcı 13.12: futbolla sınırlı değil, genel; amaç YENİ kanal / YENİ niş patlamasını görmek.
Çıktı: _niche/panel/{niches,videos,keywords,history}.json  ({rows, meta} biçiminde)
Ölçüler (niş başına, bu ayın en çok izlenenleri):
  hits      = 100K+ izlenmeli video sayısı (bu ay)
  small     = bu hit'lerden <100K aboneli kanallardan gelenler
  young     = bu hit'lerden 18 aydan genç kanallardan gelenler
  newness   = tüm zamanların en çok izlenen 20 videosundan kaçı BU YIL yüklenmiş (0-1). Yüksek = niş yeni doğmuş.
  score     = 100*(0.35*newness + 0.25*young/hits + 0.20*small/hits + 0.20*min(hits/12,1))
"""
import json, os, re, subprocess, sys, time, datetime, collections, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'panel'); os.makedirs(OUT, exist_ok=True)
CACHE = os.path.join(D, 'chan_cache.json')
MONTH, YEAR, ALL = 'CAMSBAgEEAE', 'CAMSBAgFEAE', 'CAMSAhAB'
NOW = datetime.datetime.now(datetime.timezone.utc)

def search(q, sp, n):
    url = 'https://www.youtube.com/results?search_query=' + q.replace(' ', '+') + '&sp=' + sp
    for _ in range(2):
        try:
            r = subprocess.run(['yt-dlp', '--no-warnings', '--flat-playlist', '-J', '-I', f'1:{n}', url],
                               capture_output=True, text=True, timeout=90)
            d = json.loads(r.stdout)
            return [e for e in d.get('entries') or [] if e.get('id')]
        except Exception:
            time.sleep(2)
    return []

def num(t):
    t = (t or '').replace(',', '').strip()
    m = re.match(r'([\d.]+)\s*([KMB]?)', t)
    if not m: return None
    return int(float(m.group(1)) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m.group(2)])

def chan(cid):
    try:
        r = subprocess.run(['curl', '-s', '-m', '25', '-H', 'Accept-Language: en-US,en;q=0.9',
                            f'https://www.youtube.com/channel/{cid}/about'], capture_output=True, text=True, timeout=40)
        s = r.stdout
        i = s.find('"aboutChannelViewModel":{'); s2 = s[i:i + 80000] if i >= 0 else ''
        g = lambda k: (re.search(r'"' + k + r'":"([^"]+)"', s2) or [None, None])[1]
        j = re.search(r'"joinedDateText":\{"content":"Joined ([A-Za-z]+ \d+, \d{4})', s2)
        joined = datetime.datetime.strptime(j.group(1), '%b %d, %Y').date().isoformat() if j else None
        return {'subs': num((g('subscriberCountText') or '').replace(' subscribers', '').replace(' subscriber', '')),
                'videos': num((g('videoCountText') or '').split(' ')[0]),
                'views': num((g('viewCountText') or '').split(' ')[0]),
                'country': g('country'), 'joined': joined}
    except Exception:
        return {}

def main():
    seeds = []
    for ln in open(os.path.join(D, 'seeds_general.txt')):
        ln = ln.strip()
        if ln and not ln.startswith('#') and '|' in ln:
            c, q = [x.strip() for x in ln.split('|', 1)]; seeds.append((c, q))
    jobs = [(c, q, k, sp, n) for c, q in seeds for k, sp, n in (('m', MONTH, 30), ('y', YEAR, 25), ('a', ALL, 20))]
    res = collections.defaultdict(dict)
    t0 = time.time()
    with cf.ThreadPoolExecutor(8) as ex:
        for (c, q, k, sp, n), r in zip(jobs, ex.map(lambda j: search(j[1], j[3], j[4]), jobs)):
            res[(c, q)][k] = r
    print('search', round(time.time() - t0), 's', file=sys.stderr)
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    need = set()
    for v in res.values():
        for e in v.get('m', []):
            if (e.get('view_count') or 0) >= 50000 and e.get('channel_id'): need.add(e['channel_id'])
    todo = [c for c in need if c not in cache or not cache[c].get('joined')]
    with cf.ThreadPoolExecutor(12) as ex:
        for c, info in zip(todo, ex.map(chan, todo)):
            if info: cache[c] = info
    json.dump(cache, open(CACHE, 'w'))
    print('channels', len(todo), round(time.time() - t0), 's', file=sys.stderr)

    def age_days(j):
        return (NOW.date() - datetime.date.fromisoformat(j)).days if j else None
    niches, videos = [], {}
    for (c, q), v in res.items():
        m = v.get('m', []); ids_y = {e['id'] for e in v.get('y', [])}; a = v.get('a', [])
        hits = small = young = 0; outl = []; topv = 0; ex_title = ex_url = ''
        for e in m:
            vc = e.get('view_count') or 0; ch = cache.get(e.get('channel_id') or '', {})
            subs = ch.get('subs'); ag = age_days(ch.get('joined'))
            if vc > topv: topv, ex_title, ex_url = vc, e.get('title') or '', 'https://www.youtube.com/watch?v=' + e['id']
            if vc >= 100000:
                hits += 1
                if subs is not None and subs < 100000: small += 1
                if ag is not None and ag < 548: young += 1
            if vc >= 50000:
                o = round(vc / max(subs, 1000), 1) if subs else None
                if o is not None: outl.append(o)
                prev = videos.get(e['id'])
                if not prev:
                    dur = e.get('duration') or 0
                    videos[e['id']] = {'title': e.get('title') or '', 'url': 'https://www.youtube.com/watch?v=' + e['id'],
                        'views': vc, 'channel': e.get('channel') or e.get('uploader') or '', 'subs': subs,
                        'channel_joined': ch.get('joined'), 'channel_age_days': ag, 'channel_videos': ch.get('videos'),
                        'outlier': o, 'format': 'Shorts' if dur and dur <= 180 else 'Long', 'minutes': round(dur / 60, 1) if dur else None,
                        'niche': q, 'category': c}
        newness = round(sum(1 for e in a if e['id'] in ids_y) / max(len(a), 1), 2) if a else 0
        sh = (lambda x: x / hits if hits else 0)
        score = round(100 * (0.35 * newness + 0.25 * sh(young) + 0.20 * sh(small) + 0.20 * min(hits / 12, 1)))
        label = ('YENİ PATLIYOR' if score >= 55 and young >= 2 else 'YÜKSELİYOR' if score >= 40 else
                 'DOYGUN / ESKİ' if newness < 0.25 and sh(small) < 0.35 else 'NORMAL')
        outl.sort()
        niches.append({'niche': q, 'category': c, 'score': score, 'label': label, 'hits': hits,
            'small_hits': small, 'young_hits': young, 'newness': newness,
            'young_share': round(sh(young), 2), 'small_share': round(sh(small), 2),
            'scanned': NOW.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'median_outlier': outl[len(outl) // 2] if outl else 0, 'top_views': topv,
            'example_title': ex_title, 'example_url': ex_url})
    # history + trend
    hp = os.path.join(D, 'history.json')
    hist = json.load(open(hp)) if os.path.exists(hp) else []
    prev = {}
    if hist:
        last = max(h['date'] for h in hist)
        prev = {h['niche']: h for h in hist if h['date'] == last}
    today = NOW.date().isoformat()
    for n in niches:
        p = prev.get(n['niche']); n['hits_change'] = (n['hits'] - p['hits']) if p and p['date'] != today else None
        n['score_change'] = (n['score'] - p['score']) if p and p['date'] != today else None
    hist = [h for h in hist if h['date'] != today] + [{'date': today, 'niche': n['niche'], 'category': n['category'],
            'score': n['score'], 'hits': n['hits'], 'young_hits': n['young_hits']} for n in niches]
    json.dump(hist, open(hp, 'w'))
    # emerging words: titles of young/small-channel outliers
    stop = set('the a an of to in and is for on with you your this that it was are how why what when who i my me we our be at by from as or vs not all new no'.split())
    seedw = set(w for _, q in seeds for w in q.lower().split()) | {'video', 'videos', 'shorts', 'short', 'viral', 'trending', 'full', 'part', 'episode', 'live', 'now', 'hour', 'hours', 'minutes', 'day', 'days', 'years', 'year', 'one', 'like', 'just', 'get', 'got', 'can', 'will', 'his', 'her', 'they', 'them', 'out', 'into', 'about', 'after', 'over', 'most', 'every', 'only', 'than', 'then', 'there', 'their', 'has', 'have', 'had', 'did', 'does', 'top', 'best', 'world', 'him', 'she', 'he', 'but', 'ago', 'were', 'make', 'made', 'old', 'without', 'until', 'nobody', 'never', 'ever', 'why', 'why', 'here', 'way', 'back', 'still', 'even', 'when', 'who', 'what', 'these', 'those', 'him', 'its', 'off', 'down', 'too', 'very', 'more', 'much', 'many', 'some', 'any', 'first', 'last', 'next', 'thing', 'things', 'know', 'need', 'want', 'look', 'see', 'watch', 'went', 'goes', 'going', 'came', 'come', 'took', 'take', 'gave', 'give', 'man', 'men', 'people', 'hindi', 'english', 'urdu', 'tamil'}
    stop |= seedw
    kw = collections.defaultdict(lambda: [0, 0, set(), set()])
    for vd in videos.values():
        if (vd['channel_age_days'] or 9999) < 548 or (vd['subs'] or 10**9) < 100000:
            ws = [w for w in re.findall(r"[a-z][a-z']{2,}", vd['title'].lower()) if w not in stop and not w.startswith('#')]
            for w in set(ws + [' '.join(p) for p in zip(ws, ws[1:])]):
                kw[w][0] += 1; kw[w][1] += vd['views']; kw[w][2].add(vd['category']); kw[w][3].add(vd['channel'])
    keywords = sorted(({'keyword': k, 'videos': c, 'channels': len(ch), 'views': v, 'categories': ', '.join(sorted(s))}
                       for k, (c, v, s, ch) in kw.items() if len(ch) >= 3), key=lambda r: -r['views'])[:60]
    vids = sorted(videos.values(), key=lambda r: -(r['outlier'] or 0))[:300]
    meta = [{'label': 'panel_scan.py', 'value': open(os.path.abspath(__file__)).read(), 'type': 'code', 'lang': 'python'},
            {'label': 'Input', 'value': 'seeds_general.txt: ' + '; '.join(q for _, q in seeds)},
            {'label': 'Scanned', 'value': NOW.strftime('%Y-%m-%d %H:%M UTC')},
            {'label': 'Method', 'value': 'YouTube search (sort by views; this month / this year / all time) via yt-dlp, channel About pages. No API key.'},
            {'label': 'Queries', 'value': str(len(seeds))}]
    for name, rows in (('niches', sorted(niches, key=lambda r: -r['score'])), ('videos', vids), ('keywords', keywords), ('history', hist)):
        json.dump({'rows': rows, 'meta': meta}, open(os.path.join(OUT, name + '.json'), 'w'), ensure_ascii=False)
    print('done', len(niches), len(vids), len(keywords), round(time.time() - t0), 's', file=sys.stderr)

if __name__ == '__main__':
    main()
