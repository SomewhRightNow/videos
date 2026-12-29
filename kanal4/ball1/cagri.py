# abone cagrisi (kullanici 29.12 "bugun kanalda, kacirmamak icin abone ol ... etkili yerlerde"): yazi + kirmizi dugme, zil sallanir, dugmeye basilir -> SUBSCRIBED
# ciz(W, olcek, ust, p, son=False) -> RGBA tuval (W x yukseklik) ; p = cagrinin baslangicindan beri gecen sn ; bas = basilma ani
import math; from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter
FD='/home/user/Filmler/fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,z)); BAS=1.15
def zil(z,aci,renk):
    s=4; im=Image.new('RGBA',(z*s,z*s),(0,0,0,0)); d=ImageDraw.Draw(im); q=z*s
    d.pieslice([q*.22,q*.14,q*.78,q*.78],180,360,fill=renk); d.rectangle([q*.22,q*.45,q*.78,q*.68],fill=renk); d.polygon([(q*.22,q*.60),(q*.78,q*.60),(q*.90,q*.76),(q*.10,q*.76)],fill=renk); d.ellipse([q*.45,q*.05,q*.55,q*.20],fill=renk); d.pieslice([q*.40,q*.72,q*.60,q*.92],0,180,fill=renk)
    return im.rotate(aci,resample=Image.BICUBIC,center=(q/2,q*.12)).resize((z,z),Image.LANCZOS)
def ciz(W,ust,p,o=1.,sari=None,yer=None,dug=('SUBSCRIBE','SUBSCRIBED'),renk=(226,22,28,255)):                         # ust = beyaz satir, sari = varsa en ustte dev sari satir
    h=int((330+(252 if sari else 0))*o); im=Image.new('RGBA',(W,h),(0,0,0,0)); d=ImageDraw.Draw(im); y=int(10*o); cx=W/2 if yer is None else yer
    if sari: f=fn('BigShoulders-Bold.ttf',int(230*o)); d.text((cx,y),sari,font=f,fill=(255,196,40,255),anchor='ma',stroke_width=int(12*o),stroke_fill=(6,6,8,255)); y+=int(252*o)
    f=fn('Outfit-Bold.ttf',int(64*o)); d.text((cx,y+int(10*o)),ust,font=f,fill=(255,255,255,255),anchor='ma',stroke_width=int(7*o),stroke_fill=(6,6,8,255)); y+=int(108*o)
    b=p>=BAS; k=1-.07*max(0,1-abs(p-BAS)/.11); w,g=(780*o*k,164*o*k); cy=y+90*o; d.rounded_rectangle([cx-w/2,cy-g/2,cx+w/2,cy+g/2],g/2,fill=(52,52,58,255) if b else renk,outline=(255,255,255,255),width=max(2,int(5*o)))
    z=int(104*o*k); a=16*math.sin((p-BAS)*24)*math.exp(-(p-BAS)*2.2) if b else 0; s=dug[b]; f=fn('Outfit-Bold.ttf',int(92*o*k)); tw=f.getlength(s); x=cx-(tw+z+26*o)/2
    im.alpha_composite(zil(z,a,(255,255,255,255)),(int(x),int(cy-z/2))); d.text((x+z+26*o,cy),s,font=f,fill=(255,255,255,255),anchor='lm')
    if b and p-BAS<.5: u=(p-BAS)/.5; r=w/2*(1+.10*u); q=g/2*(1+.45*u); d.rounded_rectangle([cx-r,cy-q,cx+r,cy+q],q,outline=(255,255,255,int(210*(1-u))),width=max(2,int(6*o)))
    s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(16*o)).point(lambda v:int(v*.55))); s.alpha_composite(im); return s
def gir(p,sure): e=lambda x:1-(1-min(1,max(0,x)))**3; return min(e(p/.32),e((sure-p)/.25))   # 0..1 gorunurluk
