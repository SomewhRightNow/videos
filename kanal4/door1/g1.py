# g1.py : 'dev dalga' cekimi = dogrudan gercek goruntu (48526), gogu firtina bulutuyla (22436) degistirilir, hafif yaklasma + el titremesi. python3 g1.py [deneme_sn,..]
import sys,os,subprocess,math,numpy as np,cv2; sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); import gercek_su as GS; from gercek_su import ss,f32
DK=os.environ.get('DIK')=='1'; W,H=(1440,2560) if DK else (2560,1440); T=float(os.environ.get('SURE','6.42')); N=round(T*24); O='/dev/shm/door/s%s/%s.mp4'%('d' if DK else '',os.environ.get('AD','g1'))
def kare(t,W=W,H=H):
    a=GS.renk(GS.klip(48526).al(1.55+.90*t).astype(f32)/255,1.06,.55,1.22,(.86,1.,1.02),.93); g=GS.klip(22436).al(3.+.8*t); g=g[:int(g.shape[0]*.47),:int(g.shape[1]*.62)]; h,w=a.shape[:2]; yu=.291
    g=GS.renk(cv2.resize(g,(w,int(h*yu)+26),interpolation=3).astype(f32)/255,.62,.10,2.,(.93,1.,1.06)); G=np.zeros_like(a); G[:len(g)]=g; Y=(np.arange(h,dtype=f32)/h)[:,None]; y=a.mean(-1); m=(1-ss(Y,yu-.006,yu+.006))*np.ones((1,w),f32); a=a*(1-m[...,None])+G*m[...,None]; a=a*.93+np.array([.052,.050,.030],f32)*(1-np.exp(-a*0-1.2))      # gok + golgeleri hafif ac
    p=np.exp(-((Y-yu)/.05)**2)[...,None]*.42; a=a*(1-p)+np.array([.30,.27,.235],f32)*p                                                                                                    # ufuk pusu
    s=W/w*(1.06+.15*t/T) if not DK else H/h*(1.03+.12*t/T); cx,cy=(.53,.48) if not DK else (.50,.50); dx=.0035*math.sin(t*2.1)+.0016*math.sin(t*5.3+1); dy=.0045*math.sin(t*1.7+2)+.0018*math.sin(t*6.1)
    M=np.array([[s,0,W/2-s*w*(cx+dx)],[0,s,H/2-s*h*(cy+dy)]],f32); M[1,2]=min(0,max(M[1,2],H-s*h)); M[0,2]=min(0,max(M[0,2],W-s*w)); b=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); b=cv2.addWeighted(b,1.45,cv2.GaussianBlur(b,(0,0),3),-.45,0)
    x=np.clip(b*1.1,0,1); return GS.bitis((x+.30*(x*x*(3-2*x)-x)).astype(f32),t,{})
if __name__=='__main__':
    if len(sys.argv)>1:
        cv2.imwrite('/dev/shm/k/m.jpg',np.vstack([cv2.resize(kare(float(x)),(W//3,H//3),interpolation=3) for x in sys.argv[1].split(',')]),[1,90]); sys.exit()
    e=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 12 -preset veryfast -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {O}'.split(),stdin=subprocess.PIPE); [e.stdin.write(kare(n/24).tobytes()) for n in range(N)]; e.stdin.close(); e.wait(); print('TAMAM g1',N)
