"""Otto kanal kimliği (sinema afişi): arka = a_banner.png (arka.py), önde Otto = s3.png (stud.py SINEMA=1). Çıktı out/."""
import numpy as np,os,cv2; from PIL import Image,ImageDraw,ImageFont,ImageFilter
C='/home/user/Filmler/kanal4/rider/out/'; os.makedirs(C,exist_ok=True); F='/home/user/Filmler/fonts/'; W,H=2560,1440; G='/dev/shm/swing2/'
def renk(a,g=1.):   # sinema rengi: sıcak ışık, mavi-yeşil gölge, kontrast
    a=a.astype('f4')/255; L=a.mean(2,keepdims=True); a=a+(a*a*(3-2*a)-a)*.5*g; a=L+(a-L)*1.16; return np.clip(a+np.where(L>.5,(L-.5)*np.array([.10,.02,-.10]),(L-.5)*np.array([.06,-.02,-.10]))*g,0,1)
def isima(a,e=.72,s=60,g=.35): b=cv2.GaussianBlur(np.clip(a-e,0,1)/(1-e),(0,0),s).astype('f4'); return 1-(1-a)*(1-np.clip(b*g*np.array([1,.72,.45],'f4'),0,1))
sx,sy=(W-1546)//2,(H-423)//2; bg=np.asarray(Image.open(G+'a_genis.png').convert('RGB').resize((2918,1641),Image.LANCZOS).crop((0,102,W,102+H))); yy,xx=np.mgrid[0:H,0:W].astype('f4'); ot=Image.open(G+'s3.png').convert('RGBA')
def yerlestir(zem,o,x,y,oran):
    o=o.resize((round(o.width*oran),round(o.height*oran)),Image.LANCZOS); t=np.zeros((*zem.shape[:2],4),'f4'); oa=np.asarray(o).astype('f4')/255; oa[...,:3]=renk(oa[...,:3]*255,.55); h,w=zem.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(w,x+o.width),min(h,y+o.height); t[y0:y1,x0:x1]=oa[y0-y:y1-y,x0-x:x1-x]; return zem*(1-t[...,3:])+t[...,:3]*t[...,3:]
# GEZGİN zemini: gerçek bulut denizi (Mixkit 10150) + bulutlardan yükselen simge yapılar (simge.py)
from scipy.ndimage import gaussian_filter1d
OL=float(os.environ.get('OL','1.72')); g0=cv2.cvtColor(cv2.imread('/dev/shm/bulut/b4.png'),cv2.COLOR_BGR2RGB); gw=int(W*OL); gh=int(H*OL); g0=cv2.resize(g0,(gw,gh),interpolation=cv2.INTER_AREA if g0.shape[1]>gw else cv2.INTER_CUBIC); X0=int(.51*gw)-1330; DY=10
g1=cv2.copyMakeBorder(g0[:H,X0:X0+W],DY,0,0,0,cv2.BORDER_REPLICATE)[:H]; uf=int(.335*gh)+DY; B=g1.astype('f4')/255
sat=np.clip((yy-DY-8)/1,0,1)   # kaynak üst kenar şeridi
B[:DY+14]=B[DY+14:DY+15]
L=(B*np.array([.35,.5,.15],'f4')).sum(2,keepdims=True); t_=np.clip((uf+15-yy)/uf,0,1)[...,None]; gu=np.exp(-((xx-1335)/620)**2-((yy-uf+150)/330)**2)[...,None]   # gök: lacivert-mor -> şeftali -> altın
gok=np.array([.96,.55,.30],'f4')*(1-t_)+np.array([.20,.24,.40],'f4')*t_; gok=gok*(1-t_*(1-t_)*.25)+np.array([.55,.30,.10],'f4')*gu*.62; gok=np.clip(gok,0,1)
gm=np.clip((uf-8-yy)/16,0,1)[...,None]; cl=L+(B-L)*.72; cl=cl*np.array([1.0,.92,.98],'f4'); B=gok*gm+np.clip(cl,0,1)*(1-gm); B=B.astype('f4'); print('ufuk',uf)
def simge(ad,cx,taban,boy,pus=.30):
    global B
    a=Image.open(f'{G}sm/{ad}.png'); a=a.crop(a.getchannel('A').getbbox()); k=boy/a.height; a=a.resize((max(1,round(a.width*k)),boy),Image.LANCZOS); q=np.asarray(a).astype('f4')/255; x=int(cx-a.width/2); y0=int(taban-boy); xa,xb=max(0,x),min(W,x+a.width); ya,yb=max(0,y0),min(H,taban); q=q[ya-y0:yb-y0,xa-x:xb-x]; z=B[ya:yb,xa:xb]; c=q[...,:3]*np.array([.62,.50,.52]); c=c*(1-pus)+z*pus*.92; B[ya:yb,xa:xb]=z*(1-q[...,3:])+c*q[...,3:]
