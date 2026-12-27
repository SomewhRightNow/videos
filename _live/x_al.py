# BULUT TARAFI: X linkini kuyruğa yazar, evdeki bilgisayar (x_isci.py) indirince videoyu live/<ad>/src.mp4 olarak alır.
# Kullanım: python3 _live/x_al.py <x linki> <ad> [bekleme_sn=100]   sonra: python3 _live/pro.py none <ad> ...
import os, re, sys, time, subprocess, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = re.search(r'(?:x|twitter)\.com/(\w{1,20})/status/(\d{10,25})', sys.argv[1]) or sys.exit('X linki değil')
name, wait = sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 100
assert re.fullmatch(r'[\w-]+', name), 'ad: harf/rakam'
user, tid = m.groups(); br = f'xin-{tid}'; D = f'{R}/live/{name}'; os.makedirs(D, exist_ok=True)
def git(*a, d=R): return subprocess.run(['git', '-C', d] + list(a), capture_output=True, text=True)
url = git('remote', 'get-url', 'origin').stdout.strip()
def ready(): return git('ls-remote', 'origin', f'refs/heads/{br}').stdout.strip()
t0 = time.time()
if not ready():
    with tempfile.TemporaryDirectory() as t:
        open(f'{t}/kuyruk.txt', 'w').write(f'{int(t0)} https://x.com/{user}/status/{tid}\n')
        for c in (['init', '-q', '-b', 'x-kuyruk'], ['add', '.'], ['-c', 'user.name=SomewhRightNow', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm', 'X kuyruk'],
                  ['push', '-q', '-f', url, 'x-kuyruk']):
            r = git(*c, d=t)
            if r.returncode: sys.exit('kuyruk yazılamadı: ' + r.stderr[-300:])
    print(f'kuyrukta ({time.time() - t0:.0f} sn), bilgisayar bekleniyor...', flush=True)
    while not ready():
        if time.time() - t0 > wait: sys.exit('CEVAP YOK: bilgisayar kapalı ya da x_isci.bat çalışmıyor')
        time.sleep(3)
git('fetch', '-q', '--depth', '1', 'origin', br)
e = git('show', f'FETCH_HEAD:xin/{tid}.err')
if e.returncode == 0:
    git('push', '-q', 'origin', f':refs/heads/{br}'); sys.exit('BİLGİSAYAR İNDİREMEDİ: ' + e.stdout[-400:])
with open(f'{D}/src.mp4', 'wb') as f: subprocess.run(['git', '-C', R, 'show', f'FETCH_HEAD:xin/{tid}.mp4'], stdout=f, check=True)
git('push', '-q', 'origin', f':refs/heads/{br}')   # herkese açık depoda klip kalmasın
print(f'ALINDI {time.time() - t0:.0f} sn: {D}/src.mp4'); print(git('show', f'FETCH_HEAD:xin/{tid}.txt').stdout[:300])
