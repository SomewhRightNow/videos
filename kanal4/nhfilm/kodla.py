# kodla.py : hazir cekimleri tek tek kodlar (/dev/shm/uf/s/NN_ad.mp4); birden cok kopya ayni anda calisabilir. kodla.py [bekle]
import sys,os,subprocess,time
A=sys.argv[1:]; sys.argv=['film.py','x']; exec(open('film.py').read().split("if m==")[0]); K=[round(s*F) for _,s,_,_ in CZ]+[N]; S=X+'/s'
while 1:
    ek={l.split()[0] for l in subprocess.run(['python3','film.py','eksik'],capture_output=True,text=True).stdout.splitlines() if l.strip()}; is_=0; kalan=0
    for i,(ad,*_) in enumerate(CZ):
        o=f'{S}/{i:02d}_{ad}.mp4'
        if os.path.exists(o): continue
        kalan+=1
        if ad in ek: continue
        try: os.mkdir(o+'.kilit')
        except FileExistsError: continue
        r=subprocess.run(['nice','python3','film.py','parca',str(K[i]),str(K[i+1]),o+'.t.mp4'],capture_output=True,text=True); is_=1
        if r.returncode==0: os.rename(o+'.t.mp4',o)
        else: print('HATA',ad,r.stderr[-300:],flush=True)
        os.rmdir(o+'.kilit'); print('KOD',ad,time.strftime('%T'),flush=True)
        if r.returncode: sys.exit(1)
    if not kalan or (not is_ and 'bekle' not in A): break
    if not is_: time.sleep(8)
print('BITTI')
