# yirtik.py [ad...] : ara karelerdeki yirtilmayi olcer. Her kare, komsu iki karenin hareket telafili ortalamasindan ne kadar sapiyor (yerel sicrama yuzdesi)
import sys,os,glob,subprocess,numpy as np,cv2; from concurrent.futures import ThreadPoolExecutor
S='/dev/shm/ball/s/'; A=sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(S+'*.mp4') if 'tmp' not in f)
def ol(ad):
    b=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',S+ad+'.mp4','-vf','scale=640:360,format=gray','-f','rawvideo','-'],capture_output=True).stdout; F=np.frombuffer(b,np.uint8).reshape(-1,360,640).astype(np.float32)
    if len(F)<5: return ad,0,0,0
    r=[]
    for i in range(1,len(F)-1):
        m=np.maximum(F[i-1],F[i+1]); n=np.minimum(F[i-1],F[i+1]); k=np.ones((7,7),np.uint8); m=cv2.dilate(m,k); n=cv2.erode(n,k); r.append(100*float(((F[i]>m+14)|(F[i]<n-14)).mean()))
    r=np.array(r); j=int(r.argmax()); return ad,round(float(np.percentile(r,95)),3),round(float(r.max()),3),round((j+1)/24,2)
with ThreadPoolExecutor(2) as e:
    for x in sorted(e.map(ol,A),key=lambda x:-x[1]): print(*x)
