# dik.py <no> [ad..] : kisalarin dikey (720x1280 -> su varsa 1440x2560) sahneleri -> /dev/shm/taiga/sd/<ad>.mp4 ; yedek /home/user/taiga_tmp/sd
import subprocess,os,sys,glob,time,shutil
sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1'); import kisa_plan as kp
try: from plan import cekim,DIS; RF={c['ad']:c.get('rf') for c in cekim()}
except Exception: RF,DIS={},('v0','v1','v5','v6','v9')          # taiga1/plan.py zaman dosyasi yoksa
P='/home/user/Filmler/kanal4/taiga1'; S='/dev/shm/taiga/sd'; Y='/home/user/taiga_tmp/sd'; os.makedirs(S,exist_ok=True); os.makedirs(Y,exist_ok=True); no=sys.argv[1]; TH=os.environ.get('TH','2'); atla=set()
for f in glob.glob(Y+'/*.mp4'):
    if not os.path.exists(f"{S}/{os.path.basename(f)}"): shutil.copy(f,S)
while 1:
    H=[(a,t) for a,t in kp.sahneler().items() if a not in atla and not os.path.exists(f'{S}/{a}.mp4') and not os.path.exists(f'{S}/{a}.kilit') and (len(sys.argv)<3 or a in sys.argv[2:])]
    if not H or os.path.exists('/dev/shm/taiga/dur'): break
    ad,T=H[0]; k=f'{S}/{ad}.kilit'
    try: os.mkdir(k)
    except FileExistsError: continue
    rf=kp.RFS.get(ad) or RF.get(ad) or 4; t=time.time(); n=int(-(-T*rf//1))+1
    e=dict(os.environ,DIK='1',INCE='1',SPP='4',SIC='2' if ad in DIS else '3',RF=str(rf),TH=TH,OMP_NUM_THREADS=TH,KOP='.745',BLENDER_USER_RESOURCES='/dev/shm/film12/bl')
    for d in range(3):
        subprocess.run(['nice','-n','5','blender','-b','--python',f'{P}/ana.py','--',ad,str(T)],env=e,stdin=subprocess.DEVNULL,stdout=open(f'{S}/{ad}.log','a'),stderr=subprocess.STDOUT)
        if len(glob.glob(f'{S}/{ad}/[0-9]*.exr'))>=n: break
    t1=time.time(); r=subprocess.run(['nice','-n','5','python3',f'{P}/ara.py',ad,str(T)],env=e,capture_output=True,text=True); ok=os.path.exists(f'{S}/{ad}.mp4') and 'ARA' in r.stdout
    if ok:
        shutil.copy(f'{S}/{ad}.mp4',Y)
        for x in glob.glob(f'{S}/{ad}/*.exr')+glob.glob(f'{S}/{ad}/*.png'): os.remove(x)
    else: atla.add(ad)
    print('DIKEY' if ok else 'HATA',ad,T,'sn',n,'kare','cizim',round(t1-t),'ara',round(time.time()-t1),r.stderr[-300:] if not ok else '',flush=True); os.rmdir(k)
print('DIK BITTI',no,flush=True)
