"""Eyfel kapakları: python3 kapak2.py -> /dev/shm/swing1/cikti/kapak_*.jpg (YouTube 1280x720 x2, IG/Shorts 1080x1920)"""

from PIL import Image,ImageDraw,ImageFont,ImageEnhance
K='/home/user/Filmler/kanal4/swing1/son3/%05d.jpg'; O='/dev/shm/swing1/cikti/'
F='/home/user/Filmler/fonts/BigShoulders-Bold.ttf'
def yaz(d,xy,t,b,r,a='mm'): d.text(xy,t,font=ImageFont.truetype(F,b),fill=r,anchor=a,stroke_width=max(4,b//16),stroke_fill=(8,10,16))
def ac(k): return ImageEnhance.Color(ImageEnhance.Contrast(Image.open(K%k)).enhance(1.12)).enhance(1.15)
S=(255,196,24); B=(255,255,255)
def yatay(k,ust,ad,y):
    g=ac(k); g=g.resize((1280,round(1280*g.height/g.width)),3); g=g.crop((0,y,1280,y+720)); d=ImageDraw.Draw(g)
    for x,yy,t,b,r,a in ust: yaz(d,(x,yy),t,b,r,a)
    g.save(O+ad,quality=93)
yatay(87,[(640,100,'HOW HIGH?',165,S,'mm')],'kapak_ana.jpg',525)
yatay(718,[(40,110,"DON'T",150,B,'lm'),(40,255,'LOOK DOWN',150,S,'lm')],'kapak_alternatif.jpg',430)
g=ac(87).resize((1080,1920),3); d=ImageDraw.Draw(g); yaz(d,(540,430),'HOW HIGH?',230,S); g.save(O+'kapak_instagram.jpg',quality=93)
