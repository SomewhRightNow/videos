# Channel snapshot (public page, no login): name, subscribers, latest shorts/videos with views.
import sys, re, json, yt_search as y
def items(path):
    html = y.get('https://www.youtube.com/' + path)
    m = re.search(r'ytInitialData\s*=\s*', html); d = json.JSONDecoder().raw_decode(html[m.end():])[0] if m else {}
    s = json.dumps(d)
    subs = re.search(r'"([\d.,]+[KMB]?) subscribers"', s); name = re.search(r'"channelMetadataRenderer":\{"title":"([^"]+)"', s)
    out = []
    def walk(o):
        if isinstance(o, dict):
            if 'shortsLockupViewModel' in o:
                v = o['shortsLockupViewModel']; t = v.get('overlayMetadata', {}).get('primaryText', {}).get('content', ''); vw = v.get('overlayMetadata', {}).get('secondaryText', {}).get('content', '')
                out.append((y.num(vw.replace(' views', '')), vw, t))
            if 'videoRenderer' in o:
                v = o['videoRenderer']; t = ''.join(r.get('text', '') for r in v.get('title', {}).get('runs', [])); vw = v.get('viewCountText', {}).get('simpleText', '')
                out.append((y.num(vw), vw + ' ' + v.get('publishedTimeText', {}).get('simpleText', ''), t))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(d); return (name.group(1) if name else path), (subs.group(1) if subs else '?'), out
if __name__ == '__main__':
    for h in sys.argv[1:]:
        for tab in ('shorts', 'videos'):
            try: n, s, it = items(f'{h}/{tab}')
            except Exception as e: print(h, tab, 'ERR', e); continue
            if not it: continue
            it.sort(key=lambda x: -x[0]); avg = sum(x[0] for x in it) / len(it)
            print(f"\n## {n} ({h}) — {s} abone — {tab}: son {len(it)} içerik, ort {avg/1e6:.2f}M")
            for v in it[:6]: print(f"   {v[1][:26]:26} | {v[2][:90]}")
