# 2B dokular: Ingiliz kahverengi stadyum tabelasi (yalniz altigen) + Arjantin kagit haritasi -> /dev/shm/ball/dk
import math,json,os,urllib.request; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import numpy as np
O='/dev/shm/ball/dk'; os.makedirs(O,exist_ok=True); F=lambda n,s:ImageFont.truetype(n,s)
import subprocess; f=lambda q:subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout
W,H=2400,1500; im=Image.new('RGB',(W,H),(94,52,20)); d=ImageDraw.Draw(im); d.rounded_rectangle((36,36,W-36,H-36),60,outline=(240,238,230),width=26)
S=1000; b=Image.new('RGB',(S,S),(94,52,20)); q=ImageDraw.Draw(b); q.ellipse((10,10,S-10,S-10),fill=(242,240,234)); h=118
for i in range(-6,7):
    for j in range(-6,7):
        x=S/2+(i+(j%2)/2)*math.sqrt(3)*h; y=S/2+j*1.5*h; P=[(x+h*math.cos(math.radians(60*k+30)),y+h*math.sin(math.radians(60*k+30))) for k in range(6)]; q.polygon(P,fill=(22,20,18) if ((i-(j//2))-j)%3==0 else None); q.line(P+[P[0]],fill=(22,20,18),width=11,joint='curve')
m=Image.new('L',(S,S),0); ImageDraw.Draw(m).ellipse((10,10,S-10,S-10),fill=255); im.paste(b,(150,250),m); d.ellipse((158,258,1142,1242),outline=(22,20,18),width=12)
fn=F(f('DejaVu Sans:bold'),190); d.text((1240,430),'Football\nground',font=fn,fill=(242,240,234),spacing=40); d.line((1260,1130,2060,1130),fill=(242,240,234),width=52); d.polygon([(2030,1010),(2230,1130),(2030,1250)],fill=(242,240,234)); im.save(O+'/tabela.png')
# harita
g=O+'/ulke.json'; 
if not os.path.exists(g): urllib.request.urlretrieve('https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson',g)
G=json.load(open(g)); lo,la=(-67.2,-55.2),(-37.2,-30.2); W=3000; k=math.cos(math.radians(-33.7)); H=int(W*(la[1]-la[0])/((lo[1]-lo[0])*k)); X=lambda a,b:((a-lo[0])/(lo[1]-lo[0])*W,(la[1]-b)/(la[1]-la[0])*H)
im=Image.new('RGB',(W,H),(150,178,172)); d=ImageDraw.Draw(im)
for t in G['features']:
    n=t['properties']['ADMIN']
    if n not in ('Argentina','Uruguay','Brazil','Paraguay','Chile'): continue
    c=(222,204,160) if n=='Argentina' else (204,190,158); gm=t['geometry']; L=gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']]
    for p in L: r=[X(*z[:2]) for z in p[0]]; d.polygon(r,fill=c); d.line(r+[r[0]],fill=(96,70,44),width=7)
for a in range(-67,-55): d.line([X(a,la[0]),X(a,la[1])],fill=(170,150,112),width=2)
for a in range(-37,-30): d.line([X(lo[0],a),X(lo[1],a)],fill=(170,150,112),width=2)
s=f('DejaVu Serif:bold'); C={'Buenos Aires':(-58.38,-34.60),'Rosario':(-60.65,-32.95),'Córdoba':(-64.18,-31.42),'Bell Ville':(-62.69,-32.63),'Villa María':(-63.24,-32.41)}; yol=[C['Buenos Aires'],(-59.03,-34.10),(-60.22,-33.33),C['Rosario'],(-61.45,-32.75),C['Bell Ville'],C['Villa María'],C['Córdoba']]
d.line([X(*p) for p in yol],fill=(176,76,40),width=9,joint='curve')
for n,p in C.items():
    x,y=X(*p); r=17 if n!='Bell Ville' else 24; d.ellipse((x-r,y-r,x+r,y+r),fill=(60,36,22)); b=n in('Buenos Aires','Bell Ville')
    if n=='Villa María': continue
    fn=F(s,92 if b else 56); w=d.textlength(n,font=fn); d.text((x-w/2-(0 if n!='Buenos Aires' else 250),y+(34 if n!='Bell Ville' else 40)),n,font=fn,fill=(50,30,18))
d.text((X(-65.9,-34.9)),'A R G E N T I N A',font=F(s,120),fill=(150,122,84)); im.save('/dev/shm/ball/dk/h0.png')
a=np.asarray(im,np.float32); rs=np.random.default_rng(3); n=np.asarray(Image.fromarray((rs.random((H//160+2,W//160+2))*255).astype(np.uint8)).resize((W,H),3),np.float32)/255; n2=np.asarray(Image.fromarray((rs.random((H//12,W//12))*255).astype(np.uint8)).resize((W,H),3),np.float32)/255
v=.80+.24*n+.07*(n2-.5); 
for q in (W//4,W//2,3*W//4): z=np.abs(np.arange(W)-q); v*=(1-.20*np.exp(-(z/6)**2)+.10*np.exp(-((z-12)/10)**2))[None]
z=np.abs(np.arange(H)-H//2); v*=(1-.20*np.exp(-(z/6)**2)+.1*np.exp(-((z-12)/10)**2))[:,None]
Image.fromarray(np.clip(a*v[...,None]*np.float32([1.03,1,.92]),0,255).astype(np.uint8)).save(O+'/harita.png'); json.dump(dict(oran=W/H,**{k:[X(*v)[0]/W,1-X(*v)[1]/H] for k,v in C.items()},yol=[[X(*p)[0]/W,1-X(*p)[1]/H] for p in yol]),open(O+'/harita.json','w'))
