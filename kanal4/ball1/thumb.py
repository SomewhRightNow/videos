# ball1 kapaklari: A = sirali dizilim (32 parca -> ters top -> 1 delik -> ???), B = tek dev delik. Girdi: sahne2.kapA/kapB kareleri
import sys; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
K='/dev/shm/ball/k/'; O='/dev/shm/ball/cikti/'; F='/home/user/Filmler/fonts/'; f=lambda n,z:ImageFont.truetype(F+n,int(z)); W,H=2560,1440; BS='BigShoulders-Bold.ttf'; OB='Outfit-Bold.ttf'
def ac(a,kon=1.14,ren=1.22): return ImageEnhance.Contrast(ImageEnhance.Color(Image.open(f'{K}{a}_1.png').convert('RGB').resize((W,H),Image.LANCZOS)).enhance(ren)).enhance(kon).convert('RGBA')
def yaz(d,x,y,s,z,c=(255,255,255),fo=BS,sw=16,an='mm'): d.text((x,y),s,font=f(fo,z),fill=c+(255,),anchor=an,stroke_width=sw,stroke_fill=(0,0,0,255))
def sig(d,s,fo,z,g):
    while d.textlength(s,font=f(fo,z))>g: z-=4
    return z
def golge(im,t): sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.85))); im.alpha_composite(sh,(0,12)); im.alpha_composite(t)
def bit(im,t,ad): golge(im,t); im=im.convert('RGB'); im.resize((1280,720),Image.LANCZOS).save(O+ad,quality=94); print(ad)
def A():
    im=ac('kapA'); t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); b=[1905,470,2525,1290]
    g=ac('kapB').crop((820,560,1700,1340)).resize((620,820)).filter(ImageFilter.GaussianBlur(26)); g=ImageEnhance.Brightness(g.convert('RGB')).enhance(.45); m=Image.new('L',(620,820),0); ImageDraw.Draw(m).rounded_rectangle([0,0,619,819],44,fill=255); im.paste(g,(b[0],b[1]),m)
    s='NO WAY BACK IN'; yaz(d,W/2,215,s,sig(d,s,BS,380,2380)); X=(300,955,1602)
    for x,y,s,c in ((X[0],760,'32 PIECES',(255,255,255)),(X[1],505,'INSIDE OUT',(255,214,120)),(X[2],505,'1 HOLE',(255,150,50))): yaz(d,x,y,s,104,c,OB,12)
    d.rounded_rectangle(b,44,outline=(255,120,30,255),width=18); yaz(d,(b[0]+b[2])/2,(b[1]+b[3])/2-10,'???',330,(255,196,40),OB,14)
    for x,y in ((590,1010),(1278,1010),(1870,880)): d.polygon([(x-54,y-18),(x+8,y-18),(x+8,y-56),(x+72,y),(x+8,y+56),(x+8,y+18),(x-54,y+18)],fill=(255,255,255,255),outline=(0,0,0,255),width=6)
    bit(im,t,'kapak_ball1_A.jpg')
def B():
    im=ac('kapB',1.12,1.18); t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); yaz(d,1205,945,'???',430,(255,205,60),OB,16)
    s='NOW SEW IT SHUT'; yaz(d,W/2,190,s,sig(d,s,BS,360,2360)); bit(im,t,'kapak_ball1_B.jpg')
if __name__=='__main__': [globals()[x]() for x in (sys.argv[1:] or 'AB')]
