#!/usr/bin/env python3
"""GECE TARAMASI (kullanıcı 28.12: 'gecelik rutin niş taramasını yap, az aboneli + patlayan videoları tespit et, bizi uyar').
python3 gece.py ara    -> 19 dil, BU HAFTA + izlenme sırası (patlayan.py sorgularının verimli olanları + futbol); ham: /dev/shm/gece/ham.jsonl (kaldığı yerden sürer)
python3 gece.py kanal  -> 80B+ videoların kanalları; <=100B abone, izlenme/abone >= 5; bu kanalların + dün izlenenlerin son videoları
python3 gece.py rapor  -> yeni patlayanlar (günlük hız), dünden bugüne artış; gece/<tarih>.json + gece/son.json.gz (yarının karşılaştırması)
Çalışan sonraki adım İngilizce boşluğu: python3 gece.py bosluk "sorgu 1|sorgu 2"  (tüm zamanlar, izlenme sırası, İngilizce)
YouTube 403/bot uyarısı verirse zorlamaz: art arda 12 başarısızlıkta durur."""
import json, os, sys, time, gzip, glob, datetime, collections, statistics as st, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import panel_scan as P, patlayan as X
T = '/dev/shm/gece'; G = f'{D}/gece'; os.makedirs(T, exist_ok=True); os.makedirs(G, exist_ok=True); RAW = f'{T}/ham.jsonl'
WEEK = 'CAMSBAgDEAE'; W = 5
SEC = 'nasılyapılır neden nasılyaşar vucut antik uzay sirket derindeniz hayvan felaket megaproje'.split(); SEC2 = 'neden2 icinde yasam okyanus tarih'.split()
F = {'en': 'football story|footballer explained|why football', 'es': 'historia fútbol|por qué futbolista|jugador que', 'pt': 'história futebol|por que jogador|jogador que', 'tr': 'futbol hikaye|futbolcu neden|futbol belgesel',
     'fr': 'histoire football|pourquoi footballeur', 'it': 'storia calcio|perché calciatore', 'de': 'fußball geschichte|warum fußballer', 'ar': 'قصة لاعب|لماذا كرة القدم', 'id': 'kisah pemain bola|kenapa sepak bola', 'ru': 'история футболист|почему футбол', 'ja': 'サッカー なぜ|サッカー 解説', 'ko': '축구 이유|축구 선수 이야기'}
def isler():
    J = []
    for l, s in X.Q.items(): J += [(l, c, q) for c, q in zip(X.C, s.split('|')) if c in SEC]
    for l, s in X.Q2.items(): J += [(l, c, q) for c, q in zip(X.C2, s.split('|')) if c in SEC2]
    for l, s in F.items(): J += [(l, 'futbol', q) for q in s.split('|')]
    return J
def ara():
    done = {(r['l'], r['q']) for r in map(json.loads, open(RAW))} if os.path.exists(RAW) else set()
    jobs = [j for j in isler() if (j[0], j[2]) not in done]; t0 = time.time(); n = bad = seri = 0
    with cf.ThreadPoolExecutor(W) as ex, open(RAW, 'a') as f:
        fu = {ex.submit(P.search, q, WEEK, 40): (l, c, q) for l, c, q in jobs}
        for x in cf.as_completed(fu):
            if x.cancelled(): continue
            l, c, q = fu[x]; r = x.result(); n += 1
            if not r or P.unread(r):
                bad += 1; seri += 1
                if seri >= 12: print('DURDU: art arda 12 başarısız', flush=True); [y.cancel() for y in fu]
                continue
            seri = 0
            f.write(json.dumps({'l': l, 'c': c, 'q': q, 'e': [{k: e.get(k) for k in ('id', 'title', 'view_count', 'channel', 'channel_id', 'duration', 'url')} for e in r]}, ensure_ascii=False) + '\n'); f.flush()
            if n % 50 == 0: print(n, '/', len(jobs), 'başarısız', bad, round(time.time() - t0), 'sn', flush=True)
    print('ARAMA BİTTİ', n, '/', len(jobs), 'başarısız', bad, round(time.time() - t0), 'sn', flush=True)
def onceki():  # bir önceki gecenin son video listeleri + tarihi
    p = f'{G}/son.json.gz'
    if os.path.exists(p): d = json.load(gzip.open(p, 'rt')); return d['zaman'], d['liste'], d['kanal']
    L = json.load(gzip.open(f'{D}/arb/liste.json.gz', 'rt')); K = json.load(gzip.open(f'{D}/arb/kanal.json.gz', 'rt')); return 1798398240, L, K
