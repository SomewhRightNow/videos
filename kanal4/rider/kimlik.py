"""Kanal kimliği: profil (800/daire önizleme) + banner (2560x1440, güvenli alan 1546x423). python3 kimlik.py"""
import cv2,glob,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
C='/home/user/Filmler/kanal4/rider/out/'; import os; os.makedirs(C,exist_ok=True); F='/home/user/Filmler/fonts/'
def renk(a,doy=1.22,kon=1.08):
    a=a.astype('f4')/255; g=a.mean(2,keepdims=True); a=g+(a-g)*doy; a=np.clip(.5+(a-.5)*kon+.01,0,1); return (a*255).astype('u1')
p=renk(cv2.imread(glob.glob('/dev/shm/swing2/p1/*.jpg')[0])); p=p[75:1065,105:1095]; p=cv2.resize(p,(800,800),interpolation=cv2.INTER_AREA); cv2.imwrite(C+'profil_800.png',p)
b=renk(cv2.imread(glob.glob('/dev/shm/swing2/h1/*.jpg')[0]),1.35,1.12); b=(255*(b/255.)**1.28).astype('u1'); B=Image.fromarray(b[:,:,::-1]).convert('RGB'); W,H=B.size; sx,sy=(W-1546)//2,(H-423)//2
fo=lambda ad,n: ImageFont.truetype(F+ad,n); an='Anton-Regular.ttf'; ou='Outfit-Bold.ttf'
f1=fo(an,158); f2=fo(ou,40)
try: f2.set_variation_by_name('Bold')
except Exception: pass
x=sx+30; y=sy+18; T=['THE WORLD','AMAZES']; sh=Image.new('L',(W,H),0); d=ImageDraw.Draw(sh); [d.text((x+5,y+i*172+8),t,font=f1,fill=150) for i,t in enumerate(T)]; B.paste((18,40,80),(0,0),sh.filter(ImageFilter.GaussianBlur(11)))
d=ImageDraw.Draw(B); [d.text((x,y+i*172),t,font=f1,fill=(255,255,255)) for i,t in enumerate(T)]
q='HOW HIGH WOULD YOU GO?'; w=d.textlength('AMAZES',font=f1); bx=x+w+34; 
ta='HOW HIGH'; tb='WOULD YOU GO?'; yy=y+172+58; d.rounded_rectangle((bx,yy,bx+8,yy+104),4,fill=(226,32,28)); d.text((bx+28,yy-4),ta,font=f2,fill=(16,34,70)); d.text((bx+28,yy+50),tb,font=f2,fill=(16,34,70))
B.save(C+'banner_2560x1440.png')
t=B.crop((sx,sy,sx+1546,sy+423)); t.save(C+'telefon.jpg',quality=92)
M=Image.new('L',(800,800),0); ImageDraw.Draw(M).ellipse((0,0,799,799),fill=255); P=Image.fromarray(p[:,:,::-1]); o=Image.new('RGB',(1600,900),(15,15,15)); o.paste(t.resize((1600,438)),(0,0)); pr=Image.new('RGB',(800,800),(15,15,15)); pr.paste(P,(0,0),M); xx=40
for n in(400,160,88,48): o.paste(pr.resize((n,n),Image.LANCZOS),(xx,470)); xx+=n+40
B.resize((680,382)).save('/dev/shm/swing2/_b.png'); o.paste(Image.open('/dev/shm/swing2/_b.png'),(900,480)); o.save('/dev/shm/swing2/k.jpg',quality=92)
