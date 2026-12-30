# onizle.py cikti.mp4 : hizli 720p ara izleme. Taban = eski tam film (yazili), biten yeni cekimler yerine konur, henuz yenilenmeyen cekimlere kose etiketi
import sys,os,subprocess,numpy as np,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/door1','/home/user/Filmler/_engine/tools']; import film as FL
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1); W,H,F=1280,720,24; S='/home/user/door_tmp/s'; TABAN='/tmp/claude-0/s/785881050587/scratchpad/door1/deniz_feneri_izle_720p.mp4'; SON=FL.SON; C=FL.C; N=round(SON*F)
Y=set(open('/home/user/door_tmp/yeni.txt').read().split()); AYNI=set('a6 b1 b3 c0 c3 c4 d0 e3 e3c e5 e8 e9 f2a f2b f2d f2c h7a h7b i2b i4b i4a i6a i6 i7 i11'.split())
def etiket(m):
    f=ImageFont.truetype([p for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',) if os.path.exists(p)][0],20); g=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(g); w=d.textlength(m,font=f); d.rounded_rectangle((20,20,44+w,56),8,fill=(150,30,30,225)); d.text((32,26),m,font=f,fill=(255,255,255,255)); return np.asarray(g).astype(np.float32)
ET=etiket('ESKİ HÂLİ, yenileniyor'); ea=ET[...,3:]/255; ec=ET[...,2::-1]; KM=cv2.resize(FL.KM,(W,H),interpolation=3)
def oku(f,ss,n,vf=''):
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',f'{ss:.4f}','-i',f,'-an','-vf',f'{vf}fps={F},scale={W}:{H}:flags=area,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3); son=None
    for i in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: son=np.frombuffer(b,np.uint8).reshape(H,W,3)
        yield son
    p.stdout.close(); p.wait()
i,n=int(sys.argv[2]),int(sys.argv[3]); K0,K1=N*i//n,N*(i+1)//n; tab=oku(TABAN,K0/F,K1-K0)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-threads','2','-pix_fmt','yuv420p','-g','48',sys.argv[1]],stdin=subprocess.PIPE)
RG="curves=all='0/0 0.25/0.226 0.75/0.774 1/1',colorbalance=rs=-.024:bs=.032:rh=.016:bh=-.024,"
yz=[]
for c in C:
    a,b=round(c['a']*F),round(c['b']*F); u,v=max(a,K0),min(b,K1)
    if u>=v: continue
    yeni=c['tur']=='s' and c['ad'] in Y; L=oku(f"{S}/{c['ad']}.mp4",(u-a)/F,v-u,RG) if yeni else None
    for k in range(u,v):
        g=next(tab); t=k/F
        if yeni:
            g=FL.efekt(cv2.multiply(next(L),KM,scale=1/255.),t)
            if any(s<=t<s+m for s,m,*_ in FL.CAGRI): g=cv2.resize(FL.abone(cv2.resize(g,(2560,1440)),t),(W,H),interpolation=cv2.INTER_AREA)
        elif c['tur']=='s' and c['ad'] not in AYNI: g=(g*(1-ea)+ec*ea+.5).astype(np.uint8)
        p.stdin.write(g.tobytes())
p.stdin.close(); p.wait(); print('TAMAM',i)