def kanal(minv=80000, maxs=100000, ratio=5):
    V = {}
    for r in map(json.loads, open(RAW)):
        for e in r['e']:
            if (e.get('view_count') or 0) >= minv and e.get('channel_id'): V.setdefault(e['id'], {**e, 'l': r['l'], 'c': r['c']})
    _, PL, PK = onceki(); t0 = time.time(); cp = f'{T}/kanal.json'; K = json.load(open(cp)) if os.path.exists(cp) else {}
    need = {e['channel_id'] for e in V.values()}
    big = {c for c in need if (PK.get(c) or {}).get('ok') and (PK[c].get('subs') or 0) > 3 * maxs}  # dün çok büyüktü -> yeniden okuma
    todo = [c for c in need - big if not K.get(c, {}).get('ok')]; print('video', len(V), 'kanal', len(need), 'büyük', len(big), 'okunacak', len(todo), flush=True)
    with cf.ThreadPoolExecutor(10) as ex:
        for c, i in zip(todo, ex.map(P.chan, todo)): K[c] = i
    for c in big: K[c] = PK[c]
    json.dump(K, open(cp, 'w')); print('okunamayan', sum(1 for c in need if not K.get(c, {}).get('ok')), round(time.time() - t0), 'sn', flush=True)
    S = collections.defaultdict(list)
    for e in V.values():
        c = K[e['channel_id']]
        if c.get('ok') and (c.get('subs') or 0) <= maxs and e['view_count'] / max(c.get('subs') or 1, 100) >= ratio: S[e['channel_id']].append(e)
    now = time.time(); iz = {c: max([x['v'] for x in v if (x.get('ts') or 0) > now - 21 * 86400] or [0]) for c, v in PL.items()}
    iz = [c for c, v in sorted(iz.items(), key=lambda t: -t[1]) if v >= 150000 and c not in S][:110]
    json.dump(S, open(f'{T}/secim.json', 'w'), ensure_ascii=False); lp = f'{T}/liste.json'; L = json.load(open(lp)) if os.path.exists(lp) else {}
    todo = [c for c in list(S) + iz if not L.get(c)]; print('bu gece patlayan küçük kanal', len(S), '+ dünden izlenen', len(iz), flush=True)
    with cf.ThreadPoolExecutor(W) as ex:
        for k, (c, x) in enumerate(zip(todo, ex.map(X.liste, todo))):
            L[c] = x
            if k % 60 == 59: print('liste', k + 1, '/', len(todo), round(time.time() - t0), 'sn', flush=True)
    json.dump(L, open(lp, 'w'), ensure_ascii=False); print('KANAL BİTTİ boş liste', sum(1 for c in todo if not L[c]), round(time.time() - t0), 'sn', flush=True)
def rapor():
    z0, PL, PK = onceki(); L = json.load(open(f'{T}/liste.json')); K = {**PK, **json.load(open(f'{T}/kanal.json'))}; S = json.load(open(f'{T}/secim.json'))
    now = os.path.getmtime(f'{T}/liste.json'); dt = max((now - z0) / 86400, .2); old = {x['id']: x['v'] for v in PL.values() for x in v}
    ad = {e['channel_id']: (e['channel'], e['l'], e['c']) for r in map(json.loads, open(RAW)) for e in [{**e, 'l': r['l'], 'c': r['c']} for e in r['e']] if e.get('channel_id')}
    sv = {e['id']: e for es in S.values() for e in es}; R = []
    for c, vs in L.items():
        k = K.get(c) or {}; m = [x['v'] for x in vs]
        for x in vs + [{'id': e['id'], 't': e['title'], 'v': e['view_count'], 'ts': None, 'd': e['duration'], 's': False} for e in S.get(c, []) if e['id'] not in {y['id'] for y in vs}]:
            if x['v'] < 50000: continue
            yas = (now - x['ts']) / 86400 if x.get('ts') else None; a = (x['v'] - old[x['id']]) / dt if x['id'] in old else None
            if (yas is None or yas > 21) and x['id'] not in sv: continue
            n, l, cc = ad.get(c, ('', '', '')); subs = k.get('subs') or 0
            R.append({'id': x['id'], 't': x['t'], 'v': x['v'], 'gun': round(yas, 1) if yas is not None else None, 'hiz': round(x['v'] / max(yas, 1)) if yas is not None else None, 'art24': round(a) if a is not None else None,
                      'kanal': n, 'cid': c, 'subs': subs, 'oran': round(x['v'] / max(subs, 100), 1), 'kyas': P.age(k) if k.get('joined') else None, 'l': l, 'c': cc, 'd': x.get('d'), 'short': bool(x.get('s')), 'med': int(st.median(m)) if m else None, 'h100': sum(v >= 100000 for v in m), 'n': len(m), 'yeni': c not in PL})
    R.sort(key=lambda r: -(r['art24'] if r['art24'] is not None else r['hiz'] or 0)); g = datetime.datetime.fromtimestamp(now, datetime.timezone(datetime.timedelta(hours=3))).strftime('%Y-%m-%d')
    json.dump({'zaman': now, 'gun_farki': dt, 'satir': R}, open(f'{T}/rapor.json', 'w'), ensure_ascii=False, indent=0); json.dump([r for r in R][:250], open(f'{G}/{g}.json', 'w'), ensure_ascii=False, indent=0)
    json.dump({'zaman': now, 'liste': {**{c: v for c, v in PL.items() if c not in L and any((x.get('ts') or 0) > now - 21 * 86400 for x in v)}, **{c: v for c, v in L.items() if v}}, 'kanal': K}, gzip.open(f'{T}/son_yeni.json.gz', 'wt'), ensure_ascii=False)
    print('RAPOR', len(R), 'video; dünden beri', round(dt, 2), 'gün ->', f'{G}/{g}.json', '| onaylayınca: cp', f'{T}/son_yeni.json.gz {G}/son.json.gz')
def bosluk(s):
    for q in s.split('|'):
        r = P.search(q, 'CAMSAhAB', 8) or []; print('\n##', q); [print(e['id'], e.get('view_count'), e.get('channel'), e.get('duration'), (e['title'] or '')[:90]) for e in r[:6]]
if __name__ == '__main__': {'ara': ara, 'kanal': kanal, 'rapor': rapor, 'bosluk': lambda: bosluk(sys.argv[2])}[sys.argv[1]]()
