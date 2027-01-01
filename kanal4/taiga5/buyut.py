# buyut.py : kirpma + Real-ESRGAN (realesr-general-x4v3, CPU) -> /dev/shm/taiga/su/<ad>.mp4 2560x1440. buyut.py ad...
import sys,os,subprocess,numpy as np,torch,cv2,time; sys.path[:0]=['/home/user/Filmler/kanal4/taiga5','/home/user/Filmler/_engine/tools']
import torch.nn as nn,torch.nn.functional as F; from plan import cekim
K=dict(l7=(.77,.43,.46),r8=(.67,.5,.60),i4=(.50,.60,.46),d2=(.33,.74,.52),d3=(.67,.5,.66),d9=(.53,.82,.36),d12=(.76,.62,.47),c4=(.81,.25,.38),g3x=(.5,.5,1.),r4x=(.5,.5,1.),d8x=(.5,.5,1.))
class N(nn.Module):
    def __init__(s,c=32,f=64):
        super().__init__(); s.body=nn.ModuleList([nn.Conv2d(3,f,3,1,1),nn.PReLU(f)])
        for _ in range(c): s.body.append(nn.Conv2d(f,f,3,1,1)); s.body.append(nn.PReLU(f))
        s.body.append(nn.Conv2d(f,48,3,1,1)); s.up=nn.PixelShuffle(4)
    def forward(s,x):
        o=x
        for m in s.body: o=m(o)
        return s.up(o)+F.interpolate(x,scale_factor=4,mode='nearest')
torch.set_num_threads(int(os.environ.get('TH','2'))); net=N(); sd=torch.load('/home/user/Filmler/_engine/tools/realesr-general-x4v3.pth',map_location='cpu'); net.load_state_dict(sd.get('params',sd)); net.eval(); C={c['ad']:c for c in cekim()}; os.makedirs('/dev/shm/taiga/su',exist_ok=True)
for ad in sys.argv[1:]:
    c=C[ad]; n=int((c['b']-c['a'])*24)+4; cx,cy,w=K[ad]; IZ=dict(d2=([0,.5,1,1.5,2,2.5,3,3.5],[.39,.39,.45,.57,.645,.66,.65,.64])).get(ad); cap=cv2.VideoCapture(f'/dev/shm/taiga/s/{ad}.mp4'); cap.set(1,round(c['of']*24)); t0=time.time(); k=0
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','2560x1440','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'/dev/shm/taiga/su/{ad}.tmp.mp4'],stdin=subprocess.PIPE)
    while k<n:
        r,f=cap.read()
        if not r: break
        if IZ: cx=.39+.8*(float(np.interp(c['of']+k/24,*IZ))-.39)          # kadraj kaseyi izler (ham cekimde kenardan cikiyordu)
        H,W=f.shape[:2]; cw=min(W,H*16/9)*w; ch=cw*9/16; x=int(min(max(0,cx*W-cw/2),W-cw)); y=int(min(max(0,cy*H-ch/2),H-ch)); q=f[y:y+int(ch),x:x+int(cw)]
        q=cv2.resize(q,(768,432) if w>.9 else (640,360),interpolation=cv2.INTER_AREA)
        t=torch.from_numpy(q[...,::-1].copy()).permute(2,0,1).float()[None]/255
        with torch.inference_mode(): o=net(t)[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]
        o=cv2.resize((o*255).round().astype(np.uint8),(2560,1440),interpolation=cv2.INTER_LANCZOS4); b=cv2.resize(q,(2560,1440),interpolation=cv2.INTER_CUBIC); o=cv2.addWeighted(o,.75,b,.25,0); p.stdin.write(o.tobytes()); k+=1
    p.stdin.close(); p.wait(); os.rename(f'/dev/shm/taiga/su/{ad}.tmp.mp4',f'/dev/shm/taiga/su/{ad}.mp4'); print(ad,k,'kare',round((time.time()-t0)/max(1,k),2),'sn/kare',flush=True)
