"""YUFFLO banner v3 (film afişi): gök = Poly Haven kloppenheim_06 (CC0, 8K), bulut denizi = Mixkit 10150 x4 (sr), harfler = harf.py, yapılar = simge.py, Yufflo = s4.png. Çıktı out/banner_2560x1440.png + telefon.jpg"""
import numpy as np,cv2,sys; from PIL import Image; from scipy.ndimage import gaussian_filter1d
G='/dev/shm/swing2/'; BU='/dev/shm/bulut/'; C='/home/user/Filmler/kanal4/rider/out/'; W,H=2560,1440; SX,SY,SW,SH=507,508,1546,423; UF=768; GX,GY=1490,712
yy,xx=np.mgrid[0:H,0:W].astype('f4'); rg=np.random.default_rng(4); im=lambda p:cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype('f4')/255; bl=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
# gök: güneş GX,GY'de, düz mercek izdüşümü
p=im(BU+'f/kloppenheim_06_puresky.jpg'); h,w=p.shape[:2]; a=p[int(.45*h):int(.505*h),int(.55*w):int(.66*w)]; s=bl(a[...,0]-a[...,2]*.9,9); iy,ix=np.unravel_index(s.argmax(),s.shape); su=ix+int(.55*w); f=1750.; lon=np.arctan((xx-GX)/f); lat=np.arctan((UF+6-yy)/np.hypot(f,xx-GX)); g=cv2.remap(p,(su+lon/(2*np.pi)*w).astype('f4'),np.clip(h*.497-lat/np.pi*h,0,h-1).astype('f4'),cv2.INTER_CUBIC); g=np.clip(g,0,1)
L=(g*np.array([.45,.4,.15])).sum(2,keepdims=True); t=np.clip((UF-yy)/UF,0,1)[...,None]; d=np.hypot((xx-GX)/1.5,yy-GY)[...,None]
taban=np.array([.98,.50,.25])*(1-t)**1.6+np.array([.15,.22,.42])*(1-(1-t)**1.6); ayrinti=np.clip((L-bl(L[...,0],70)[...,None])*1.9,-.5,.6)*np.clip((UF-34-yy)/70,0,1)[...,None]; mavi=np.clip((g[...,2:]-g[...,:1])*2.2,0,1)
S=taban*(.62+.75*np.clip(L-.45,0,.5))+ayrinti*(np.array([1.,.62,.42])*(1-t)+np.array([.95,.66,.60])*t)*.95+(1-mavi)*.10*np.array([1,.55,.40]); S+=np.exp(-(d/260)**2)*np.array([.46,.30,.15])+np.exp(-d/420)*np.array([.24,.10,.03]); S=np.clip(S,0,1).astype('f4')
# bulut denizi
z=im(BU+'deniz4k.png'); k=.53; z=cv2.resize(z,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); x0=max(0,int(.515*z.shape[1])-GX); x0=min(x0,z.shape[1]-W); z=z[44:44+H-UF+20,x0:x0+W]; z=np.pad(z,((H-z.shape[0],0),(0,0),(0,0)),'edge'); Lz=z.mean(2,keepdims=True); z=Lz+(z-Lz)*.92; z=z*np.array([1.06,.94,1.0]); u=np.clip((yy-UF)/(H-UF),0,1)[...,None]; z=np.clip((z-.10)*1.32,0,1); z*=(1.12-.45*u); z+=np.exp(-((xx-GX)/430)**2-((yy-UF)/120)**2)[...,None]*np.array([.42,.20,.06]); z=np.clip(z,0,1).astype('f4')
def kes(y0,a,b,g_): hat=y0+gaussian_filter1d(rg.normal(0,1,W),38)*a+gaussian_filter1d(rg.normal(0,1,W),9)*b; m=np.clip((yy-hat[None])/g_+.5,0,1)[...,None]; return m*m*(3-2*m)
mk=kes(UF-4,40,8,22); B=S*(1-mk)+z*mk
pus=np.array([1.,.62,.38],'f4'); B+=np.exp(-((yy-UF)/34)**2)[...,None]*pus*.16
def koy(a,x,y,ton=(1,1,1),sis=0.,sar=0.,maske=None):   # a RGBA float; sis = uzaklık pusu; sar = kenara taşan arka ışık
    global B
    h_,w_=a.shape[:2]; xa,ya=max(0,x),max(0,y); xb,yb=min(W,x+w_),min(H,y+h_); q=a[ya-y:yb-y,xa-x:xb-x]; al=q[...,3:]; c=q[...,:3]*np.array(ton)
    if sis: c=c*(1-sis)+np.clip(B[ya:yb,xa:xb]*.55+pus*.42,0,1)*sis
    if sar: ic=np.clip(1-bl(al[...,0],14),0,1)[...,None]; c=c+ic*bl(B[ya:yb,xa:xb],30)*sar
    if maske is not None: al=al*(1-maske[ya:yb,xa:xb])
    B[ya:yb,xa:xb]=B[ya:yb,xa:xb]*(1-al)+c*al
