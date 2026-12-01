# Channel-name availability check: handle (@x) + YouTube channel search (display names) for each candidate.
# Usage: python3 name_check.py "Weird Football Club" "Football Fate" ...   -> FREE / TAKEN(handle) / SIMILAR(names)
import sys, re, json, urllib.request, urllib.parse
UA = {'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en'}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20).read().decode('utf-8', 'ignore')
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
for name in sys.argv[1:]:
    h = norm(name)
    try: t = re.search(r'<title>([^<]*)</title>', get(f'https://www.youtube.com/@{h}')).group(1); handle = 'free' if '404' in t else 'TAKEN'
    except Exception: handle = 'free'
    html = get('https://www.youtube.com/results?search_query=' + urllib.parse.quote(f'"{name}"') + '&sp=EgIQAg%253D%253D')
    titles = re.findall(r'"channelRenderer":\{"channelId":"[^"]+","title":\{"simpleText":"([^"]+)"', html)
    subs = re.findall(r'"channelRenderer".*?"title":\{"simpleText":"([^"]+)".*?"videoCountText":\{"accessibility":\{"accessibilityData":\{"label":"([^"]+)"', html)
    sim = [x for x in titles if h in norm(x) or norm(x) in h and len(norm(x)) > 6]
    print(f"{'FREE ' if handle == 'free' and not sim else 'X    '} {name:28s} handle:{handle:5s} similar:{sim[:4]}")
