# uret.py : parcalari 3 surecle cizer; buyutulmus cekim bekleyen parca sona kalir
import sys,os,time,subprocess; sys.path.insert(0,'.'); from plan import cekim,SON
N=18; C=cekim(); B='r8 i4 d2 d9 d12 c4 g3x r4x d8x'.split(); F=round(SON*24)
def eksik(i): a,b=F*i//N/24,F*(i+1)//N/24; return [c['ad'] for c in C if c['ad'] in B and c['a']<b and c['b']>a and not os.path.exists(f"/dev/shm/taiga/su/{c['ad']}.mp4")]
K=[i for i in range(N) if not os.path.exists(f'/dev/shm/taiga/f/p{i}.mp4')]; R=[]
while K or R:
    R=[p for p in R if p.poll() is None]; h=[i for i in K if not eksik(i)]; up=subprocess.run(['pgrep','-fc','buyut.py'],capture_output=True,text=True).stdout.strip(); lim=2 if up!='0' else 4
    if h and len(R)<lim: K.remove(h[0]); R.append(subprocess.Popen([sys.executable,'film.py','parca',str(h[0]),str(N)]))
    else: time.sleep(1)
print('HEPSI',flush=True)
