"""YUFFLO SHORTS KAPAK ŞABLONU (kullanıcı 02.01: beğendiği Eyfel kapağı + kenarda Yufflo). Video karesi + küçük başlık + dev soru (Anton, ? sarı) + sarı çizgi + Yufflo.
env: KARE=video karesi, YER='EIFFEL TOWER SWING', SORU='HOW HIGH?', YUF=yufflo png, DUZ=A|B, YAN=sag|sol, CIK=çıktı"""
import sys,os; sys.path.insert(0,'/home/user/Filmler/kanal4/swing1'); import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFilter; import kapak3 as K
E=os.environ.get; W,H=1080,1920; S=(255,200,40)
def kapak(kare,yer,soru,yuf,duz='A',yan='sag'):
    g=np.asarray(Image.open(kare).convert('RGB')); h,w=g.shape[:2]; oy=float(E('OY','0')); z=float(E('ZOOM','1')); cw=int(w/z); ch=int(cw*H/W); x0=int((w-cw)*float(E('OX','.5'))); y0=int((h-ch)*oy); im=Image.fromarray(K.renk(cv2.resize(g[y0:y0+ch,x0:x0+cw].copy(),(W,H),interpolation=cv2.INTER_LANCZOS4),.1,1.1))
    ys=int(E('YS',{'A':'1290','B':'330'}[duz])); pt=228; f=K.fn('Anton-Regular.ttf',pt); t=ImageDraw.Draw(im).textlength(soru,font=f)
    if t>860: pt=int(pt*860/t); f=K.fn('Anton-Regular.ttf',pt); t=ImageDraw.Draw(im).textlength(soru,font=f)
    bx=float(E('BX','540')); K.golge(im,lambda d,r:d.text((bx,ys),soru,font=f,fill=r,anchor='mm'),30,.85); K.golge(im,lambda d,r:K.aralik(d,bx,ys-180,yer,K.fn('Outfit-Bold.ttf',40),r,9),12,.7); d=ImageDraw.Draw(im)
    d.text((bx-t/2,ys),soru.rstrip('?'),font=f,fill=(255,255,255),anchor='lm'); 
    if soru.endswith('?'): d.text((bx+t/2,ys),'?',font=f,fill=S,anchor='rm')
    K.aralik(d,bx,ys-180,yer,K.fn('Outfit-Bold.ttf',40),(255,255,255),9)
    if duz=='B' or E('CIZGI'): d.rectangle((bx-50,ys+165,bx+50,ys+171),fill=S)
    o=Image.open(yuf).convert('RGBA'); o=o.crop(o.getchannel('A').point(lambda v:255*(v>20)).getbbox()); bo=int(E('BOY',{'A':'640','B':'980'}[duz])); k=float(E('KES','.62')); o=o.crop((0,0,o.width,int(o.height*k))); q=bo/o.height; o=o.resize((round(o.width*q),bo),Image.LANCZOS); o=o.transpose(0) if yan=='sol' else o
    # kazak dikiş yerindeki küçük koyu delikleri kapat
    R=np.asarray(o).copy(); l=R[...,:3].mean(2).astype('f4'); b_=cv2.medianBlur(l.astype('u1'),41).astype('f4'); m_=((b_-l>26)&(b_>105)&(R[...,3]>250)&(np.abs(R[...,0].astype(int)-R[...,2])<110)); m_[:int(R.shape[0]*.80)]=0; m_=cv2.dilate(m_.astype('u1'),np.ones((5,5))); R[...,:3]=cv2.inpaint(R[...,:3].copy(),m_,5,cv2.INPAINT_TELEA); o=Image.fromarray(R)
    if E('EGIM'): o=o.rotate(float(E('EGIM')),Image.BICUBIC,expand=False,center=(o.width/2,o.height))
    a=np.asarray(o).astype('f4')/255; c=a[...,:3]; c=c+(c*c*(3-2*c)-c)*.45; c=np.clip(c*float(E('ISIK','1.08')),0,1); a=np.dstack([c,a[...,3]]); o=Image.fromarray((a*255).astype('u1'),'RGBA'); ta=int(E('TAS','60')); x=W-o.width+ta if yan=='sag' else -ta; y=H-bo
    M=Image.new('L',(W,H),0); M.paste(o.getchannel('A'),(x,y)); im.paste((5,12,16),(0,0),M.filter(ImageFilter.GaussianBlur(42)).point(lambda v:int(v*.75))); im.paste(o,(x,y),o); return im
if __name__=='__main__': kapak(E('KARE'),E('YER'),E('SORU'),E('YUF'),E('DUZ','A'),E('YAN','sag')).save(E('CIK'),quality=95,subsampling=0)
