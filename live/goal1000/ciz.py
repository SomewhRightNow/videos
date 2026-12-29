# ciz.py <sahne> ... : sirayla ciz + 24 kareye tamamla (/dev/shm/ball/sd/<ad>.mp4). Ayni anda en cok 2 tane calistir.
import sys,os,subprocess,glob,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from plan import SUR,HIZ; S='/dev/shm/ball/sd'
for ad in sys.argv[1:]:
    if os.path.exists(f'{S}/{ad}.mp4'): continue
    T,rf=SUR[ad],HIZ[ad]; e=dict(os.environ,DIK='1',KES=str(T),RF=str(rf),TH='2',OMP_NUM_THREADS='2',MB='5',BLENDER_USER_RESOURCES='/dev/shm/film12/bl'); t=time.time(); n=int(-(-T*rf//1))+1; [os.remove(x) for x in glob.glob(f'{S}/{ad}/*.exr')+glob.glob(f'{S}/{ad}/*.png')]
    for d in range(2):
        subprocess.run(['blender','-b','--python','/home/user/Filmler/live/goal1000/cek.py','--',ad,str(T)],env=e,stdout=open(f'{S}/{ad}.log','a'),stderr=subprocess.STDOUT)
        if len(glob.glob(f'{S}/{ad}/[0-9]*.exr'))>=n: break
    t1=time.time(); r=subprocess.run(['python3','/home/user/Filmler/kanal4/ball1/ara.py',ad,str(T)],env=e,capture_output=True,text=True); ok=os.path.exists(f'{S}/{ad}.mp4') and 'ARA' in r.stdout
    if ok: [os.remove(x) for x in glob.glob(f'{S}/{ad}/*.exr')+glob.glob(f'{S}/{ad}/*.png')]
    print('SAHNE' if ok else 'HATA',ad,T,'sn',n,'kare ciz',round(t1-t),'ara',round(time.time()-t1),'' if ok else r.stderr[-300:],flush=True)
print('BITTI',flush=True)
