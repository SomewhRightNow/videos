#!/usr/bin/env python3
"""Download the largest JPEG (else TIFF->JPEG) of LoC items. usage: loc_get.py outdir id [id...]"""
import json, sys, os, urllib.request, urllib.error, time, io
from PIL import Image
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
meta = {}
def get(u, t=60):
    for k in range(4):
        try:
            r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (archive research)'})
            return urllib.request.urlopen(r, timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 520, 503) and k < 3: time.sleep(20 * (k + 1)); continue
            raise
for i in sys.argv[2:]:
    dst = f'{out}/{i}.jpg'
    try:
        d = json.loads(get(f'https://www.loc.gov/item/{i}/?fo=json'))
        it = d.get('item', {})
        files = [f for res in d.get('resources', []) for grp in res.get('files', []) for f in grp]
        jp = [f for f in files if 'jpeg' in (f.get('mimetype') or '')]
        tf = [f for f in files if 'tiff' in (f.get('mimetype') or '')]
        best = max(jp, key=lambda f: f.get('width') or 0) if jp else None
        if best is None and not tf:
            raise RuntimeError('no image files')
        if best is None:
            best = {'width': 0, 'url': tf[0]['url']}
        if best and (best.get('width') or 0) < 1500 and tf:
            t = min(tf, key=lambda f: f.get('size') or 1e12)
            if (t.get('size') or 0) < 150e6:
                im = Image.open(io.BytesIO(get(t['url'], 300))); im = im.convert('RGB')
                if max(im.size) > 3200: im.thumbnail((3200, 3200))
                im.save(dst, quality=93); src = t['url']
            else:
                open(dst, 'wb').write(get(best['url'])); src = best['url']
        else:
            open(dst, 'wb').write(get(best['url'])); src = best['url']
        w, h = Image.open(dst).size
        meta[i] = {'title': it.get('title'), 'date': it.get('date'), 'src': src, 'w': w, 'h': h,
                   'rights': (it.get('rights_advisory') or it.get('rights') or ''),
                   'credit': (it.get('call_number') or ''), 'url': f'https://www.loc.gov/item/{i}/'}
        print(i, w, h, str(meta[i]['rights'])[:60], flush=True)
    except Exception as e:
        print(i, 'ERR', e, flush=True)
    time.sleep(4)
old = {}
p = f'{out}/meta.json'
if os.path.exists(p): old = json.load(open(p))
old.update(meta); json.dump(old, open(p, 'w'), indent=1)
