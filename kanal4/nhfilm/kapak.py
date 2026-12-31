# kapak.py : A = 2027 -> 2026 bolunmus gok + ucak, B = tablo sorusu. 1280x720 jpg
import sys,cv2,numpy as np; sys.path[:0]=['/home/user/Filmler/kanal4/nhfilm']
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=2560,1440; X='/dev/shm/uf'; fn=lambda z:ImageFont.truetype('/home/user/Filmler/fonts/BigShoulders-Bold.ttf',z)
def kl(i,t): v=cv2.VideoCapture(f'{X}/v/{i}.mp4'); v.set(cv2.CAP_PROP_POS_MSEC,t*1000); f=v.read()[1]; s=max(W/f.shape[1],H/f.shape[0]); f=cv2.resize(f,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); y,x=(f.shape[0]-H)//2,(f.shape[1]-W)//2; return f[y:y+H,x:x+W].astype(np.float32)
def yz(im,x,y,s,z,r,k=20):
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); d.text((x,y),s,font=fn(z),fill=r,anchor='mm',stroke_width=k,stroke_fill=(5,7,12,255)); g=Image.new('RGBA',(W,H),(0,0,0,0)); g.putalpha(l.getchannel('A').filter(ImageFilter.GaussianBlur(30))); im.alpha_composite(g); im.alpha_composite(l)
def ucak(o,sc,cx,cy):
    a=cv2.imread(X+'/p/kp/0000.png',cv2.IMREAD_UNCHANGED).astype(np.float32); M=np.float32([[sc,0,cx-800*sc],[0,sc,cy-450*sc]]); a[...,:3]*=a[...,3:]/255; b=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC); al=np.clip(b[...,3:]/255,0,1); return o*(1-al)+np.clip(b[...,:3],0,255)
sol,sag=kl(sys.argv[2] if len(sys.argv)>2 else '20061',2),kl('14171',2); sol=sol*np.array([1.25,1.05,1.0])*1.1+np.array([26,12,4]); x=np.arange(W)[None,:,None]; y=np.arange(H)[:,None,None]; c=1290+(H/2-y)*.16; m=np.clip((x-c)/6+.5,0,1); o=sol*(1-m)+sag*m; d=np.abs(x-c); o=o+np.exp(-d/16)*255*np.array([1,.97,.9])+np.exp(-d/110)*150*np.array([1,.85,.55]); o=ucak(np.clip(o,0,255),1.62,1280,770); im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)[...,::-1]).convert('RGBA')
if sys.argv[1]=='A': yz(im,600,210,'JAN 1',380,(255,196,40,255)); yz(im,1950,210,'DEC 31?',380,(255,255,255,255))
else: yz(im,1280,215,'LANDS LAST YEAR?',330,(255,255,255,255))
im=im.convert('RGB').resize((1280,720),Image.LANCZOS); im.save(f'{X}/kapak_{sys.argv[1]}.jpg',quality=93); im.resize((320,180)).save(f'{X}/k/kucuk_{sys.argv[1]}.png')
