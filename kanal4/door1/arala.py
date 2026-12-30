# arala.py <ad..> : SUSUZ plaka -> 24 fps + gercek deniz (ara.py), parca parca kosut. DIK=1 dikey. ISCI=<kosut parca, 3>
import subprocess,os,sys,json,math,time,shutil; from concurrent.futures import ThreadPoolExecutor
P='/home/user/Filmler/kanal4/door1'; sys.path.insert(0,P); from plan import cekim; from bellek import calistir; DK=os.environ.get('DIK')=='1'; C={c['ad']:c for c in cekim()}; N=int(os.environ.get('ISCI','3')); K='/dev/shm/door/s'+('d' if DK else '')
if DK: import kisa_plan as kp; SU=kp.sahneler()
for ad in sys.argv[1:]:
    t0=time.time(); T=SU[ad] if DK else round(C[ad]['b']-C[ad]['a']+.12,2); n=int(round(T*24)); m=N*2; S=[(n*i//m,n*(i+1)//m) for i in range(m)]
    DN=f'/dev/shm/k/donuk_{ad}_{int(DK)}'; os.makedirs(DN,exist_ok=True); [shutil.copy(f'{P}/{f}',DN) for f in ('kartlar.py','gercek_su.py')]
    def is_(p): return calistir(['nice','-n','2',sys.executable,P+'/ara.py',ad,str(T)],3.2,9,env=dict(os.environ,SUSUZ='1',DONUK=DN,PARCA=f'{p[0]},{p[1]}',OMP_NUM_THREADS='2'),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    with ThreadPoolExecutor(N) as H: R=list(H.map(is_,S))
    B=[f'{K}/{ad}.{a:04d}.mp4' for a,b in S]
    R=[r if r.returncode==0 else is_(p) for r,p in zip(R,S)]                    # olen parca bir kez daha denenir
    if any(r.returncode for r in R): print('HATA',ad,[r.stderr[-300:] for r in R if r.returncode][:1],flush=True); continue
    open(f'{K}/{ad}.txt','w').write(''.join(f"file '{b}'\n" for b in B)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{K}/{ad}.txt','-c','copy',f'{K}/{ad}.mp4'],check=True); [os.remove(b) for b in B+[f'{K}/{ad}.txt']]; print('TAMAM',ad,n,'kare',round(time.time()-t0),'sn',flush=True)