E0=B.copy()
for q in eval(os.environ.get('SIM',"[('burj',1262,UF+64,352,.30),('eyfel',1435,UF+74,300,.20),('gg',105,UF+60,300,.34),('piramit',2350,UF+52,170,.38)]").replace('UF','uf')): simge(*q)
rg=np.random.default_rng(4); hat=uf+30+gaussian_filter1d(rg.normal(0,1,W),38)*150+gaussian_filter1d(rg.normal(0,1,W),11)*26; m_=np.clip((yy-hat[None])/26+.5,0,1)[...,None]; m_=m_*m_*(3-2*m_); pu=np.clip(1-np.abs(yy-(hat[None]+4))/46,0,1)[...,None]*.30; B=B*(1-m_)+E0*m_; B=B*(1-pu)+np.array([.98,.66,.46],'f4')*pu*.75+E0*pu*.25
sol=np.clip(1-(xx-300)/1250,0,1); B=B*(1-.34*sol*sol*(3-2*sol))[...,None]; B*=(1-.30*np.clip((yy-980)/460,0,1))[...,None]; B=isima(np.clip(B,0,1).astype('f4'),.80,50,.22)
on=Image.open(G+'s4.png').convert('RGBA'); bx=on.getchannel('A').point(lambda v:255*(v>20)).getbbox(); ok=(H-(sy+26))/(on.height-bx[1]); B=yerlestir(B,on,round(1770-(bx[0]+bx[2])/2*ok),round(sy+26-bx[1]*ok),ok)   # saç tepesi şeridin 26 px altında; B=np.clip(B,0,1)
rg=np.random.default_rng(1); B+=(rg.normal(0,1,(H,W,1))*.010).astype('f4'); B=Image.fromarray((np.clip(B,0,1)*255).astype('u1'))
f1=ImageFont.truetype(F+'Anton-Regular.ttf',int(os.environ.get('PT','200'))); f2=ImageFont.truetype(F+'Outfit-Bold.ttf',int(os.environ.get('PT2','50')))
AD,ALT=os.environ.get('AD','HOW FAR'),os.environ.get('ALT','WOULD YOU GO?'); M=Image.new('L',(W,H),0); d=ImageDraw.Draw(M); x0=sx+40; b=f1.getbbox(AD); bw=b[2]-b[0]; bh=b[3]-b[1]; y1=sy+62; d.text((x0-b[0],y1-b[1]),AD,font=f1,fill=255); cw=[d.textlength(c,font=f2) for c in ALT]; ar=(bw-sum(cw))/max(1,len(ALT)-1); x=x0; y2=y1+bh+18
for c,w in zip(ALT,cw): d.text((x,y2),c,font=f2,fill=255); x+=w+ar
B.paste((40,14,10),(0,5),M.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.55))); B.paste((255,252,246),(0,0),M); print('harf aralığı',round(ar,1)); B.save(C+'banner_2560x1440.png'); t=B.crop((sx,sy,sx+1546,sy+423)); t.save(C+'telefon.jpg',quality=92)
n=800; P=cv2.resize(renk(bg)[40:900,830:1690],(n,n)); P=cv2.GaussianBlur(P,(0,0),14); v=np.clip((np.mgrid[0:n,0:n][0]/n),0,1)[...,None]; P=P*.25+.75*(np.array([.07,.17,.31])*(1-v)+np.array([.93,.47,.17])*v); P=P.astype('f4'); o2=ot; k=n/(o2.height*.52); P=yerlestir(P,o2,round(n/2-o2.width*k/2),round(o2.height*k*.012),k); d2=np.hypot(*(np.mgrid[0:n,0:n]/n-.5)); P*=(1-.35*np.clip((d2-.33)/.25,0,1))[...,None]; P=Image.fromarray((np.clip(P,0,1)*255).astype('u1')); P.save(C+'profil_800.png')
m=Image.new('L',(n,n),0); ImageDraw.Draw(m).ellipse((0,0,n-1,n-1),fill=255); o=Image.new('RGB',(1600,900),(15,15,15)); o.paste(t.resize((1600,438)),(0,0)); pr=Image.new('RGB',(n,n),(15,15,15)); pr.paste(P,(0,0),m); xx=40
for k in(400,160,88,48): o.paste(pr.resize((k,k),Image.LANCZOS),(xx,470)); xx+=k+40
o.paste(B.resize((680,382)),(900,480)); o.save(G+'k.jpg',quality=92)
