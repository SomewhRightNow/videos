# TİKTOK AVCISI (29.11): kulüp + tribün hesaplarının TikTok sayfalarını tarar, YENİ video gelince indirir, 6 karelik şerit çıkarır ve tek satır yazar.
# Monitor ile çalışır (her satır = bildirim). Kullanım: python3 -u _live/tt_watch.py [aralık_sn]
# Hesap listesi: _live/tt_accounts.txt (satır başına bir kullanıcı adı, # yorum). Bulunan her yeni hesap oraya eklenir.
import os, sys, time, json, subprocess
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'tt'); os.makedirs(OUT, exist_ok=True)
GAP = int(sys.argv[1]) if len(sys.argv) > 1 else 90   # 27.12: hesaplar 10'arlı PARALEL taranır (38 hesap = 13 sn), eskiden sırayla dakikalar sürüyordu
SEEN = os.path.join(OUT, 'seen.json'); seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()
def accounts():
    return [l.split('#')[0].strip().lstrip('@') for l in open(os.path.join(D, 'tt_accounts.txt')) if l.split('#')[0].strip()]
def latest(u):
    try:
        r = subprocess.run(['yt-dlp', '--flat-playlist', '--playlist-end', '4', '--print', '%(id)s\t%(timestamp)s\t%(title).100s', f'https://www.tiktok.com/@{u}'],
                           capture_output=True, text=True, timeout=90)
        return [l.split('\t') for l in r.stdout.splitlines() if l.count('\t') == 2]
    except Exception: return []
first = not seen
while True:
    acc = accounts()
    with ThreadPoolExecutor(10) as ex: pages = list(ex.map(latest, acc))
    for u, page in zip(acc, pages):
        for vid, ts, title in page:
            if vid in seen: continue
            seen.add(vid)
            if first: continue
            try: age = int(time.time() - int(ts)) // 60
            except Exception: age = -1
            if age > 180: continue   # only fresh videos
            url = f'https://www.tiktok.com/@{u}/video/{vid}'; d = os.path.join(OUT, vid); os.makedirs(d, exist_ok=True)
            subprocess.run(['yt-dlp', '-q', '-o', os.path.join(d, 'src.%(ext)s'), url], capture_output=True, timeout=180)
            src = os.path.join(d, 'src.mp4')
            if os.path.exists(src):
                subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', 'fps=0.5,scale=200:-1,tile=6x1', '-frames:v', '1', os.path.join(d, 'strip.jpg')])
            if not os.path.exists(src): continue   # photo/audio-only post (no video)
            print(f'TT YENİ | @{u} | {age} dk önce | {title} | {url} | şerit: {d}/strip.jpg', flush=True)
    json.dump(sorted(seen), open(SEEN, 'w'))
    if first: print(f'TT AVCISI HAZIR: {len(accounts())} hesap, {len(seen)} eski video atlandı', flush=True); first = False
    time.sleep(GAP)
