# paket.py (bulut): kod + veri + DLL -> /home/user/taiga_tmp/gpu/paket
import sys,os,glob,shutil,json,subprocess
sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1'); from plan import cekim,DIS; import kisa_plan as kp
F='/home/user/Filmler/kanal4'; G=F+'/taiga1/gpu'; P='/home/user/taiga_tmp/gpu/paket'; shutil.rmtree(P+'/kod',ignore_errors=True); os.makedirs(P,exist_ok=True)
def kod(kay,hed):
    s=open(kay,encoding='utf-8').read()
    for a,b in (('/home/user/Filmler/kanal4/','@KOK@/kod/'),('/dev/shm/door/ph','@KOK@/shm/ph'),('/dev/shm/ball/ph','@KOK@/shm/ph'),('/dev/shm/taiga','@KOK@/shm'),('/dev/shm/film12/bl','@KOK@/bl'),('/dev/shm/door','@KOK@/shm'),('/dev/shm/ball','@KOK@/shm'),('/home/user/Filmler','@KOK@/kod')): s=s.replace(a,b)
    s=s.encode('ascii','replace').decode()
    if hed.endswith('motor.py'):
        a="json.dump(k,open(O+'/kam.json','w')); "; assert a in s; s=s.replace(a,a.replace('open(O+','open(O+')+"import gpuac; gpuac.ac(s); "); a='bpy.ops.render.render(); im='; assert s.count(a)==1; s=s.replace(a,'_t=time.time(); bpy.ops.render.render(); gpuac.dinlen(time.time()-_t); im=')
    if hed.endswith('ara.py'): s="import sys,os; sys.path.insert(0,'@KOK@/pylib')\n"+s.replace("'@KOK@/shm/splat.so'","'@KOK@/shm/splat'+('.dll' if os.name=='nt' else '.so')").replace("'@KOK@/shm/su2.so'","'@KOK@/shm/su2'+('.dll' if os.name=='nt' else '.so')").replace("['ffmpeg',","[os.environ.get('FFMPEG','ffmpeg'),")
    os.makedirs(os.path.dirname(hed),exist_ok=True); open(hed,'w',newline='\n').write(s)
for f in 'ana motor orman set_ esya canli sahne sahne2 sahne3 sahne4 sahne5 sahne6 sahne7 sahne8 sahne9 pus ara plan kit_ek'.split():
    if os.path.exists(f'{F}/taiga1/{f}.py'): kod(f'{F}/taiga1/{f}.py',f'{P}/kod/taiga1/{f}.py')
kod(G+'/gpuac.py',P+'/kod/taiga1/gpuac.py'); kod(F+'/door1/fener.py',P+'/kod/door1/fener.py'); kod(F+'/ball1/kit.py',P+'/kod/ball1/kit.py')
yz={3:4,4:5,5:6,6:8,8:12}; IS=[dict(ad=c['ad'],T=round(c['b']-c['a']+.12,2),rf=yz.get(c['rf'],c['rf']),sic=2 if c['ad'] in DIS else 3,dik=False,sira=k) for k,c in enumerate(cekim()) if c['tur']=='s']; RF={c['ad']:c.get('rf') for c in cekim()}
IS+=[dict(ad=a,T=t,rf=yz.get(kp.RFS.get(a) or RF.get(a) or 4,8),sic=2 if a in DIS or a.startswith('kk') else 3,dik=True,sira=k) for k,(a,t) in enumerate(kp.sahneler().items())]; json.dump(IS,open(P+'/is.json','w'),indent=0)
for f in ('kur.py','gpu_isci.py'): shutil.copy(f'{G}/{f}',P)
n=lambda i:int(-(-i['T']*i['rf']//1))+1; print(len(IS),'sahne',sum(n(i) for i in IS if not i['dik']),'+',sum(n(i) for i in IS if i['dik']),'kare'); print(subprocess.run(f"grep -rn '/dev/shm\\|/home/user' {P}/kod | cut -c1-200 | head",shell=True,capture_output=True,text=True).stdout or 'yol temiz')
