# thumb.py : kapaklar -> /dev/shm/taiga/cikti/taiga1_kapak_A.jpg , _B.jpg (1280x720 iki kati cizilir)
import sys,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FD='/home/user/Filmler/fonts/'; O='/dev/shm/taiga/cikti'; os.makedirs(O,exist_ok=True); D='/dev/shm/taiga/d/'; W,H=2560,1440; fn=lambda n,z:ImageFont.truetype(FD+n,z)
def yaz(im,xy,t,z,renk=(255,255,255),anc='la',f='BigShoulders-Bold.ttf',g=26,k=14):
    s=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(s); d.text(xy,t,font=fn(f,z),fill=(0,0,0,255),anchor=anc,stroke_width=k,stroke_fill=(0,0,0,255)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(g))); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(g//3))); ImageDraw.Draw(im).text(xy,t,font=fn(f,z),fill=renk,anchor=anc)
def yukle(p,par=1.12,kon=1.10,dy=1.12):
    im=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS); im=ImageEnhance.Brightness(im).enhance(par); im=ImageEnhance.Contrast(im).enhance(kon); return ImageEnhance.Color(im).enhance(dy).filter(ImageFilter.UnsharpMask(3,70,2)).convert('RGBA')
def A():
    im=yukle(D+'kapakA.png',1.22); yaz(im,(2470,70),'SHE WENT BACK',400,anc='ra'); im.convert('RGB').save(O+'/taiga1_kapak_A.jpg',quality=93,subsampling=0)
def B():                                                        # sirali kapak: 5 kisi -> 1 kisi -> ???  (ayni kadraj, uc zaman)
    im=Image.new('RGBA',(W,H),(9,11,15,255)); g=34; w=(W-4*g)//3; y0=236; h=H-y0-g; T=(255,176,58)
    for k,(p,s,a) in enumerate((('kapakB1','1978','5 PEOPLE'),('kapakB2','1988','1 PERSON'),('kapakB3','TONIGHT','???'))):
        x=g+k*(w+g); q=Image.open(D+p+'.png').convert('RGB'); cw=q.width; ch=int(cw*h/w); y1=int((q.height-ch)*.80); q=q.crop((0,y1,cw,y1+ch)).resize((w,h),Image.LANCZOS); q=ImageEnhance.Brightness(q).enhance((1.12,1.25,1.25)[k]); q=ImageEnhance.Contrast(q).enhance(1.12); q=ImageEnhance.Color(q).enhance(1.15).filter(ImageFilter.UnsharpMask(3,60,2)); im.paste(q,(x,y0)); d=ImageDraw.Draw(im); son=k==2; d.rectangle((x,y0,x+w,y0+h),outline=T if son else (225,225,225),width=20 if son else 8)
        yaz(im,(x+w//2,g+92),s,232,T if son else (255,255,255),'mm',k=8)
        if son: yaz(im,(x+w//2,y0+250),a,470,T,'mm')
        else: yaz(im,(x+w//2,y0+150),a,212,(255,255,255),'mm')
    im.convert('RGB').save(O+'/taiga1_kapak_B.jpg',quality=93,subsampling=0)
if __name__=='__main__': [globals()[k]() for k in (sys.argv[1:] or ['A','B'])]
