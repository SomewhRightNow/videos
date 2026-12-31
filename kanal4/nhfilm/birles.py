"""birles.py : ucak katmani (8 kare/sn + hareket vektoru) -> 24 kare; gercek/hazir bulut zemini uzerine. kareler(ad) -> 2560x1440 bgr"""
import cv2,numpy as np,OpenEXR,sys,subprocess,numexpr as ne
ne.set_num_threads(1); cv2.setNumThreads(1)
sys.path.insert(0,'/home/user/Filmler/kanal4/nhfilm'); from cekimler import C,F,ADIM
W,H=2560,1440; P='/dev/shm/uf/p'; G=np.stack(np.meshgrid(np.arange(1600,dtype=np.float32),np.arange(900,dtype=np.float32)),-1)
def oku(ad,f):
    y=f'{P}/{ad}/{f:04d}'; a=cv2.imread(y+'.png',cv2.IMREAD_UNCHANGED).astype(np.float32); al=a[...,3:]/255; a[...,:3]*=al; ch={c:v for p in OpenEXR.File(y+'.exr',separate_channels=True).parts for c,v in p.channels.items()}; k=[c for c in ch if '.Vector.' in c]; g=lambda e:next(ch[c].pixels for c in k if c.endswith(e)).astype(np.float32)
    s=np.stack([-g('Z'),g('W')],-1); m=(al[...,0]>.5).astype(np.float32); s=np.nan_to_num(s)*m[...,None]
    if a.shape[0]!=900: q=1600/a.shape[1]; a=cv2.resize(a,(1600,900),interpolation=cv2.INTER_CUBIC); s=cv2.resize(s,(1600,900),interpolation=cv2.INTER_NEAREST)*q; m=cv2.resize(m,(1600,900),interpolation=cv2.INTER_NEAREST); al=a[...,3:]/255
    b,w=s,m                                                        # vektoru arka plana dogru yay
    for r in(5,15,45): B=cv2.blur(b,(r,r)); Q=cv2.blur(w,(r,r)); s=np.where((m>0)[...,None],s,np.where((Q>1e-3)[...,None],B/np.maximum(Q,1e-3)[...,None],s)); m=np.maximum(m,(Q>1e-3).astype(np.float32)); b,w=s*m[...,None],m
    return a,s
