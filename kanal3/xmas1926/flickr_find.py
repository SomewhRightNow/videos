#!/usr/bin/env python3
"""Flickr search (no API key): public-domain / no-known-copyright photos. usage: flickr_find.py <out.json> <query>...
license 7=No known copyright restrictions (Flickr Commons), 9=CC0, 10=Public Domain Mark."""
import json, re, sys, time, urllib.request, urllib.parse
def page(q, n=1):
    u = 'https://www.flickr.com/search/?' + urllib.parse.urlencode({'text': q, 'license': '7,9,10', 'page': n})
    s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en-US'}), timeout=40).read().decode('utf8', 'replace')
    i = s.find('modelExport:'); j = s.index('{', i)
    return json.JSONDecoder().raw_decode(s[j:])[0]
def walk(o, out):
    if isinstance(o, dict):
        d = o.get('data') if isinstance(o.get('data'), dict) else None
        if d and 'sizes' in d and 'id' in d:
            sz = d['sizes'].get('data', {}); best = None
            for k in ('k', 'h', 'l', 'c', 'z'):
                if k in sz: best = sz[k]['data']; break
            if best: out.append({'id': d['id'], 'title': d.get('title'), 'owner': d.get('ownerNsid'), 'owner_name': d.get('realname') or d.get('username'),
                                 'license': d.get('license'), 'url': 'https:' + best['url'], 'w': best['width'], 'h': best['height'],
                                 'page': f"https://www.flickr.com/photos/{d.get('ownerNsid')}/{d['id']}/"})
        for v in o.values(): walk(v, out)
    elif isinstance(o, list):
        for v in o: walk(v, out)
res = {}
for q in sys.argv[2:]:
    for n in (1, 2):
        try: m = page(q, n)
        except Exception as e: print(q, n, 'ERR', e, file=sys.stderr); break
        out = []; walk(m, out)
        for r in out: r['q'] = q; res.setdefault(r['id'], r)
        print(q, n, len(out), file=sys.stderr); time.sleep(1.5)
json.dump(res, open(sys.argv[1], 'w'), indent=0)
print('total', len(res), file=sys.stderr)
