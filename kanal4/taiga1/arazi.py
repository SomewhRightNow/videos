# arazi.py : gercek uydu goruntusu (Sentinel-2 cloudless 2016, EOX, CC BY 4.0) + yukseklik (Terrarium: SRTM/GEBCO) -> /dev/shm/taiga/hr/{genis,yakin}.{jpg,npz}
import os,math,subprocess,numpy as np,cv2; from concurrent.futures import ThreadPoolExecutor
D='/dev/shm/taiga/hr'; os.makedirs(D+'/t',exist_ok=True); LO,LA=88.4286,51.4617
def tx(lo,z): return (lo+180)/360*2**z
def ty(la,z): r=math.radians(la); return (1-math.asinh(math.tan(r))/math.pi)/2*2**z
def al(a):
    k,z,x,y=a; f=f'{D}/t/{k}_{z}_{x}_{y}'
    u=f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg' if k=='s' else f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
    for _ in range(4):
        if os.path.exists(f) and os.path.getsize(f)>200: break
        subprocess.run(['curl','-s','-f','-m','25','-A','Mozilla/5.0','-o',f,u])
    q=cv2.imread(f,cv2.IMREAD_COLOR); assert q is not None,(a,u); return a,q
def kur(ad,z,b,kucuk=1):
    x0,x1,y0,y1=int(tx(b[0],z)),int(tx(b[2],z)),int(ty(b[3],z)),int(ty(b[1],z)); W,H=(x1-x0+1)*256,(y1-y0+1)*256; S=np.zeros((H,W,3),np.uint8); E=np.zeros((H,W),np.float32)
    J=[(k,z,x,y) for k in 'se' for x in range(x0,x1+1) for y in range(y0,y1+1)]
    with ThreadPoolExecutor(12) as P:
        for (k,_,x,y),q in P.map(al,J):
            s=np.s_[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]
            if k=='s': S[s]=q
            else: q=q.astype(np.float32); E[s]=q[...,2]*256+q[...,1]+q[...,0]/256-32768
    k=S.astype(np.float32)/255; g=k.mean(2,keepdims=True); k=np.clip(g+(k-g)*1.25,0,1); k=np.clip((k*1.7)**.92,0,1)
    cv2.imwrite(f'{D}/{ad}.jpg',np.clip(k*255+.5,0,255).astype(np.uint8),[1,95]); np.savez(f'{D}/{ad}.npz',E=E.astype(np.float32),z=z,x0=x0,y0=y0); print(ad,W,H,'yuksek',E.max(),'alcak',E.min(),flush=True)
if __name__=='__main__': kur('genis',9,(86.2,50.4,91.6,53.6)); kur('yakin',12,(88.20,51.32,88.95,51.72))