def ara(A,B,k,ADIM):                                                    # iki yonlu, ivmeli ara kare: hedef pikselden kaynaga sabit nokta aramasi
    if not k: return A[0]
    u=k/ADIM; R=lambda I,g: cv2.remap(I,g,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    v0,v1=A[1]*ADIM,B[1]*ADIM; w1=R(v1,G+v0); w1=R(v1,G+(v0+w1)/2); w0=R(v0,G-v1); w0=R(v0,G-(v1+w0)/2); dA=v0*u+(w1-v0)*u*u/2; q=1-u; dB=v1*q-(v1-w0)*q*q/2
    pa,pb=G-dA,G+dB
    for _ in range(4): pa=G-R(dA,pa); pb=G+R(dB,pb)
    x=cv2.remap(A[0],pa,None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); z=cv2.remap(B[0],pb,None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); t=np.clip((u-.5)*1.6+.5,0,1); return x*(1-t)+z*t
def zemin(c,n,t0=0):
    if not c['zemin']: yield from (np.zeros((H,W,3),np.uint8) for _ in range(n)); return
    i,b,*q=c['zemin']; q=q[0] if q else {}; z=q.get('zum',1.06); p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(b+t0),'-i',f'/dev/shm/uf/v/{i}.mp4','-vf',f"{'hflip,' if q.get('ters') else ''}setpts={1/q.get('hiz',1.)}*PTS,fps={F},scale={int(W*z)//2*2}:-2:flags=lanczos,crop={W}:{H}:(iw-{W})*{q.get('ox',.5)}:(ih-{H})*{q.get('oy',.5)},{q.get('vf','null')},format=bgr24",'-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3); s=None
    for _ in range(n):
        b=p.stdout.read(W*H*3); s=np.frombuffer(b,np.uint8).reshape(H,W,3) if len(b)==W*H*3 else s; yield s
    p.stdout.close(); p.wait()
def yansi(z,a,su,t):                                                # gercek denizin ustune geminin titrek yansimasi
    y0=int(su*900); h=900-y0; y,x=np.mgrid[0:h,0:1600].astype(np.float32); k=y/h; mx=x+(2+9*k)*np.sin(y*.55+t*5)+(1+5*k)*np.sin(y*.21-t*3.1); my=y0-1-y*1.25+3*np.sin(y*.8+t*6); r=cv2.remap(a,mx,my,cv2.INTER_LINEAR,borderValue=0); r=cv2.GaussianBlur(r,(0,0),2.2); al=r[...,3:]/255*.62*(1-k[...,None])**.8
    B=np.zeros((900,1600,4),np.float32); B[y0:,:,:3]=r[...,:3]/255*al*90; B[y0:,:,3:]=al; B=cv2.resize(B,(W,H)); return np.clip(z*(1-B[...,3:])+B[...,:3],0,255).astype(np.uint8)
def koy(z,a,c,t=0.):
    if c.get('su'): z=yansi(z,a,c['su'],t)
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4); al=np.clip(a[...,3]*(1/255),0,1); g=a[...,:3]; bl=cv2.resize(cv2.GaussianBlur(cv2.resize(z,(320,180),interpolation=cv2.INTER_AREA),(0,0),14),(W,H)).astype(np.float32)
    ka=cv2.resize(al,(W//2,H//2),interpolation=cv2.INTER_AREA); ke=np.clip(ka-cv2.GaussianBlur(cv2.erode(ka,np.ones((3,3))),(0,0),2.5),0,1); ke=cv2.resize(ke,(W,H)); al=al[...,None]; ke=ke[...,None]; pus=np.float32(c.get('pus',.05)); ken=np.float32(c.get('kenar',.22)); b0=np.float32(0); b2=np.float32(255); b1=np.float32(1)
    g=ne.evaluate('where(g<b0,b0,where(g>b2*al,b2*al,g))*(b1-pus)+bl*al*(pus+ke*ken)')                                   # hava pusu + zemin isiginin kenara sizmasi
    pa=np.maximum(cv2.resize(g,(640,360),interpolation=cv2.INTER_AREA)-205,0); pa=cv2.resize(cv2.GaussianBlur(pa,(0,0),7),(W,H)); k13=np.float32(1.3)
    return ne.evaluate('where(z*(b1-al)+g+pa*k13>b2,b2,z*(b1-al)+g+pa*k13)').astype(np.uint8)
def kareler(ad,k0=0,k1=None):
    c=C[ad]; ADIM=c.get('adim',4); n=round(c['sn']*F); k1=k1 or n; A=B=None; fa=-1
    for k,z in zip(range(k0,k1),zemin(c,k1-k0,k0/F)):
        f=k//ADIM*ADIM
        if f!=fa: A=B if B is not None and fa==f-ADIM else oku(ad,f); B=oku(ad,f+ADIM); fa=f
        yield k,koy(z,ara(A,B,k-f,ADIM),c,k/F)
def tek(ad,f): c=C[ad]; z=next(zemin(c,1,f/F)); a=cv2.imread(f'{P}/{ad}/{f:04d}.png',cv2.IMREAD_UNCHANGED).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(1600,900),interpolation=cv2.INTER_CUBIC); return koy(z,a,c,f/F)
if __name__=='__main__':
    I=[cv2.resize(tek(*(q.split(':')[0],int(float(q.split(':')[1])*F))),(1280,720),interpolation=cv2.INTER_AREA) for q in sys.argv[1:]]; I+=[I[0]*0]*(len(I)%2); cv2.imwrite('/dev/shm/uf/k/b.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
