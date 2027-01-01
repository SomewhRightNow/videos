import sys,cv2,numpy as np,json,subprocess; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1'); import katman
def oku(p):
    c=cv2.VideoCapture(p); o=[]
    while 1:
        k,f=c.read()
        if not k: return o
        o.append(f)
of=36; R=json.load(open('/home/user/taiga_tmp/ek/w1_rotor.json'))
katman._p['w1g']=[[(x,(y*540-6)/528) for x,y in q] for q in R]         # 960x528 kirpimina gore
rng=np.random.default_rng(1)
def temizle(f,k):
    h,w=f.shape[:2]; hx,hy=katman._p['w1g'][k][4]; hx*=w; hy*=h; m=np.zeros((h,w),np.uint8)
    cv2.ellipse(m,(int(hx-105),int(hy-39)),(135,17),0,0,360,255,-1); cv2.ellipse(m,(int(hx+38),int(hy-39)),(40,10),0,0,360,255,-1); cv2.fillPoly(m,[np.int32([(hx-9,hy-5),(hx+9,hy-5),(hx+16,hy-38),(hx+52,hy-112),(hx-80,hy-112),(hx-20,hy-38)])],255)
    l=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); ag=cv2.dilate(((l[...,2]<125)&(np.arange(w)[None]>hx+20)).astype(np.uint8),np.ones((7,7),np.uint8)); m[ag>0]=0
    q=4; kc=cv2.resize(f,(w//q,h//q),interpolation=cv2.INTER_AREA); km=(cv2.resize(cv2.dilate(m,np.ones((9,9),np.uint8)),(w//q,h//q),interpolation=cv2.INTER_AREA)>0).astype(np.uint8); r=cv2.inpaint(kc,km,9,cv2.INPAINT_TELEA); r=cv2.GaussianBlur(r,(0,0),2.2); r=cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32)+cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),.8)[...,None]*2
    a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),5)[...,None]; a*=(ag==0)[...,None]; return np.clip(f*(1-a)+r*a,0,255).astype(np.uint8)
if __name__=='__main__':
    for ad in('14b25','14b35'):
        G=oku(f'/dev/shm/g3/out/w1_{ad}.mp4'); O=[katman.pervane(temizle(g,of+i),'w1g',of+i) for i,g in enumerate(G)]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','960x528','-r','24','-i','-','-crf','12','-pix_fmt','yuv420p',f'w1_{ad}_p.mp4'],stdin=subprocess.PIPE); [p.stdin.write(f.tobytes()) for f in O]; p.stdin.close(); p.wait()
        k=[cv2.resize(x[20:330,280:760],None,fx=1.8,fy=1.8,interpolation=cv2.INTER_CUBIC) for i in(2,20,46) for x in(G[i],O[i])]; cv2.imwrite(f'p_{ad}.jpg',np.vstack([np.hstack(k[j:j+2]) for j in(0,2,4)]))
