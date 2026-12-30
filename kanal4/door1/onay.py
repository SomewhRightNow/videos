# onay.txt'ye yazilan cekimleri sirayla 24 fps'e cikarir, plakayi siler
import time,subprocess,os,shutil,sys
while subprocess.run(['pgrep','-f','[a]rala.py'],capture_output=True).stdout: time.sleep(2)
G=set(l.split()[1] for l in open('/dev/shm/k/onay.log') if l.startswith('TAMAM')) if os.path.exists('/dev/shm/k/onay.log') else set(); G=set(sys.argv[1:]) or G; O='/dev/shm/k/onay.txt'; open(O,'a').close()
while True:
    L=[a for a in open(O).read().split() if a not in G]
    if not L: time.sleep(2); continue
    a=L[0]; G.add(a)
    if a=='BITTI': break
    dk=a.startswith('d:'); ad=(a[2:] if dk else a).rstrip('+'); e=dict(os.environ,ISCI='2'); e.update({'DIK':'1'} if dk else {})
    r=subprocess.run(['python3','/home/user/Filmler/kanal4/door1/arala.py',ad],env=e,capture_output=True,text=True); print(r.stdout.strip() or r.stderr[-300:],flush=True); shutil.rmtree(f'/dev/shm/k/donuk_{ad}_{int(dk)}',ignore_errors=True)
    if 'TAMAM' in r.stdout: q=f'/dev/shm/door/{"pd" if dk else "p"}/{ad}'; [shutil.rmtree(os.path.realpath(q),ignore_errors=True),os.unlink(q)] if os.path.islink(q) else shutil.rmtree(q,ignore_errors=True)
