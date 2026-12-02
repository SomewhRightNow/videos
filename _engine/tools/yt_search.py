# Public YouTube search scraper (no login/cookies): results sorted by view count. Usage: yt_search.py "<query>" [n]
import sys, re, json, urllib.request, urllib.parse
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en'}), timeout=25).read().decode('utf-8', 'ignore')
def walk(o, out):
    if isinstance(o, dict):
        if 'videoRenderer' in o:
            v = o['videoRenderer']; t = ''.join(r.get('text', '') for r in v.get('title', {}).get('runs', []))
            out.append({'id': v.get('videoId'), 'title': t, 'views': v.get('viewCountText', {}).get('simpleText', ''),
                        'channel': ''.join(r.get('text', '') for r in v.get('ownerText', {}).get('runs', [])),
                        'handle': (v.get('ownerText', {}).get('runs', [{}])[0].get('navigationEndpoint', {}).get('commandMetadata', {}).get('webCommandMetadata', {}).get('url', '')),
                        'age': v.get('publishedTimeText', {}).get('simpleText', ''), 'len': v.get('lengthText', {}).get('simpleText', '')})
        for x in o.values(): walk(x, out)
    elif isinstance(o, list):
        for x in o: walk(x, out)
def search(q, sp='CAM%253D'):
    html = get('https://www.youtube.com/results?search_query=' + urllib.parse.quote(q) + '&sp=' + sp)
    m = re.search(r'ytInitialData\s*=\s*', html); out = []
    if m: walk(json.JSONDecoder().raw_decode(html[m.end():])[0], out)
    return out
def num(s):
    s = s.replace(',', '').split(' ')[0]; m = re.match(r'([\d.]+)([KMB]?)', s)
    return float(m.group(1)) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m.group(2)] if m else 0
if __name__ == '__main__':
    q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    for v in search(q)[:n]: print(f"{v['views']:>16} | {v['len']:>6} | {v['age']:>14} | {v['channel'][:28]:28} {v['handle'][:30]:30} | {v['title'][:80]}")
