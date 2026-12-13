#!/usr/bin/env python3
"""NICHE RADAR (free 'outlier' finder, replaces paid tools like 1of10 / Nexlev / vidIQ).
YouTube Data API v3, free quota 10,000 units/day (search=100, videos/channels=1 per 50 ids) -> ~80 queries/day.
Key: network secret on host www.googleapis.com (header X-Goog-Api-Key, injected by the proxy) or env YT_API_KEY.
Signals per video: views/day, OUTLIER = views / channel subscribers, NEW CHANNEL (< 180 days old) blowing up.
Niche score per query = how many small/new channels got big views recently (= demand > supply, copyable format).
Usage: python3 radar.py [--days 30] [--short|--long|--any] [--queries file.txt | q1 q2 ...]  -> _niche/out/<date>/report.md + videos.csv
"""
import argparse, csv, datetime as dt, json, os, statistics, sys, urllib.parse, urllib.request
API = 'https://www.googleapis.com/youtube/v3/'
KEY = os.environ.get('YT_API_KEY', '')
used = 0
def get(ep, **p):
    global used
    used += 100 if ep == 'search' else 1
    if KEY: p['key'] = KEY
    req = urllib.request.Request(API + ep + '?' + urllib.parse.urlencode(p), headers={'X-Goog-Api-Key': KEY or 'proxy-injects'})
    with urllib.request.urlopen(req, timeout=30) as r: return json.load(r)
def iso_dur(s):
    import re; m = re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s or ''); d, h, mi, se = (int(x or 0) for x in m.groups()) if m else (0,) * 4
    return d * 86400 + h * 3600 + mi * 60 + se
def chunks(a, n=50):
    for i in range(0, len(a), n): yield a[i:i + n]
def run(queries, days, kind, region):
    now = dt.datetime.now(dt.timezone.utc); after = (now - dt.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ')
    vids = {}
    for q in queries:
        p = dict(part='snippet', q=q, type='video', order='viewCount', publishedAfter=after, maxResults=50, relevanceLanguage='en')
        if region: p['regionCode'] = region
        if kind == 'short': p['videoDuration'] = 'short'
        if kind == 'long': p['videoDuration'] = 'medium'
        try: r = get('search', **p)
        except Exception as e: print('search fail', q, e, file=sys.stderr); continue
        for it in r.get('items', []): vids.setdefault(it['id']['videoId'], {'q': q})
    ids = list(vids)
    for c in chunks(ids):
        for it in get('videos', part='snippet,statistics,contentDetails', id=','.join(c)).get('items', []):
            s, st = it['snippet'], it.get('statistics', {})
            vids[it['id']].update(title=s['title'], ch=s['channelId'], chname=s['channelTitle'], pub=s['publishedAt'],
                                  views=int(st.get('viewCount', 0)), likes=int(st.get('likeCount', 0)), comments=int(st.get('commentCount', 0)), dur=iso_dur(it['contentDetails'].get('duration')))
    chs = {}
    for c in chunks(sorted({v['ch'] for v in vids.values() if 'ch' in v})):
        for it in get('channels', part='snippet,statistics', id=','.join(c)).get('items', []):
            st = it.get('statistics', {})
            chs[it['id']] = dict(subs=int(st.get('subscriberCount', 0) or 0), vcount=int(st.get('videoCount', 0) or 0), created=it['snippet']['publishedAt'])
    rows = []
    for vid, v in vids.items():
        if 'ch' not in v: continue
        c = chs.get(v['ch'], {}); age = max((now - dt.datetime.fromisoformat(v['pub'].replace('Z', '+00:00'))).total_seconds() / 86400, 0.5)
        cage = (now - dt.datetime.fromisoformat(c.get('created', v['pub']).replace('Z', '+00:00'))).days
        rows.append(dict(q=v['q'], id=vid, url=f'https://youtu.be/{vid}', title=v['title'], channel=v['chname'], subs=c.get('subs', 0), ch_videos=c.get('vcount', 0), ch_age_days=cage,
                         views=v['views'], views_per_day=round(v['views'] / age), outlier=round(v['views'] / max(c.get('subs', 0), 1000), 1),
                         eng=round((v['likes'] + v['comments']) / max(v['views'], 1) * 100, 2), dur_s=v['dur'], days=round(age, 1)))
    return rows
def report(rows, out, days):
    os.makedirs(out, exist_ok=True)
    with open(f'{out}/videos.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ['q']); w.writeheader(); w.writerows(rows)
    by = {}
    for r in rows: by.setdefault(r['q'], []).append(r)
    L = [f'# NICHE RADAR · last {days} days · {dt.date.today()}', '', 'Score = videos from SMALL (<100K subs) or NEW (<180 days) channels with 100K+ views. High score = demand bigger than supply.', '',
         '| niche (query) | score | top views | median views | small-channel hits | new-channel hits |', '|---|---|---|---|---|---|']
    agg = []
    for q, rs in by.items():
        small = [r for r in rs if r['subs'] < 100_000 and r['views'] >= 100_000]; new = [r for r in rs if r['ch_age_days'] < 180 and r['views'] >= 100_000]
        agg.append((len(small) + 2 * len(new), q, max(r['views'] for r in rs), int(statistics.median(r['views'] for r in rs)), len(small), len(new)))
    for s, q, top, med, sm, nw in sorted(agg, reverse=True): L.append(f'| {q} | {s} | {top:,} | {med:,} | {sm} | {nw} |')
    L += ['', '## Top outliers (views ÷ subscribers)', '', '| x | views | subs | ch age (d) | title | channel |', '|---|---|---|---|---|---|']
    for r in sorted(rows, key=lambda r: -r['outlier'])[:40]:
        L.append(f"| {r['outlier']} | {r['views']:,} | {r['subs']:,} | {r['ch_age_days']} | [{r['title'][:70].replace('|', '/')}]({r['url']}) | {r['channel'][:30]} |")
    L += ['', f'API units used: ~{used}']
    open(f'{out}/report.md', 'w').write('\n'.join(L)); print('\n'.join(L[:60]))
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('q', nargs='*'); ap.add_argument('--queries'); ap.add_argument('--days', type=int, default=30)
    ap.add_argument('--short', action='store_true'); ap.add_argument('--long', action='store_true'); ap.add_argument('--region', default='')
    a = ap.parse_args(); qs = a.q or [l.strip() for l in open(a.queries or os.path.join(os.path.dirname(__file__), 'seeds.txt')) if l.strip() and not l.startswith('#')]
    kind = 'short' if a.short else 'long' if a.long else 'any'
    rows = run(qs, a.days, kind, a.region)
    report(rows, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', f'{dt.date.today()}_{kind}'), a.days)
