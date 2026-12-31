"""birles.py : ucak katmani (8 kare/sn + hareket vektoru) -> 24 kare; gercek/hazir bulut zemini uzerine. kareler(ad) -> 2560x1440 bgr"""
import cv2,numpy as np,OpenEXR,sys,subprocess
sys.path.insert(0,'/home/user/Filmler/kanal4/nhfilm'); from cekimler import C,F,ADIM
W,H=2560,1440; P='/dev/shm/uf/p'; G=np.stack(np.meshgrid(np.arange(1600,dtype=np.float32),np.arange(900,dtype=np.float32)),-1)
def oku(ad,f):
    y=f'{P}/{ad}/{f:04d}'; a=cv2.imread(y+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32); al=a[...,3:]/255; a[...,:3]*=al; ch={c:v for p in OpenEXR.File(y+'.exr',separate_channels=True).parts for c,v in p.channels.items()}; k=[c for c in ch if '.Vector.' in c]; g=lambda e:next(ch[c].pixels for c in k if c.endswith(e)).astype(np.float32)
    s=np.stack([g('Z'),-g('W')],-1); m=(al[...,0]>.5).astype(np.float32); s=np.nan_to_num(s)*m[...,None]
    b,w=s,m                                                        # vektoru arka plana dogru yay
    for r in(5,15,45): B=cv2.blur(b,(r,r)); Q=cv2.blur(w,(r,r)); s=np.where((m>0)[...,None],s,np.where((Q>1e-3)[...,None],B/np.maximum(Q,1e-3)[...,None],s)); m=np.maximum(m,(Q>1e-3).astype(np.float32)); b,w=s*m[...,None],m
    return a,s
def ara(A,B,k):                                                    # A: (goruntu, sonraki kareye vektor)
    if not k: return A[0]
    u=k/ADIM; v=A[1]*ADIM; x=cv2.remap(A[0],G-v*u,None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); z=cv2.remap(B[0],G+v*(1-u),None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return x*(1-u)+z*u
def zemin(c,n,t0=0):
    i,b,*q=c['zemin']; q=q[0] if q else {}; z=q.get('zum',1.06); p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(b+t0),'-i',f'/dev/shm/uf/v/{i}.mp4','-vf',f"{'hflip,' if q.get('ters') else ''}setpts={1/q.get('hiz',1.)}*PTS,fps={F},scale={int(W*z)//2*2}:-2:flags=lanczos,crop={W}:{H}:(iw-{W})*{q.get('ox',.5)}:(ih-{H})*{q.get('oy',.5)},{q.get('vf','null')},format=bgr24",'-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3); s=None
    for _ in range(n):
        b=p.stdout.read(W*H*3); s=np.frombuffer(b,np.uint8).reshape(H,W,3) if len(b)==W*H*3 else s; yield s
    p.stdout.close(); p.wait()
def koy(z,a,c,seed=0):
    a=np.clip(cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4),0,255); al=a[...,3:]/255; al=np.clip(al,0,1); g=np.minimum(a[...,:3],255*al); z=z.astype(np.float32); bl=cv2.resize(cv2.GaussianBlur(cv2.resize(z,(320,180),interpolation=cv2.INTER_AREA),(0,0),14),(W,H)); ic=cv2.erode(al,np.ones((3,3))).reshape(H,W,1); ke=np.clip(al-cv2.GaussianBlur(ic,(0,0),5)[...,None],0,1)
    g=g*(1-c.get('pus',.05))+bl*al*c.get('pus',.05); g=g+bl*ke*c.get('kenar',.22)                                   # hava pusu + zemin isiginin kenara sizmasi
    o=z*(1-al)+g; pa=np.maximum(g-205,0); pa=cv2.resize(cv2.GaussianBlur(cv2.resize(pa,(640,360),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)); return np.clip(o+pa*1.3,0,255).astype(np.uint8)
def kareler(ad,k0=0,k1=None):
    c=C[ad]; n=round(c['sn']*F); k1=k1 or n; A=B=None; fa=-1
    for k,z in zip(range(k0,k1),zemin(c,k1-k0,k0/F)):
        f=k//ADIM*ADIM
        if f!=fa: A=B if B is not None and fa==f-ADIM else oku(ad,f); B=oku(ad,f+ADIM); fa=f
        yield k,koy(z,ara(A,B,k-f),c)
def tek(ad,f): c=C[ad]; z=next(zemin(c,1,f/F)); a=cv2.imread(f'{P}/{ad}/{f:04d}.png',cv2.IMREAD_UNCHANGED).astype(np.float32); a[...,:3]*=a[...,3:]/255; return koy(z,a,c)
if __name__=='__main__':
    I=[cv2.resize(tek(*(q.split(':')[0],int(float(q.split(':')[1])*F))),(1280,720),interpolation=cv2.INTER_AREA) for q in sys.argv[1:]]; I+=[I[0]*0]*(len(I)%2); cv2.imwrite('/dev/shm/uf/k/b.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
