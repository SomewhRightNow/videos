#!/usr/bin/env python3
"""NICHE RADAR, keyless version (user 13.12: no paid tools; API key form failed). Uses yt-dlp on public YouTube search pages:
search 'this month, sorted by views' per seed query -> top N videos -> subscriber count per channel (cached) -> OUTLIER = views / subs.
Niche score = number of 100K+ view videos this month from channels under 100K subs (demand > supply). Shorts: --short (<=180 s).
Usage: python3 radar_free.py [--top 30] [--short] [--queries seeds.txt | q1 q2 ...]   (no login, no cookies; public pages only)
"""
import argparse, concurrent.futures as cf, datetime as dt, json, os, statistics, subprocess, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = f'{HERE}/subs_cache.json'
SHORT = False
SP = 'CAMSBAgEEAE'  # sort=view count, upload date=this month, type=video
SP_SHORT = 'CAMSBggEEAEYAQ'  # + duration under 4 min
def ytj(url, extra=()):
    r = subprocess.run(['yt-dlp', '--no-warnings', '--flat-playlist', '-J', *extra, url], capture_output=True, text=True, timeout=120)
    return json.loads(r.stdout) if r.stdout.strip() else {}
def search(q, top):
    d = ytj(f'https://www.youtube.com/results?search_query={urllib.parse.quote_plus(q)}&sp={SP_SHORT if SHORT else SP}', ['-I', f'1:{top}'])
    return [dict(q=q, id=e.get('id'), title=e.get('title') or '', views=e.get('view_count') or 0, dur=e.get('duration') or 0,
                 channel=e.get('channel') or e.get('uploader') or '', ch=e.get('channel_id') or '') for e in d.get('entries') or []]
def subs(ch):
    d = ytj(f'https://www.youtube.com/channel/{ch}', ['-I', '1'])
    return d.get('channel_follower_count')
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('q', nargs='*'); ap.add_argument('--queries'); ap.add_argument('--top', type=int, default=30); ap.add_argument('--short', action='store_true')
    a = ap.parse_args(); SHORT = a.short; qs = a.q or [l.strip() for l in open(a.queries or f'{HERE}/seeds.txt') if l.strip() and not l.startswith('#')]
    with cf.ThreadPoolExecutor(6) as ex: res = list(ex.map(lambda q: search(q, a.top), qs))
    rows = [r for rs in res for r in rs if r['id']]
    if a.short: rows = [r for r in rows if 0 < r['dur'] <= 180]
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    need = sorted({r['ch'] for r in rows if r['views'] >= 100_000 and r['ch'] and r['ch'] not in cache})
    with cf.ThreadPoolExecutor(8) as ex:
        for ch, s in zip(need, ex.map(subs, need)): cache[ch] = s
    json.dump(cache, open(CACHE, 'w'))
    for r in rows:
        s = cache.get(r['ch']); r['subs'] = s if s is not None else -1
        r['outlier'] = round(r['views'] / max(s, 1000), 1) if s else 0
    kind = 'short' if a.short else 'any'; out = f'{HERE}/out/{dt.date.today()}_free_{kind}'; os.makedirs(out, exist_ok=True)
    json.dump(rows, open(f'{out}/videos.json', 'w'), ensure_ascii=False, indent=0)
    by = {}
    for r in rows: by.setdefault(r['q'], []).append(r)
    L = [f'# NICHE RADAR (free) · this month · {dt.date.today()} · {kind}', '', 'Score = videos this month with 100K+ views from channels under 100K subscribers (small channels winning = demand > supply).', '',
         '| niche (query) | score | top views | median views | best small-channel outlier |', '|---|---|---|---|---|']
    agg = []
    for q, rs in by.items():
        sm = [r for r in rs if 0 <= r['subs'] < 100_000 and r['views'] >= 100_000]
        agg.append((len(sm), q, max(r['views'] for r in rs), int(statistics.median(r['views'] for r in rs)), max([r['outlier'] for r in sm] or [0])))
    for s, q, top, med, bo in sorted(agg, key=lambda x: (-x[0], -x[4])): L.append(f'| {q} | {s} | {top:,} | {med:,} | {bo}x |')
    L += ['', '## Top outliers (views ÷ subscribers, 100K+ views)', '', '| x | views | subs | dur | title | channel |', '|---|---|---|---|---|---|']
    for r in sorted([r for r in rows if r['views'] >= 100_000 and r['subs'] >= 0], key=lambda r: -r['outlier'])[:45]:
        L.append(f"| {r['outlier']} | {r['views']:,} | {r['subs']:,} | {int(r['dur'])//60}:{int(r['dur'])%60:02d} | [{r['title'][:70].replace('|', '/')}](https://youtu.be/{r['id']}) | {r['channel'][:28]} |")
    open(f'{out}/report.md', 'w').write('\n'.join(L)); print(out); print('\n'.join(L[:45]))
