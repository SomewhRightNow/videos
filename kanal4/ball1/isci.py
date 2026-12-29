# isci.py <no> : plandaki sahneleri sirayla cizer (kilitli, kaldigi yerden devam) -> ara.py -> /dev/shm/ball/s/<ad>.mp4 ; isci.py sira a b c -> yalniz bunlar
import subprocess,os,sys,json,glob,time,shutil
sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); from plan import cekim
S='/dev/shm/ball/s'; os.makedirs(S,exist_ok=True); H=[c for c in cekim() if c['tur']=='s' and '#' not in c['ad']]; no=sys.argv[1]; TH=os.environ.get('TH','2')
if len(sys.argv)>2: H=sorted([c for c in H if c['ad'] in sys.argv[2:]],key=lambda c:sys.argv.index(c['ad']))
for c in H:
    ad=c['ad']; c=next(x for x in json.loads(subprocess.run([sys.executable,'-c','import json,sys;sys.path.insert(0,"/home/user/Filmler/kanal4/ball1");from plan import cekim;print(json.dumps(cekim()))'],capture_output=True,text=True).stdout) if x['ad']==ad); T=round(c['b']-c['a']+.12,2); k=f'{S}/{ad}.kilit'
    if os.path.exists(f'{S}/{ad}.mp4'): continue
    try: os.mkdir(k)
    except FileExistsError: continue
    t=time.time(); e=dict(os.environ,RF=str(c['rf']),TH=TH,OMP_NUM_THREADS=TH,MB='3' if c['rf']<=4 else '5',BLENDER_USER_RESOURCES='/dev/shm/film12/bl'); n=int(-(-T*c['rf']//1))+1
    for d in range(3):
        subprocess.run(['blender','-b']+(['--addons','bl_ext.user_default.mpfb'] if ad=='h3' else [])+['--python','/home/user/Filmler/kanal4/ball1/sahne.py','--',ad,str(T)],env=e,stdout=open(f'{S}/{ad}.log','a'),stderr=subprocess.STDOUT)
        if len(glob.glob(f'{S}/{ad}/[0-9]*.exr'))>=n: break
    r=subprocess.run(['nice','python3','/home/user/Filmler/kanal4/ball1/ara.py',ad,str(T)],env=e,capture_output=True,text=True); ok=os.path.exists(f'{S}/{ad}.mp4') and 'ARA' in r.stdout
    if ok:
        for x in glob.glob(f'{S}/{ad}/*.exr')+glob.glob(f'{S}/{ad}/*.png'): os.remove(x)
    print('SAHNE' if ok else 'HATA',ad,T,'sn',n,'kare',round(time.time()-t),'sn surdu',r.stderr[-200:] if not ok else '',flush=True); os.rmdir(k)
print('ISCI BITTI',no,flush=True)
