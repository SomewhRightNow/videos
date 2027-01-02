"""Profesyonel dikey kapaklar (IG 1080x1920): python3 kapak3.py -> $O/kapak_pro_A.jpg (yazı ayakkabının arkasında) , kapak_pro_B.jpg (kule + şehir)"""
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
O=os.environ.get('O','/tmp/claude-0/s/785881050587/scratchpad/eyfel/'); K='/home/user/Filmler/kanal4/swing1/son3/%05d.jpg'; FD='/home/user/Filmler/fonts/'; W,H=1080,1920
fn=lambda n,z:ImageFont.truetype(FD+n,z)
def al(k,x,y,w): g=cv2.imread(K%k)[:, :, ::-1]; h=round(w*H/W); return cv2.resize(g[y:y+h,x:x+w].copy(),(W,H),interpolation=cv2.INTER_LANCZOS4)
def renk(g,ust,guc=1.):  # sinema rengi: sıcak ışık, soğuk gölge, kenar karartma
    a=g.astype(np.float32)/255; L=a.mean(2,keepdims=True); a=a*(1+.0*L); a=np.clip(a,0,1); a=a+(a*a*(3-2*a)-a)*.55*guc
    a=L*-.12+a*1.12+np.where(L>.5,(L-.5)*np.array([.05,.02,-.03]),(L-.5)*np.array([.07,.0,-.08]))
    b=np.clip((a[...,2]-a[...,0])*3,0,1)[...,None]; a=a+b*np.array([-.07,-.01,.06])*(L>.45); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.42*np.clip(((xx/W-.5)**2*1.5+(yy/H-.48)**2*1.7)*1.5,0,1); a*=v[...,None]
    a*=(1-ust*np.clip(1-yy/620,0,1))[...,None]; a*=(1-.55*np.clip((yy-1330)/590,0,1))[...,None]; return (np.clip(a,0,1)*255).astype(np.uint8)
def golge(im,ciz,b=18,g=.55):
    m=Image.new('L',(W,H),0); ciz(ImageDraw.Draw(m),255); s=m.filter(ImageFilter.GaussianBlur(b)).point(lambda v:int(v*g)); im.paste((6,10,20),(0,6),s)
def aralik(d,cx,y,t,f,r,a):  # harf aralıklı küçük yazı
    w=sum(d.textlength(c,font=f) for c in t)+a*(len(t)-1); x=cx-w/2
    for c in t: d.text((x,y),c,font=f,fill=r,anchor='lm'); x+=d.textlength(c,font=f)+a
    return w
def A():
    g=al(87,110,20,1220); im=Image.fromarray(renk(g,.12)); S=Image.fromarray(renk(g,.12)); roi=(200,590,680,520)
    x,y,w,h=roi; p=g[y:y+h,x:x+w,::-1].copy(); hs=cv2.cvtColor(p,cv2.COLOR_BGR2HSV); koyu=(hs[...,2]<150)|(hs[...,1]>135)
    m=np.full((h,w),cv2.GC_BGD,np.uint8); k=cv2.morphologyEx(koyu.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); n,lb,st,_=cv2.connectedComponentsWithStats(k); k=np.isin(lb,[i for i in range(1,n) if st[i,4]>4000]).astype(np.uint8)
    m[cv2.dilate(k,np.ones((27,27)))>0]=cv2.GC_PR_FGD; m[cv2.erode(k,np.ones((5,5)))>0]=cv2.GC_FGD; cv2.grabCut(p,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    f=np.isin(m,[1,3]).astype(np.uint8)*255; f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((7,7))); n,lb,st,_=cv2.connectedComponentsWithStats(f); f=(np.isin(lb,[i for i in range(1,n) if st[i,4]>8000])*255).astype(np.uint8); M=np.zeros((H,W),np.uint8); M[y:y+h,x:x+w]=f; M=cv2.GaussianBlur(M,(0,0),1.1)
    def c(d,r): d.text((540,385),'HOW',font=fn('Anton-Regular.ttf',235),fill=r,anchor='mm'); d.text((540,672),'HIGH?',font=fn('Anton-Regular.ttf',355),fill=r,anchor='mm')
    golge(im,c,26,.30); d=ImageDraw.Draw(im); d.text((540,385),'HOW',font=fn('Anton-Regular.ttf',235),fill=(255,255,255),anchor='mm'); d.text((540,672),'HIGH?',font=fn('Anton-Regular.ttf',355),fill=(255,200,40),anchor='mm')
    im.paste(S,(0,0),Image.fromarray(M)); return im,M
def B():
    g=al(745,0,0,1440); im=Image.fromarray(renk(g,.1,1.1)); 
    def c(d,r): d.text((540,1330),'HOW HIGH?',font=fn('Anton-Regular.ttf',228),fill=r,anchor='mm')
    golge(im,c,30,.8); d=ImageDraw.Draw(im); t='HOW HIGH'; f=fn('Anton-Regular.ttf',228); w=d.textlength('HOW HIGH?',font=f); d.text((540-w/2,1330),t,font=f,fill=(255,255,255),anchor='lm'); d.text((540+w/2,1330),'?',font=f,fill=(255,200,40),anchor='rm')
    aralik(d,540,1150,'EIFFEL TOWER SWING',fn('Outfit-Bold.ttf',40),(255,255,255),9); d.rectangle((490,1495,590,1501),fill=(255,200,40)); return im
if __name__=='__main__':
    a,m=A(); a.save(O+'kapak_pro_A.jpg',quality=95,subsampling=0); b=B(); b.save(O+'kapak_pro_B.jpg',quality=95,subsampling=0)
    o=Image.new('RGB',(2160,1920)); o.paste(a,(0,0)); o.paste(b,(1080,0)); o.resize((1620,1440),3).save('/dev/shm/sal/m.png')
