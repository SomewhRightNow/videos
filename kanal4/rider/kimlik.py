"""Otto kanal kimliği: profil (800) + banner (2560x1440, güvenli şerit 1546x423). Girdi: s1.png (büst), s2.png (dünya), saydam."""
import numpy as np,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
C='/home/user/Filmler/kanal4/rider/out/'; os.makedirs(C,exist_ok=True); F='/home/user/Filmler/fonts/'; W,H=2560,1440; G='/dev/shm/swing2/'
y=np.linspace(0,1,H)[:,None,None]; u=np.array([22,112,214.]); a=np.array([158,216,250.]); B=Image.fromarray(np.broadcast_to(u+(a-u)*np.clip(y/.85,0,1)**1.1,(H,W,3)).astype('u1')).convert('RGB')
q=Image.open(G+'s2.png').convert('RGBA').resize((W,H),Image.LANCZOS); al=q.getchannel('A'); r=ImageEnhance.Color(ImageEnhance.Contrast(q.convert('RGB')).enhance(1.06)).enhance(1.22); B.paste(r,(0,0),al)
sx,sy=(W-1546)//2,(H-423)//2; f1=ImageFont.truetype(F+'Anton-Regular.ttf',262); f2=ImageFont.truetype(F+'Anton-Regular.ttf',119)
def yaz(t,f,x,y,renk):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).text((x+5,y+9),t,font=f,fill=150); B.paste((6,38,92),(0,0),sh.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(B).text((x,y),t,font=f,fill=renk)
x0=sx+24; b=f1.getbbox('OTTO'); yaz('OTTO',f1,x0-b[0],sy+18-b[1],(255,255,255)); yb=sy+18+b[3]-b[1]+26; b2=f2.getbbox('WENT THERE'); yaz('WENT THERE',f2,x0-b2[0],yb-b2[1],(255,213,46)); print('yazı sonu',x0+max(b[2],b2[2]),'alt',yb+b2[3]-b2[1],'şerit altı',sy+423)
B.save(C+'banner_2560x1440.png'); t=B.crop((sx,sy,sx+1546,sy+423)); t.save(C+'telefon.jpg',quality=92)
n=800; yy,xx=np.mgrid[0:n,0:n]/n; d=np.clip(np.hypot(xx-.5,yy-.42)/.72,0,1)[...,None]; P=Image.fromarray((np.array([128,206,252.])*(1-d)+np.array([16,98,200.])*d).astype('u1')).convert('RGB'); q=Image.open(G+'s1.png').convert('RGBA').resize((n,n),Image.LANCZOS); P.paste(ImageEnhance.Color(q.convert('RGB')).enhance(1.2),(0,0),q.getchannel('A')); P.save(C+'profil_800.png')
M=Image.new('L',(n,n),0); ImageDraw.Draw(M).ellipse((0,0,n-1,n-1),fill=255); o=Image.new('RGB',(1600,900),(15,15,15)); o.paste(t.resize((1600,438)),(0,0)); pr=Image.new('RGB',(n,n),(15,15,15)); pr.paste(P,(0,0),M); xx=40
for k in(400,160,88,48): o.paste(pr.resize((k,k),Image.LANCZOS),(xx,470)); xx+=k+40
o.paste(B.resize((680,382)),(900,480)); o.save(G+'k.jpg',quality=92)
