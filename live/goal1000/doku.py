# dokular -> /dev/shm/g1000/dk : forma (10), Brezilya haritasi, daktilo listesi, serit, sayac yapraklari, led
import os,json,math,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess; O='/dev/shm/g1000/dk'; os.makedirs(O,exist_ok=True); fm=lambda q:subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout; F=ImageFont.truetype; FD='/home/user/Filmler/fonts/'; R=np.random.default_rng(5)
def gurultu(W,H,a): return np.asarray(Image.fromarray((R.random((H//a+2,W//a+2))*255).astype(np.uint8)).resize((W,H),3),np.float32)/255
# forma: u=.25 sirt
im=Image.new('RGB',(2400,1000),(232,229,220)); d=ImageDraw.Draw(im); d.text((600,430),'10',font=F(FD+'BigShoulders-Bold.ttf',560),fill=(16,16,18),anchor='mm'); a=np.asarray(im,np.float32)*(.86+.2*gurultu(2400,1000,90)[...,None]); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+'/forma.png')
# harita
G=json.load(open('/dev/shm/ball/dk/ulke.json')); lo,la=(-55.5,-31.5),(-27.5,-1.5); W=2400; k=math.cos(math.radians(-14)); H=int(W*(la[1]-la[0])/((lo[1]-lo[0])*k)); X=lambda a,b:((a-lo[0])/(lo[1]-lo[0])*W,(la[1]-b)/(la[1]-la[0])*H); im=Image.new('RGB',(W,H),(146,176,172)); d=ImageDraw.Draw(im)
for t in G['features']:
    if t['properties']['ADMIN'] not in ('Brazil','Paraguay','Argentina','Uruguay','Bolivia'): continue
    c=(224,206,162) if t['properties']['ADMIN']=='Brazil' else (200,186,154); gm=t['geometry']
    for p in (gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']]): r=[X(*z[:2]) for z in p[0]]; d.polygon(r,fill=c); d.line(r+[r[0]],fill=(96,70,44),width=8)
for a_ in range(-54,-31,3): d.line([X(a_,la[0]),X(a_,la[1])],fill=(168,150,114),width=2)
for a_ in range(-27,-1,3): d.line([X(lo[0],a_),X(lo[1],a_)],fill=(168,150,114),width=2)
C={'João Pessoa':(-34.86,-7.12),'Rio de Janeiro':(-43.2,-22.91),'Salvador':(-38.5,-12.97),'Brasília':(-47.88,-15.79)}; s=fm('DejaVu Serif:bold'); d.text(X(-53.6,-11.2),'B R A S I L',font=F(s,150),fill=(152,124,86))
for n,p in C.items():
    x,y=X(*p); b=n in('João Pessoa','Rio de Janeiro'); r=22 if b else 13; d.ellipse((x-r,y-r,x+r,y+r),fill=(60,36,22)); fn=F(s,92 if b else 56); w=d.textlength(n,font=fn); d.text((x-w-44,y-(60 if b else 34)),n,font=fn,fill=(50,30,18))
a=np.asarray(im,np.float32); v=.80+.24*gurultu(W,H,160)+.07*(gurultu(W,H,12)-.5)
for ax,L in ((1,W),(0,H)):
    for q in ((L//3,2*L//3) if ax else (L//4,L//2,3*L//4)): z=np.abs(np.arange(L)-q); e=1-.20*np.exp(-(z/6)**2)+.10*np.exp(-((z-12)/10)**2); v*=e[None] if ax else e[:,None]
Image.fromarray(np.clip(a*v[...,None]*np.float32([1.03,1,.92]),0,255).astype(np.uint8)).save(O+'/harita.png'); json.dump(dict(oran=W/H,**{n:[X(*p)[0]/W,1-X(*p)[1]/H] for n,p in C.items()}),open(O+'/harita.json','w'))
# daktilo listesi (kaynak: Brasil de Fato 29.12.2022 geri sayimi)
mono=fm('Liberation Mono:bold'); S=[(990,'PORTUGUESA'),(991,'PORTUGUESA'),(992,'PORTUGUESA'),(993,'PORTUGUESA'),(994,'CORITIBA'),(995,'CORITIBA'),(996,'FLAMENGO'),(997,'SANTA CRUZ'),(998,'SANTA CRUZ'),(999,'BOTAFOGO-PB'),(1000,'VASCO')]
def daktilo(im,x,y,t,z,r=(28,24,30)):
    f=F(mono,z)
    for c in t:
        l=Image.new('L',(z,int(z*1.4)),0); ImageDraw.Draw(l).text((4,6),c,font=f,fill=int(R.uniform(170,250))); l=l.rotate(R.uniform(-1.6,1.6),3).filter(ImageFilter.GaussianBlur(.9)); im.paste(Image.new('RGB',l.size,r),(int(x),int(y+R.uniform(-2.5,2.5))),l); x+=f.getlength(c)
def kagit(W,H,t=(226,214,184)): a=np.ones((H,W,3),np.float32)*np.float32(t); a*=(.88+.16*gurultu(W,H,200)+.06*(gurultu(W,H,5)-.5))[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
W,H=1700,2400; im=kagit(W,H); d=ImageDraw.Draw(im); daktilo(im,120,90,'PELÉ - GOALS',110); d.line((120,240,1580,240),fill=(70,56,50),width=5)
for i,(n,t) in enumerate(S): y=300+i*178; daktilo(im,130,y,f'{n:>4}',104); daktilo(im,520,y,t,104); d.line((120,y+150,1580,y+150),fill=(150,134,106),width=3)
im.save(O+'/liste.png')
W,H=1700,190; im=kagit(W,H,(244,236,214)); daktilo(im,130,34,'1959',104,(150,18,14)); daktilo(im,520,34,'ARMY TEAM',104,(150,18,14)); im.save(O+'/serit.png')
# sayac rakamlari
f=F(FD+'BigShoulders-Bold.ttf',900)
for r in range(10):
    im=Image.new('RGB',(700,1000),(17,17,19)); ImageDraw.Draw(im).text((350,500),str(r),font=f,fill=(238,233,220),anchor='mm'); a=np.asarray(im,np.float32)*(.90+.14*gurultu(700,1000,60)[...,None]); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'{O}/r{r}.png')
# led tabela
def led(t,alt,ad):
    h,w=60,96; m=Image.new('RGB',(w*8,h*8)); d=ImageDraw.Draw(m); d.text((w*4,h*3.1),t,font=F(FD+'BigShoulders-Bold.ttf',330),fill=(255,255,255),anchor='mm'); alt and d.text((w*4,h*6.9),alt,font=F(FD+'BigShoulders-Bold.ttf',104),fill=(255,190,30),anchor='mm'); q=np.asarray(m.resize((w,h),Image.BOX),np.float32); q=np.repeat(np.repeat(q,16,0),16,1); y,x=np.mgrid[:h*16,:w*16]; k=np.clip(1.25-np.hypot(x%16-7.5,y%16-7.5)/6.2,0,1); k=np.clip(k*2.2,0,1); Image.fromarray(np.clip(q*k[...,None]+5,0,255).astype(np.uint8)).save(f'{O}/{ad}.png')
for n in (989,990,991): led(str(n),'',f'led{n}')
led('992','8 TO GO','led992'); print('DOKU TAMAM')
