# plaka.py <no> <ad..> : SUSUZ plakalari cizer (kilitli, kaldigi yerden). Dikey: DIK=1 -> kisa_plan suresi. Cikti /dev/shm/door/p|pd/<ad>
import subprocess,os,sys,glob,time,math
P='/home/user/Filmler/kanal4/door1'; sys.path.insert(0,P); from plan import cekim; from bellek import calistir; DK=os.environ.get('DIK')=='1'; K='/dev/shm/door/'+('pd' if DK else 'p'); os.makedirs(K,exist_ok=True); C={c['ad']:c for c in cekim()}
if DK: import kisa_plan as kp; SU=kp.sahneler()
for ad in sys.argv[2:]:
    c=C.get(ad,{}) or ({'a':0,'b':.88,'rf':1} if ad[:3]=='kap' else {}); T=SU[ad] if DK else round(c['b']-c['a']+.12,2); rf=(kp.RFS.get(ad) if DK else None) or c.get('rf') or 4; n=int(math.ceil(T*rf))+1; k=f'{K}/{ad}.kilit'
    if len(glob.glob(f'{K}/{ad}/[0-9]*.exr'))>=n: continue
    try: os.mkdir(k)
    except FileExistsError: continue
    t=time.time(); e=dict(os.environ,SUSUZ='1',INCE='1',SPP=os.environ.get('SPP') or {'a1':'9','h1':'9','h5b':'9','h8':'9','h9':'10','a8':'7','h10':'8','kapA':'40','kapB':'40','e2':'6','h10b':'8'}.get(ad,'5'),SIC='2',RF=str(rf),TH=os.environ.get('TH','2'),OMP_NUM_THREADS='2',BLENDER_USER_RESOURCES='/dev/shm/film12/bl'); e.update({'KOP':'.745'} if DK else {})
    for d in range(4):
        calistir(['nice','-n','6','blender','-b','--python',f'{P}/sahne.py','--',ad,str(T)],4.6,22,env=e,stdin=subprocess.DEVNULL,stdout=open(f'{K}/{ad}.log','a'),stderr=subprocess.STDOUT)
        if len(glob.glob(f'{K}/{ad}/[0-9]*.exr'))>=n: break
    os.rmdir(k); m=len(glob.glob(f'{K}/{ad}/[0-9]*.exr')); print('PLAKA' if m>=n else 'EKSIK',ad,f'{m}/{n}',round(time.time()-t),'sn',flush=True)
print('PLAKA BITTI',sys.argv[1],flush=True)
