# thumb.py : kapaklar -> /dev/shm/taiga/cikti/taiga1_kapak_A.jpg , _B.jpg (1280x720 iki kati cizilir)
import sys,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FD='/home/user/Filmler/fonts/'; O='/dev/shm/taiga/cikti'; os.makedirs(O,exist_ok=True); D='/dev/shm/taiga/d/'; W,H=2560,1440; fn=lambda n,z:ImageFont.truetype(FD+n,z)
def yaz(im,xy,t,z,renk=(255,255,255),anc='la',f='BigShoulders-Bold.ttf',g=26,k=14):
    s=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(s); d.text(xy,t,font=fn(f,z),fill=(0,0,0,255),anchor=anc,stroke_width=k,stroke_fill=(0,0,0,255)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(g))); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(g//3))); ImageDraw.Draw(im).text(xy,t,font=fn(f,z),fill=renk,anchor=anc)
def yukle(p,par=1.12,kon=1.10,dy=1.12):
    im=Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS); im=ImageEnhance.Brightness(im).enhance(par); im=ImageEnhance.Contrast(im).enhance(kon); return ImageEnhance.Color(im).enhance(dy).filter(ImageFilter.UnsharpMask(3,70,2)).convert('RGBA')
def A():
    im=yukle(D+'kapakA.png',1.22); yaz(im,(2470,70),'SHE WENT BACK',400,anc='ra'); im.convert('RGB').save(O+'/taiga1_kapak_A.jpg',quality=93,subsampling=0)
def B():                                                        # sirali kapak: 5 kisi -> 1 kisi -> ???
    im=Image.new('RGBA',(W,H),(8,10,14,255)); w=(W-4*36)//3
    for k,(p,s,a,cx) in enumerate(((D+'kapakB1.png','1978','5 PEOPLE',.5),(D+'kapakB2.png','1988','1 PERSON',.5),(D+'kapakB3.png','TONIGHT','???',.5))):
        x=36+k*(w+36); q=yukle(p,1.25); h=H-330; r=q.height/h; cw=int(w*r); q=q.crop((int(cx*W-cw/2),0,int(cx*W-cw/2)+cw,H)).resize((w,h),Image.LANCZOS); im.paste(q,(x,290)); d=ImageDraw.Draw(im); d.rectangle((x,290,x+w,290+h),outline=(255,150,40) if k==2 else (230,230,230),width=16 if k==2 else 7); yaz(im,(x+w//2,H-250),a,210 if k<2 else 300,(255,255,255) if k<2 else (255,176,58),'ma' if k<2 else 'mm') if k<2 else yaz(im,(x+w//2,290+h//2+120),a,430,(255,176,58),'mm'); yaz(im,(x+w//2,150),s,230,(255,255,255) if k<2 else (255,176,58),'mm')
    im.convert('RGB').save(O+'/taiga1_kapak_B.jpg',quality=93,subsampling=0)
if __name__=='__main__': [globals()[k]() for k in (sys.argv[1:] or ['A','B'])]
