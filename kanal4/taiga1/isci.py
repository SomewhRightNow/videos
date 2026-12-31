# isci.py <no> [sahne...] : plandaki 3D sahneleri cizer (kilitli, kaldigi yerden devam) -> ara.py -> /dev/shm/taiga/s/<ad>.mp4 ; plan her sahnede yeniden okunur
import subprocess,os,sys,json,glob,time,shutil
P='/home/user/Filmler/kanal4/taiga1'; sys.path.insert(0,P); S='/dev/shm/taiga/s'; YE='/home/user/taiga_tmp/s'; os.makedirs(S,exist_ok=True); no=sys.argv[1]; TH=os.environ.get('TH','2')
from plan import DIS
def plan(): return [c for c in json.loads(subprocess.run([sys.executable,'-c',f'import json,sys;sys.path.insert(0,"{P}");from plan import cekim;print(json.dumps(cekim()))'],capture_output=True,text=True).stdout) if c['tur']=='s']
atla=set()
while True:
    H=[c for c in plan() if c['ad'] not in atla and not os.path.exists(f"{S}/{c['ad']}.mp4") and not os.path.exists(f"{S}/{c['ad']}.kilit") and (len(sys.argv)<3 or c['ad'] in sys.argv[2:])]
    if len(sys.argv)>2: H.sort(key=lambda c:sys.argv.index(c['ad']))
    if not H or os.path.exists('/dev/shm/taiga/dur'): break
    c=H[0]; ad=c['ad']; T=round(c['b']-c['a']+.12,2); k=f'{S}/{ad}.kilit'
    try: os.mkdir(k)
    except FileExistsError: continue
    t=time.time(); e=dict(os.environ,INCE='1',SPP=os.environ.get('SPP','5'),SIC='2' if ad in DIS else '3',RF=str(c['rf']),TH=TH,OMP_NUM_THREADS=TH,BLENDER_USER_RESOURCES='/dev/shm/film12/bl'); n=int(-(-T*c['rf']//1))+1
    for d in range(3):
        subprocess.run(['nice','-n','5','blender','-b','--python',f'{P}/ana.py','--',ad,str(T)],env=e,stdin=subprocess.DEVNULL,stdout=open(f'{S}/{ad}.log','a'),stderr=subprocess.STDOUT)
        if len(glob.glob(f'{S}/{ad}/[0-9]*.exr'))>=n: break
    t1=time.time(); r=subprocess.run(['nice','-n','5','python3',f'{P}/ara.py',ad,str(T)],env=e,capture_output=True,text=True); ok=os.path.exists(f'{S}/{ad}.mp4') and 'ARA' in r.stdout
    if ok:
        shutil.copy(f'{S}/{ad}.mp4',f'{YE}/{ad}.tmp'); os.replace(f'{YE}/{ad}.tmp',f'{YE}/{ad}.mp4')      # yedek HEMEN diske (31.12: /dev/shm silinince 12 sahne kayboldu)
        for x in glob.glob(f'{S}/{ad}/*.exr')+glob.glob(f'{S}/{ad}/*.png'): os.remove(x)
    else: atla.add(ad)
    print('SAHNE' if ok else 'HATA',ad,T,'sn',n,'kare','cizim',round(t1-t),'ara',round(time.time()-t1),r.stderr[-300:] if not ok else '',flush=True); os.rmdir(k)
print('ISCI BITTI',no,flush=True)
