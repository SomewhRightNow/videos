# dik.py : dikey kisa videolar. dik.py ciz <no> -> dikey sahneleri cizer (kilitli) ; dik.py prova ad.. ; kisa listesi = ana filmin zaman araliklari
import subprocess,os,sys,glob,time,shutil
sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); from plan_kisa import cekim
KISA={'tabela':[(71.62, 78.85), (53.45, 64.3), (64.4, 70.3), (79.0, 91.6)],
      'dugum':[(0,7.0,'k'),(7.0,12.12,'k'),(12.12,16.72,'k'),(325.25,331.0),(331.25,335.05),(348.5,352.42),(352.48,362.3),(366.2,370.15),(378.9,392.8)]}   # 'k' = film saati (yeni kanca), digerleri eski saat
TEK=dict(a4=6.95,t1=5.95,d2=11.3,d3=6.3,d4b=10.4,t7=8.7)                 # ana filmden biraz uzun cizilen sahneler (kesit sonu sese gore)
def parcalar(a,b,k=''):                                        # [a,b] film araligi -> [(ad,tur,giris,sure)] ; .6 sn alti kirinti komsuya katilir
    if k: import kurgu; Q=[(c['ad'],c['tur'],c['a'],c['b'],c['ic']) for c in kurgu.film()]
    else: Q=[(c['ad'],c['tur'],c['a'],c['b'],0) for c in cekim()]
    o=[[ad,t,max(a,u),min(b,v),u-ic] for ad,t,u,v,ic in Q if min(b,v)-max(a,u)>1e-3]; k=0
    while k<len(o):
        if o[k][3]-o[k][2]<.6 and len(o)>1:
            if k: o[k-1][3]=o[k][3]
            else: o[1][2]=o[0][2]
            o.pop(k); continue
        k+=1
    return [(ad,t,max(0,u-g),v-u) for ad,t,u,v,g in o]
LENS=dict(a1=.92,a2=1.,t0=1.,a4=.9,t1=.75,t2=.8,t3=.7,t4=.7,a6=1.,t5c=.8,t6=1.,t7=1.,d2=1.,d3=.72,d4c=1.,d4=.71,d4b=.62)
S='/dev/shm/ball/sd'; os.makedirs(S,exist_ok=True)
def sahneler():
    import plan; P={**{str(c['ad']).strip('#'):c for c in reversed(plan.cekim())},**{c['ad']:c for c in cekim()}}; o={}
    for L in KISA.values():
        for q in L:
            for i,(ad,t,g,n) in enumerate(p_:=parcalar(*q)):
                if q is L[-1] and i==len(p_)-1: n+=1.55                # kapanis karti icin kuyruk
                if t=='s': c=P[ad]; T=TEK.get(ad,round(c['b']-c['a']+.12,2)); o[ad]=(T,c['rf'],max(o.get(ad,(0,0,0))[2],min(T,round(g+n+.12,2))))
    return o
if __name__=='__main__':
    m=sys.argv[1]; assert m in('ciz','prova'); H=sahneler(); TH=os.environ.get('TH','2')
    if m=='ciz':                                               # ayni anda en cok 2 cizici (bellek)
        import fcntl
        for y in (1,2):
            KL=open(f'/dev/shm/ball/dik_yuva{y}','w')
            try: fcntl.flock(KL,fcntl.LOCK_EX|fcntl.LOCK_NB); break
            except OSError: KL=None
        if KL is None: print('IKI CIZICI ZATEN CALISIYOR'); sys.exit()
    if m=='prova': H={k:v for k,v in H.items() if k in sys.argv[2:] or len(sys.argv)<3}
    for ad,(T,rf,kes) in H.items():
        e=dict(os.environ,DIK='1',LENS=str(LENS.get(ad,1)),KES=str(kes),RF=str(rf),TH=TH,OMP_NUM_THREADS=TH,MB='3' if rf<=4 else '5',BLENDER_USER_RESOURCES='/dev/shm/film12/bl')
        if m=='prova': e['PROVA']='1'; subprocess.run(['nice','blender','-b','--python','/home/user/Filmler/kanal4/ball1/sahne.py','--',ad,'deneme',str(T)],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); print('PROVA',ad,flush=True); continue
        k=f'{S}/{ad}.kilit'
        if os.path.exists(f'{S}/{ad}.mp4'): continue
        try: os.mkdir(k)
        except FileExistsError: continue
        t=time.time(); n=int(-(-min(T,kes)*rf//1))+1
        for d in range(3):
            subprocess.run(['blender','-b','--python','/home/user/Filmler/kanal4/ball1/sahne.py','--',ad,str(T)],env=e,stdout=open(f'{S}/{ad}.log','a'),stderr=subprocess.STDOUT)
            if len(glob.glob(f'{S}/{ad}/[0-9]*.exr'))>=n: break
        r=subprocess.run(['nice','python3','/home/user/Filmler/kanal4/ball1/ara.py',ad,str(min(T,kes))],env=e,capture_output=True,text=True); ok=os.path.exists(f'{S}/{ad}.mp4') and 'ARA' in r.stdout
        if ok:
            for x in glob.glob(f'{S}/{ad}/*.exr')+glob.glob(f'{S}/{ad}/*.png'): os.remove(x)
        print('SAHNE' if ok else 'HATA','dik',ad,kes,'sn',n,'kare',round(time.time()-t),'sn surdu',r.stderr[-200:] if not ok else '',flush=True); os.rmdir(k)
    print('DIK BITTI',flush=True)
