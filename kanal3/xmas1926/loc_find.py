#!/usr/bin/env python3
"""Library of Congress photo search (JSON API). usage: loc_find.py <out.json> <query>...  Keeps 1915-1935 items."""
import json, sys, time, urllib.request, urllib.parse, re
res = {}
for q in sys.argv[2:]:
    u = 'https://www.loc.gov/photos/?' + urllib.parse.urlencode({'q': q, 'fo': 'json', 'c': 60, 'dates': '1915/1935'})
    try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 research'}), timeout=60))
    except Exception as e: print(q, 'ERR', e, file=sys.stderr); time.sleep(5); continue
    n = 0
    for r in d.get('results', []):
        img = r.get('image_url') or []
        if not img: continue
        rid = r.get('id')
        if rid in res: continue
        res[rid] = {'q': q, 'title': r.get('title'), 'date': r.get('date'), 'id': rid, 'images': img,
                    'rights': (r.get('rights') or r.get('rights_information') or ''), 'partof': r.get('partof', [])[:3]}
        n += 1
    print(q, len(d.get('results', [])), 'new', n, file=sys.stderr); time.sleep(2)
json.dump(res, open(sys.argv[1], 'w'), indent=0)
print('total', len(res), file=sys.stderr)
