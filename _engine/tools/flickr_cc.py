# Flickr CC search via the public search page (no login/API key). Usage: flickr_cc.py "<query>" [n] -> id | license | WxH | owner | title | best URL
import sys, re, json, urllib.request, urllib.parse
LIC = {'4': 'CC BY 2.0', '5': 'CC BY-SA 2.0', '9': 'CC0', '10': 'PDM'}
def search(q, n=10):
    u = 'https://www.flickr.com/search/?' + urllib.parse.urlencode({'text': q, 'license': '4,5,9,10', 'sort': 'relevance'})
    html = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en'}), timeout=25).read().decode('utf-8', 'ignore')
    i = html.find('modelExport:')
    if i < 0: return []
    d = json.JSONDecoder().raw_decode(html[i + len('modelExport:'):].lstrip())[0]
    out = []
    def walk(o):
        if isinstance(o, dict):
            if o.get('_flickrModelRegistry') == 'photo-lite-models' and 'sizes' in o:
                sz = o['sizes'].get('data', o['sizes']); vals = [v.get('data', v) for v in sz.values()]
                best = max(vals, key=lambda z: z.get('width', 0) * z.get('height', 0))
                url = best['url']; url = 'https:' + url if url.startswith('//') else url
                out.append({'id': o.get('id'), 'license': LIC.get(str(o.get('license')), str(o.get('license'))), 'title': o.get('title', ''),
                            'realname': o.get('realname') or o.get('username') or o.get('ownerNsid', ''), 'owner': o.get('ownerNsid', ''), 'w': best.get('width'), 'h': best.get('height'), 'url': url})
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d); out = out[:n]
    return out
if __name__ == '__main__':
    for r in search(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10):
        print(f"{r['id']} | {r['license']} | {r['w']}x{r['h']} | {r['realname'][:18]} | {r['title'][:50]} | {r['url']}")
