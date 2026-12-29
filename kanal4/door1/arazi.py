# arazi.py : gercek uydu goruntusu (Sentinel-2 cloudless 2016, EOX, CC BY 4.0) + yukseklik (Terrarium: SRTM/GEBCO) -> /dev/shm/door/hr2/{genis,yakin}.{jpg,npz}
import os,math,subprocess,numpy as np,cv2; from concurrent.futures import ThreadPoolExecutor
D='/dev/shm/door/hr2'; os.makedirs(D+'/t',exist_ok=True); LO,LA=-5.1338,48.4225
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
    if ad=='yakin':                                              # yakin karolarda deniz tabani yok: derinligi genis haritadan al
        q=np.load(D+'/genis_ham.npz'); X,Y=np.meshgrid(np.arange(W),np.arange(H)); u=2**(int(q['z'])-z); mx=((x0+X/256)*u-int(q['x0']))*256; my=((y0+Y/256)*u-int(q['y0']))*256; G=cv2.remap(q['E'],mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC); E=np.where(E<=.5,np.minimum(G,-2),E)
    else: np.savez(f'{D}/genis_ham.npz',E=E,z=z,x0=x0,y0=y0)
    # renk: kara = uydu (canlandirilmis) ; deniz = derinlige gore + kiyi kopugu
    deniz=(E<=.5).astype(np.uint8); deniz=cv2.morphologyEx(deniz,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); mpp=156543*math.cos(math.radians(LA))/2**z
    ds=cv2.distanceTransform(deniz,cv2.DIST_L2,5)*mpp; k=S.astype(np.float32)/255; g=k.mean(2,keepdims=True); k=np.clip(g+(k-g)*1.35,0,1); k=np.clip((k*1.75)**.92,0,1)
    d=np.clip(-cv2.GaussianBlur(E,(0,0),2.),0,220); u=(d/130)[...,None]; a=np.array([.42,.36,.10]); c=np.array([.21,.115,.022]); s_=np.array([.105,.05,.010]); su=np.where(u<.35,a+(c-a)*np.clip(u/.35,0,1),c+(s_-c)*np.clip((u-.35)/.65,0,1))
    R=np.random.default_rng(4); n=sum(cv2.resize(R.random((max(2,H//q),max(2,W//q)),np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for q,w in ((4,.3),(9,.3),(23,.4)))
    kop=np.clip(1-ds/(900 if z<11 else 260),0,1)*np.clip((n-.38)*4,0,1); su=su*(1-.75*kop[...,None])+np.array([.95,.93,.88])*.75*kop[...,None]; m=cv2.GaussianBlur(deniz.astype(np.float32),(0,0),.8)[...,None]; o=k*(1-m)+su*m
    cv2.imwrite(f'{D}/{ad}.jpg',np.clip(o*255+.5,0,255).astype(np.uint8),[1,95]); cv2.imwrite(f'{D}/{ad}_m.png',(m[...,0]*255).astype(np.uint8))
    np.savez(f'{D}/{ad}.npz',E=np.where(deniz>0,0,np.maximum(E,0)).astype(np.float32),z=z,x0=x0,y0=y0); print(ad,W,H,'yuksek',E.max(),'derin',E.min(),flush=True)
if __name__=='__main__': kur('genis',9,(-7.9,47.0,-.9,50.1)); kur('yakin',12,(-5.50,48.20,-4.60,48.62))
