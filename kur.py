# kur.py : paketi C:\Filmler\taiga altina kurar (yeniden calistirilabilir, eksigi tamamlar)
import sys,os,tarfile,glob,subprocess,urllib.request,zipfile,shutil,io,time
KOK=os.environ.get('TAIGA_KOK','C:/Filmler/taiga').replace('\\','/').rstrip('/'); P=os.path.dirname(os.path.abspath(__file__)); WIN=os.name=='nt'; os.makedirs(KOK,exist_ok=True)
def yaz(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
class Parca(io.RawIOBase):                                       # veri.tar.xz.00, .01 ... tek akis gibi
    def __init__(s,F): s.F=list(F); s.f=None
    def readable(s): return True
    def readinto(s,b):
        while 1:
            if s.f is None:
                if not s.F: return 0
                s.f=open(s.F.pop(0),'rb')
            n=s.f.readinto(b)
            if n: return n
            s.f.close(); s.f=None
if not os.path.exists(KOK+'/shm/TAMAM'):
    F=sorted(glob.glob(P+'/veri.tar.xz.*')); yaz('dosyalar aciliyor',len(F),'parca')
    with tarfile.open(fileobj=io.BufferedReader(Parca(F),1<<20),mode='r|xz') as t: t.extractall(KOK,filter='data')
    open(KOK+'/shm/TAMAM','w').close()
shutil.rmtree(KOK+'/kod',ignore_errors=True)
for d,_,fs in os.walk(P+'/kod'):
    for f in fs:
        h=KOK+'/kod/'+os.path.relpath(os.path.join(d,f),P+'/kod').replace('\\','/'); os.makedirs(os.path.dirname(h),exist_ok=True); open(h,'w',encoding='utf-8',newline='\n').write(open(os.path.join(d,f),encoding='utf-8').read().replace('@KOK@',KOK))
for f in ('gpu_isci.py','is.json'): shutil.copy(P+'/'+f,KOK+'/'+f)
for f in glob.glob(P+'/*.dll')+glob.glob(P+'/*.so'): shutil.copy(f,KOK+'/shm/')
for d in ('s','sd','k','d'): os.makedirs(KOK+'/shm/'+d,exist_ok=True)
if not os.path.exists(KOK+'/pylib/TAMAM'):
    yaz('kutuphaneler'); subprocess.run([sys.executable,'-m','pip','install','--upgrade','--target',KOK+'/pylib','numpy','opencv-python-headless','OpenEXR','imageio-ffmpeg'],check=True); open(KOK+'/pylib/TAMAM','w').close()
if WIN and not os.path.exists(KOK+'/blender/blender.exe'):
    z=KOK+'/blender.zip'; yaz('Blender 5.2.5 indiriliyor (406 MB)'); subprocess.run(['curl.exe','-L','-C','-','--retry','5','-o',z,'https://download.blender.org/release/Blender5.2/blender-5.2.5-windows-x64.zip'],check=True)
    with zipfile.ZipFile(z) as q: q.extractall(KOK)
    os.rename(KOK+'/blender-5.2.5-windows-x64',KOK+'/blender'); os.remove(z)
C=KOK+'/cikti'
if not os.path.exists(C+'/.git'): yaz('cikti dali'); subprocess.run(['git','clone','-b','gpu-taiga1','--single-branch',os.environ.get('TAIGA_DEPO','https://github.com/SomewhRightNow/videos'),C],check=True)
subprocess.run(['git','-C',C,'config','user.name','gpu-isci']); subprocess.run(['git','-C',C,'config','user.email','gpu@localhost'])
yaz('KURULDU',KOK)
