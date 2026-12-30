# temiz.py giris.mp4 cikis.mp4 : bitmis cekimde ara kare noktalarini (sis renginde 1-3 px noktalar, YOGUN alanlarda) ortancayla kapatir. Tek tuk kopuk damlasina dokunmaz.
import cv2,numpy as np,sys,subprocess
cv2.setNumThreads(1); p,o=sys.argv[1:3]; v=cv2.VideoCapture(p); W,H=int(v.get(3)),int(v.get(4)); F=v.get(5)
e=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',f'{F:g}','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-threads','2','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE); K=np.ones((3,3),np.uint8); T=n=0
while True:
    ok,g=v.read()
    if not ok: break
    x=cv2.cvtColor(g,6); m=cv2.medianBlur(x,9); d=(cv2.absdiff(x,m)>9).astype(np.uint8); N,l,s,c=cv2.connectedComponentsWithStats(d,connectivity=8); k=(s[:,4]<=16)&(s[:,2]<=6)&(s[:,3]<=6); k[0]=False; n+=1
    if k.sum()>=20:
        q=c[k].astype(int); parlak=(x.astype(np.int16)-m)[np.clip(q[:,1],0,H-1),np.clip(q[:,0],0,W-1)]>14; h=np.zeros((H//40+1,W//40+1),np.float32); np.add.at(h,(q[parlak,1]//40,q[parlak,0]//40),1.); h=cv2.blur(h,(3,3))*9          # 120 px komsulukta nokta sayisi
        yog=h[np.clip(c[:,1].astype(int)//40,0,h.shape[0]-1),np.clip(c[:,0].astype(int)//40,0,h.shape[1]-1)]>=9; y=(k&yog)[l]
        if y.any(): y=cv2.dilate(y.astype(np.uint8),K)>0; g=g.copy(); g[y]=cv2.medianBlur(g,9)[y]; T+=1
    e.stdin.write(g.tobytes())
e.stdin.close(); e.wait(); print(p.split('/')[-1],n,'kare,',T,'karede temizlendi')