def oku(p,boy=None,en=None,kirp=True):
    a=Image.open(p).convert('RGBA'); a=a.crop(a.getchannel('A').point(lambda v:255*(v>12)).getbbox()) if kirp else a; k=boy/a.height if boy else en/a.width; a=a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS); return np.asarray(a).astype('f4')/255
for ad,cx,tb,boy,ss in(('burj',1300,UF+58,300,.26),('eyfel',1440,UF+72,262,.18),('gg',170,UF+48,300,.42),('piramit',2330,UF+44,165,.44)): a=oku(f'{G}sm/{ad}.png',boy); koy(a,int(cx-a.shape[1]/2),tb-boy,(.60,.44,.46),ss,0,kes(tb-16,60,14,26))
# harfler: bulutun içinden yükselir
a=oku(G+'harf.png',en=715); hy=SY+78; print('harf',a.shape[:2],hy+a.shape[0]); al=a[...,3]; gl=np.zeros((H,W),'f4'); gl[hy:hy+a.shape[0],SX+34:SX+34+a.shape[1]]=al; B*=(1-.38*bl(np.roll(gl,(10,-10),(0,1)),26))[...,None]; mh=kes(hy+a.shape[0]-15,75,26,11); koy(a,SX+34,hy,(1.17,1.11,1.03),0,.12,mh); alt=np.exp(-((yy-(hy+a.shape[0]-22))/26)**2)[...,None]*bl(gl,18)[...,None]; B=B*(1-alt*.22)+pus*alt*.20
# güneş ışınları
pr=np.clip(B.mean(2)-.70,0,1)*(yy<UF+10)*np.exp(-(d[...,0]/700)**2); q=cv2.resize(pr,(W//4,H//4)); top=q.copy(); n=1
for i in range(1,40): M=cv2.getRotationMatrix2D((GX/4,GY/4),0,1+i*.045); top+=cv2.warpAffine(q,M,(W//4,H//4))*(1-i/40); n+=1-i/40
top=cv2.resize(top/n,(W,H)); B+=bl(top,3)[...,None]*np.array([1,.62,.30])*.85
# Yufflo
o=oku(G+'s4.png',H-(SY+24)); X=1792-o.shape[1]//2; gl=np.zeros((H,W),'f4'); gl[SY+24:SY+24+o.shape[0],X:X+o.shape[1]]=o[...,3]; B*=(1-.30*bl(gl,40))[...,None]; c=o[...,:3]; l=c.mean(2,keepdims=True); c=c+(c*c*(3-2*c)-c)*.35; o[...,:3]=np.clip(l+(c-l)*1.06,0,1); koy(o,X,SY+24,(1.05,1.0,.95),0,.34)
# havada ışık tozu + bitiş
for i in range(70):
    x,y=rg.uniform(0,W),rg.uniform(250,1250); r=rg.uniform(.8,2.6); v=rg.uniform(.10,.42)*np.exp(-np.hypot(x-GX,y-GY)/900); x1,y1=int(x),int(y)
    if gl[max(0,y1-15):y1+15,max(0,x1-15):x1+15].max()>0: continue
    q=slice(max(0,y1-12),y1+13),slice(max(0,x1-12),x1+13); B[q]+=(np.exp(-((xx[q]-x)**2+(yy[q]-y)**2)/(2*r*r))*v)[...,None]*np.array([1,.78,.50])
B=np.clip(B,0,1.3); B=1-(1-np.clip(B,0,1))*(1-np.clip(bl(np.clip(B-.74,0,1),46)*np.array([1,.70,.42])*.38,0,1)); v=np.clip((np.hypot((xx-W/2)/W,(yy-H/2)/H)-.42)/.35,0,1)[...,None]; B*=1-.32*v; B+=rg.normal(0,.007,(H,W,1)); B=Image.fromarray((np.clip(B,0,1)*255).astype('u1')); B.save(C+'banner_2560x1440.jpg',quality=95,subsampling=0); t=B.crop((SX,SY,SX+SW,SY+SH)); t.save(C+'telefon.jpg',quality=94)
o=Image.new('RGB',(1600,1350),(15,15,15)); o.paste(t.resize((1600,438),Image.LANCZOS),(0,0)); o.paste(B.resize((1600,900),Image.LANCZOS),(0,450)); o.save(G+'k.jpg',quality=92)
