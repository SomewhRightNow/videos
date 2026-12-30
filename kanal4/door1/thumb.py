# kapak: A.png / B.png (kapak3d.py) -> renk, isik, yazi, ok. python3 thumb.py <cikti klasoru>
import sys,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
O=sys.argv[1]; F=[f for f in glob.glob('/home/user/**/Anton*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Anton*.ttf',recursive=True)][0]
def isle(p,kes,sicak=1.35):
    im=Image.open(p).convert('RGB').crop(kes).resize((1920,1080),Image.LANCZOS); a=np.asarray(im).astype(np.float32)/255; w=np.clip((a[...,0]-a[...,2])*3.2,0,1)[...,None]          # sicak bolge maskesi
    w=np.asarray(Image.fromarray((w[...,0]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(np.float32)[...,None]/255
    s=a*(1-w)+np.clip(a**.72*sicak,0,1)*w; s=np.where(w<.5,np.clip((s-.03)*1.12,0,1)**.92,s); g=s.mean(2,keepdims=True); s=np.clip(g+(s-g)*1.32,0,1); b=Image.fromarray((np.clip(s*w,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(38)); s=np.clip(s+np.asarray(b).astype(np.float32)/255*.42,0,1); return Image.fromarray((s*255).astype('uint8')).filter(ImageFilter.UnsharpMask(3,70,2))
def yazi(im,xy,t,b,renk=(255,255,255),don=-3):
    f=ImageFont.truetype(F,b); w,h=[int(v) for v in f.getbbox(t,stroke_width=14)[2:]]; k=Image.new('RGBA',(w+80,h+80)); d=ImageDraw.Draw(k); d.text((40,30),t,font=f,fill=renk,stroke_width=14,stroke_fill=(6,10,16)); k=k.rotate(-don,expand=True,resample=Image.BICUBIC); g=Image.new('RGBA',k.size); g.putalpha(k.getchannel('A').point(lambda v:int(v*.75))); g=g.filter(ImageFilter.GaussianBlur(14)); im.paste(g,(xy[0]+8,xy[1]+14),g); im.paste(k,xy,k)
def ok(im,P,uc,kal=30,renk=(255,212,0)):
    """P: egri kontrol noktalari (bezier), uc: hedef"""
    k=Image.new('RGBA',im.size); d=ImageDraw.Draw(k); a,b,c=[np.array(p,float) for p in P]; T=np.linspace(0,1,60); Q=[(1-t)**2*a+2*t*(1-t)*b+t*t*c for t in T]; v=Q[-1]-Q[-6]; v/=np.linalg.norm(v); n=np.array([-v[1],v[0]])
    for g,rk in ((kal+16,(8,10,14,255)),(kal,renk+(255,))):
        e=(g-kal)/2; R=[q for q in Q]; S=[]
        for i,q in enumerate(R): m=R[min(i+1,59)]-R[max(i-1,0)]; m/=np.linalg.norm(m); S.append((q,np.array([-m[1],m[0]])*(g/2)*(.35+.65*i/59)+0))
        d.polygon([tuple(q+s) for q,s in S]+[tuple(q-s) for q,s in S[::-1]],fill=rk); u=Q[-1]; d.polygon([tuple(u+v*(kal*2.3+e*2)),tuple(u+n*(kal*1.45+e*1.6)-v*e),tuple(u-n*(kal*1.45+e*1.6)-v*e)],fill=rk)
    im.paste(k,(0,0),k)
A=isle('/dev/shm/door/k/A.png',(192,108,2560,1440)); a=A.copy(); yazi(a,(40,150),'HE',300); yazi(a,(40,470),'OPENED IT',215,(255,212,0)); a.save(f'{O}/kapak_door1.jpg',quality=94)
b=isle('/dev/shm/door/k/B.png',(0,0,2560,1440)); yazi(b,(50,330),'1 SECOND',230); yazi(b,(50,590),'LEFT',300,(255,212,0)); b.save(f'{O}/kapak_door1_alt.jpg',quality=94)
c=A.copy(); ok(c,((700,560),(900,560),(1075,800)),None); c.save(f'{O}/kapak_door1_yazisiz.jpg',quality=94)
S=Image.new('RGB',(320*3+40,180+20),(18,18,18)); [S.paste(x.resize((320,180),Image.LANCZOS),(10+i*330,10)) for i,x in enumerate((a,b,c))]; S.save('/dev/shm/door/k/kucuk.png'); T=Image.new('RGB',(960*2,540)); T.paste(a.resize((960,540)),(0,0)); T.paste(b.resize((960,540)),(960,0)); T.save('/dev/shm/door/k/kapaklar.png')
