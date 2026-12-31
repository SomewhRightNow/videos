# gpu_isci.py [dene] : filmin EKSIK sahnelerini sondan basa cizer (tek Blender, kareler arasi dinlenme) -> ara kareler -> mp4 -> gpu-taiga1 dali
import sys,os,json,subprocess,glob,time,shutil
DINLEN=float(os.environ.get('DINLEN','0.6'))                     # her kareden sonra kare suresinin bu kati kadar bekle (kart yorulmasin)
ORNEK=os.environ.get('SPP','14'); KOK=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); C=KOK+'/cikti'; WIN=os.name=='nt'; BL=os.environ.get('BLENDER',KOK+'/blender/blender.exe'); GIZLI=dict(creationflags=0x08004000) if WIN else {}   # pencere acma + dusuk oncelik
sys.path.insert(0,KOK+'/pylib'); import imageio_ffmpeg; FF=imageio_ffmpeg.get_ffmpeg_exe()
def yaz(*a):
    s=time.strftime('%d.%m %H:%M:%S ')+' '.join(map(str,a)); print(s,flush=True); open(KOK+'/gunluk.txt','a',encoding='utf-8').write(s+'\n')
def git(*a,d=C): return subprocess.run(['git','-C',d,*a],capture_output=True,text=True,encoding='utf-8',errors='replace')
def durum():                                                      # bulutun bitirdikleri + su an cizdikleri + yeniden istenenler
    git('fetch','--depth','1','origin','+taiga1-durum:refs/remotes/origin/taiga1-durum'); o=[]
    for f in ('biten.txt','simdi.txt','yeniden.txt'): r=git('show','origin/taiga1-durum:'+f); o.append(set(r.stdout.split()) if r.returncode==0 else set())
    return o
yol=lambda i:('sd/' if i['dik'] else 's/')+i['ad']+'.mp4'; anah=lambda i:('sd/' if i['dik'] else 's/')+i['ad']
def gonder(i,sonra):
    os.makedirs(C+'/'+os.path.dirname(yol(i)),exist_ok=True); shutil.copy(KOK+'/shm/'+yol(i),C+'/'+yol(i)); open(C+'/pc.txt','w').write((sonra or '-')+'\n'); git('add','-A'); git('commit','-m','gpu '+anah(i))
    for k in range(3):
        r=git('push','origin','HEAD:gpu-taiga1')
        if r.returncode==0: return True
        time.sleep(10); git('pull','--rebase','origin','gpu-taiga1')
    yaz('GONDERILEMEDI (sonraki sahnede yeniden denenir):',r.stderr[-300:]); return False
def ortam(i,**k): return dict(os.environ,INCE='1',SPP=ORNEK,SIC=str(i['sic']),RF=str(i['rf']),TH=str(max(2,(os.cpu_count() or 8)//2)),OMP_NUM_THREADS='4',DINLEN=str(DINLEN),FFMPEG=FF,PYTHONUTF8='1',**({'DIK':'1','KOP':'.745'} if i['dik'] else {}),**k)
def ciz(i,**k):
    with open(KOK+f"/shm/{'sd' if i['dik'] else 's'}/{i['ad']}.log",'a') as l: return subprocess.run([BL,'-b','--factory-startup','--python',KOK+'/kod/taiga1/ana.py','--',i['ad'],str(i['T'])],env=ortam(i,**k),stdin=subprocess.DEVNULL,stdout=l,stderr=subprocess.STDOUT,**GIZLI).returncode
IS=json.load(open(KOK+'/is.json'))
if sys.argv[1:]==['dene']:
    i=dict(next(x for x in IS if x['ad']=='n7' and not x['dik'])); t=time.time(); D=KOK+'/shm/s/n7'; shutil.rmtree(D,ignore_errors=True); rc=ciz(i,TEK='2'); P=glob.glob(D+'/*.png'); L=open(KOK+'/shm/s/n7.log',encoding='utf-8',errors='replace').read()[-2500:]
    if rc==7 or not P: print(L); sys.exit('DENEME OLMADI: yukaridaki satirlara bak (EKRAN KARTI YOK yaziyorsa surucu guncellenmeli)')
    import cv2; g=cv2.imread(P[0]); cv2.imwrite(KOK+'/shm/deneme.png',g); print([s for s in L.splitlines() if 'KART' in s or 'KARE' in s]); yaz('DENEME TAMAM, toplam',round(time.time()-t),'sn, ortalama parlaklik',round(float(g.mean()),1),'(5-90 arasi olmali)'); shutil.rmtree(D,ignore_errors=True); sys.exit()
atla={}
while True:
    if os.path.exists(KOK+'/dur.txt'): yaz('dur.txt var, duruldu'); break
    bit,sim,yen=durum(); H=[i for i in IS if atla.get(anah(i),0)<2 and not os.path.exists(C+'/'+yol(i)) and (anah(i) not in bit|sim or anah(i) in yen)]; H.sort(key=lambda i:(i['dik'],anah(i) in yen,-i['sira']))
    if not H: yaz('HEPSI BITTI' if not atla else 'BITTI, cizilemeyenler: '+' '.join(atla)); break
    i=H[0]; ad=i['ad']; A='sd' if i['dik'] else 's'; D=f'{KOK}/shm/{A}/{ad}'; n=int(-(-i['T']*i['rf']//1))+1; t=time.time(); yaz('basladi',anah(i),n,'kare, kalan sahne',len(H)); rc=0
    for d in range(3):
        rc=ciz(i)
        if rc==7: sys.exit(yaz('EKRAN KARTI GORULMUYOR, surucuye bak') or 7)
        if len(glob.glob(D+'/[0-9]*.exr'))>=n: break
    t1=time.time(); r=subprocess.run([sys.executable,KOK+'/kod/taiga1/ara.py',ad,str(i['T'])],env=ortam(i),capture_output=True,text=True,encoding='utf-8',errors='replace',**GIZLI)
    if os.path.exists(D+'.mp4') and 'ARA' in r.stdout:
        shutil.rmtree(D,ignore_errors=True); s=gonder(i,anah(H[1]) if len(H)>1 else None); yaz('bitti',anah(i),'cizim',round(t1-t),'sn (kare basina',round((t1-t)/n,1),') ara',round(time.time()-t1),'sn','gonderildi' if s else 'BEKLIYOR')
    else: atla[anah(i)]=atla.get(anah(i),0)+1; yaz('HATA',anah(i),r.stderr[-400:],open(f'{D}.log',encoding='utf-8',errors='replace').read()[-600:])
    time.sleep(10)
