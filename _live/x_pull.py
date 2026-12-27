# X video pull — runs on the user's own PC (residential IP; X blocks cloud/datacenter IPs since 19.12).
# No login, no cookies: yt-dlp public access first, then the syndication endpoint (x_find.py).
# Usage (PC, in the workspace clone):  python _live/x_pull.py <tweet link> [<tweet link> ...]
# Result: orphan branch 'xin-<first tweet id>' with xin/<id>.mp4 + xin/<id>.txt (author, date, text) -> cloud session fetches it.
import os, re, sys, json, subprocess, tempfile, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids = []
out = os.path.join(tempfile.mkdtemp(prefix='xin_'), 'xin'); os.makedirs(out)
for link in sys.argv[1:]:
    m = re.search(r'/status/(\d+)', link)
    if not m: print('SKIP (no status id):', link); continue
    tid = m.group(1); mp4 = os.path.join(out, f'{tid}.mp4')
    r = subprocess.run([sys.executable, '-m', 'yt_dlp', '--no-playlist', '-f', 'best[ext=mp4]/best', '--merge-output-format', 'mp4', '-o', mp4,
                        '--print-to-file', '%(uploader)s | %(upload_date)s | %(description)s', os.path.join(out, f'{tid}.txt'),
                        '--no-simulate', link], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if not os.path.exists(mp4):
        print('yt-dlp failed:', (r.stderr or '').strip()[-300:])
        subprocess.run([sys.executable, os.path.join(R, '_engine', 'tools', 'x_find.py'), out, tid])
    if os.path.exists(mp4): ids.append(tid); print('OK', tid, os.path.getsize(mp4) // 1024, 'KB')
    else:   # push the error text too, so the cloud side (x_al.py) knows at once instead of waiting
        print('FAILED', tid, '-> tarayıcıdan indirip videoyu sohbete yükle'); ids.append(tid)
        for f in os.listdir(out):
            if f.startswith(tid): os.remove(os.path.join(out, f))
        open(os.path.join(out, f'{tid}.err'), 'w', encoding='utf-8').write((r.stderr or 'bilinmeyen hata').strip()[-600:])
if not ids: sys.exit(1)
br = f'xin-{ids[0]}'; wt = os.path.dirname(out)
url = subprocess.run(['git', '-C', R, 'remote', 'get-url', 'origin'], capture_output=True, text=True).stdout.strip()
for c in (['init', '-q', '-b', br], ['add', 'xin'], ['-c', 'user.name=SomewhRightNow', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm', f'X videos {" ".join(ids)}'],
          ['remote', 'add', 'origin', url], ['push', '-q', '-f', 'origin', br]):
    subprocess.run(['git', '-C', wt] + c, check=True)
print('PUSHED branch', br, '->', ' '.join(ids))
shutil.rmtree(wt, ignore_errors=True)
