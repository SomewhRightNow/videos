#!/usr/bin/env python3
"""Fallback: build big image URLs from LoC thumbnail pattern (u.tif > v.jpg > r.jpg). usage: outdir id..."""
import json, sys, os, re, urllib.request, urllib.error, io, time
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
out = sys.argv[1]; d = json.load(open('/dev/shm/loc/loc.json'))
meta_p = f'{out}/meta.json'; meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
def get(u, t=300):
    r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (archive research)'})
    return urllib.request.urlopen(r, timeout=t).read()
for i in sys.argv[2:]:
    v = next((v for k, v in d.items() if f'/{i}/' in k), None)
    if not v: print(i, 'missing'); continue
    base = re.sub(r'(_150px|[rvt])\.(jpg|gif).*$', '', v['images'][-1])
    for suf in ('u.tif', 'v.jpg', 'r.jpg'):
        try:
            b = get(base + suf); im = Image.open(io.BytesIO(b)).convert('RGB')
            if max(im.size) > 3200: im.thumbnail((3200, 3200))
            im.save(f'{out}/{i}.jpg', quality=93)
            meta[i] = {'title': v['title'], 'date': v['date'], 'src': base + suf, 'w': im.size[0], 'h': im.size[1],
                       'rights': v.get('rights') or 'check', 'url': f'https://www.loc.gov/item/{i}/'}
            print(i, suf, im.size, flush=True); break
        except Exception as e:
            print(i, suf, 'ERR', str(e)[:60], flush=True); time.sleep(3)
    time.sleep(3)
json.dump(meta, open(meta_p, 'w'), indent=1)
