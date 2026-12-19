#!/usr/bin/env python3
"""Keyless free stock video finder (Mixkit, Mixkit Free License: usable in YouTube videos, no attribution required,
no standalone redistribution). Usage: mixkit_find.py <outdir> <tag-or-query> [...]
Tags are mixkit category slugs (airplane, pilot, airport...) or free text (searched via /discover/<q>/).
Writes <outdir>/catalog.json [{id,slug,title,preview,hd,tag}] and previews/<id>.mp4 (360p) + sheet.jpg."""
import sys, os, re, json, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor
out = sys.argv[1]; tags = sys.argv[2:]; os.makedirs(f'{out}/previews', exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0'}
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf8', 'ignore')
    except Exception as e: return ''
cat = {}
catf = f'{out}/catalog.json'
if os.path.exists(catf): cat = {c['id']: c for c in json.load(open(catf))}
for t in tags:
    slug = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    for page in (1, 2, 3):
        base = f'https://mixkit.co/free-stock-video/{slug}/' if ' ' not in t else f'https://mixkit.co/free-stock-video/discover/{slug}/'
        s = get(base + (f'?page={page}' if page > 1 else ''))
        if not s and page == 1 and ' ' not in t: s = get(f'https://mixkit.co/free-stock-video/discover/{slug}/')
        found = 0
        for sl, vid in re.findall(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"', s):
            if vid not in cat:
                cat[vid] = {'id': vid, 'slug': sl, 'title': sl.replace('-', ' '), 'tag': t,
                            'preview': f'https://assets.mixkit.co/videos/{vid}/{vid}-360.mp4',
                            'hd': f'https://assets.mixkit.co/videos/{vid}/{vid}-720.mp4'}
                found += 1
        if not found: break
json.dump(list(cat.values()), open(catf, 'w'), indent=1)
def dl(c):
    p = f"{out}/previews/{c['id']}.mp4"
    if not os.path.exists(p): subprocess.run(['curl', '-s', '-L', '-o', p, c['preview']])
list(ThreadPoolExecutor(8).map(dl, cat.values()))
print(len(cat), 'clips in catalog')
