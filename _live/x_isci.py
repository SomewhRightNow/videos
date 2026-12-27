# X İŞÇİSİ (27.12, kullanıcı 'X'ten ilerlemek lazım', telefondan çalışıyor): evdeki bilgisayarda açık durur.
# Akış: kullanıcı telefondan sohbete X linki atar -> bulut x_al.py linki 'x-kuyruk' dalına yazar -> bu işçi 8 sn'de bir bakar,
# x_pull.py ile girişsiz/çerezsiz indirir, 'xin-<id>' dalına iter -> bulut alıp kurgular. Bilgisayarda: _live\x_isci.bat çift tık.
import os, re, sys, time, subprocess, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GAP = 8
ONCE = '--once' in sys.argv   # test: kuyruğu bir kez işle ve çık
def git(*a, t=60):
    try: return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=t)
    except subprocess.TimeoutExpired: return None
def say(*a): print(datetime.datetime.now().strftime('%H:%M:%S'), *a, flush=True)
done, last = set(), None
say('X İŞÇİSİ ÇALIŞIYOR. Bu pencereyi açık bırak (küçültebilirsin).')
while True:
    r = git('ls-remote', 'origin', 'refs/heads/x-kuyruk'); sha = (r.stdout.split() or [None])[0] if r else None
    if sha and sha != last and git('fetch', '-q', '--depth', '1', 'origin', 'x-kuyruk'):
        q = git('show', 'FETCH_HEAD:kuyruk.txt')
        for line in (q.stdout.splitlines() if q else []):
            m = re.fullmatch(r'(\d+) https://x\.com/(\w{1,20})/status/(\d{10,25})', line.strip())   # only our own format, never run anything else
            if not m or m.group(3) in done: continue
            if time.time() - int(m.group(1)) > 1800: done.add(m.group(3)); continue   # older than 30 min: skip
            say('indiriliyor:', m.group(2), m.group(3))
            try:
                p = subprocess.run([sys.executable, os.path.join(R, '_live', 'x_pull.py'), f'https://x.com/{m.group(2)}/status/{m.group(3)}'],
                                   capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240, env={**os.environ, 'PYTHONIOENCODING': 'utf-8'})
                say((p.stdout + p.stderr).strip()[-400:]); done.add(m.group(3))
            except subprocess.TimeoutExpired: say('zaman aşımı, tekrar denenecek'); sha = None
        last = sha
    if ONCE: break
    time.sleep(GAP)
