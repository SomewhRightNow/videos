#!/usr/bin/env python3
"""Dubai (OSM, ODbL) -> Blender npz. Burj = 0,0 ; x doğu, y kuzey ; salıncak hattı: yön 345°, batıya 100 m."""
from ortak import *
import numpy as np,mapbox_earcut as ec,os
from shapely.geometry import box
from shapely.strtree import STRtree
from shapely import prepare
C='/dev/shm/swing2/npz/'; os.makedirs(C,exist_ok=True); rng=np.random.default_rng(4); BR=math.radians(345); D=np.array([math.sin(BR),math.cos(BR)]); Y=np.array([-D[1],D[0]]); OFF=100.
def ucgen(p):
    P=[np.array(p.exterior.coords)[:-1,:2]]+[np.array(i.coords)[:-1,:2] for i in p.interiors]; P=[q for q in P if len(q)>2]; v=np.vstack(P).astype(np.float64); return v,ec.triangulate_float64(v,np.cumsum([len(q) for q in P]).astype(np.uint32)).reshape(-1,3)
def duz(ad,G,z,ren=None):
    vs=[];fs=[];rs=[];n=0
    for k,p in enumerate(G):
        if p.area<1: continue
        v,t=ucgen(p); vs.append(np.c_[v,np.full(len(v),z)]); fs.append(t+n); n+=len(v); rs.append(np.full(len(v),rng.random()))
    v=np.vstack(vs); f=np.vstack(fs); a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; k=np.cross(b-a,c-a)[:,2]<0; f[k]=f[k][:,::-1]; np.savez(C+ad+'.npz',v=v.astype('f4'),f=f.astype('i4'),r=np.concatenate(rs).astype('f4')); print(ad,len(v),len(f),flush=True)
def kutu(liste,ad,taban=-3.):   # liste: (poligon, alt, üst, ren) -> duvar + çatı
    DV=[];DF=[];DU=[];DC=[];CV=[];CF=[];CC=[];nd=nc=0
    for p,z0,z1,ren in liste:
        for ring in [p.exterior]+list(p.interiors):
            r=np.array(ring.coords)[:,:2]
            if (ring is p.exterior)!=ring.is_ccw: r=r[::-1]
            L=np.r_[0,np.cumsum(np.hypot(*np.diff(r,axis=0).T))]; m=len(r)-1; a0=np.full(m,z0); a1=np.full(m,z1)
            DV.append(np.stack([np.c_[r[:-1],a0],np.c_[r[1:],a0],np.c_[r[1:],a1],np.c_[r[:-1],a1]],1).reshape(-1,3)); i=np.arange(m)*4+nd; DF.append(np.c_[i,i+1,i+2,i+3]); nd+=4*m
            DU.append(np.stack([np.c_[L[:-1],a0],np.c_[L[1:],a0],np.c_[L[1:],a1],np.c_[L[:-1],a1]],1).reshape(-1,2)); DC.append(np.full(4*m,ren))
        v,t=ucgen(p); CV.append(np.c_[v,np.full(len(v),z1)]); CF.append(t+nc); nc+=len(v); CC.append(np.full(len(v),ren))
    f=np.vstack(CF); v=np.vstack(CV); a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; k=np.cross(b-a,c-a)[:,2]<0; f[k]=f[k][:,::-1]
    np.savez(C+ad+'_duvar.npz',v=np.vstack(DV).astype('f4'),f=np.vstack(DF).astype('i4'),uv=np.vstack(DU).astype('f4'),r=np.concatenate(DC).astype('f4')); np.savez(C+ad+'_cati.npz',v=v.astype('f4'),f=f.astype('i4'),r=np.concatenate(CC).astype('f4')); print(ad,len(liste),nd//4,nc,flush=True)
su=oku('su'); T=lambda e:e.get('tags',{})
W=unary_union([alan(e) for e in su if T(e).get('natural')=='water']).buffer(0); duz('su',polys(W.simplify(.3)),-.55)
HV=unary_union([alan(e) for e in su if T(e).get('leisure')=='swimming_pool']).buffer(0); duz('havuz',polys(HV),.12)
GEN=dict(motorway=14.6,trunk=14.6,primary=11,secondary=10.5,tertiary=8,residential=7.5,unclassified=7.5,motorway_link=7.5,trunk_link=7.5,primary_link=7,secondary_link=7,tertiary_link=6.5,service=5,living_street=6)
R=[];KAL=[];seg=[];yaya=[];UST=[]
for e in oku('yol'):
    t=T(e); h=t['highway']
    if h in('footway','pedestrian','path','cycleway','steps'):
        if t.get('area')=='yes' and len(e['geometry'])>3: yaya.append(alan(e))
        elif 'tunnel' not in t and t.get('layer','0')[0]!='-': yaya.append(LineString([nk(p) for p in e['geometry']]).buffer(2))
        continue
    if h not in GEN or t.get('tunnel') in('yes','building_passage') or t.get('layer','0').startswith('-'): continue
    se=say(t,'lanes'); w=max(5,se*3.6+.8) if se else GEN[h]; l=LineString([nk(p) for p in e['geometry']])
    if l.length<2: continue
    R.append(l.buffer(w/2,quad_segs=3)); KAL.append(l.buffer(w/2+(2.6 if h!='service' else 1.2),quad_segs=3)); seg.append((l,w,h,t.get('oneway')=='yes',se or round(w/3.6)))
BN=[]; 
for e in oku('bina'):
    if 'building' not in T(e): continue
    for p in polys(alan(e).simplify(.3)):
        if p.area<12: continue
        c=p.representative_point(); d=math.hypot(c.x,c.y)
        if p.contains(Point(0,0)) or p.distance(Point(0,0))<1: continue
        h=yuk(T(e),p.area)
        if h is None: h=rng.uniform(6,9.5) if p.area<500 else rng.uniform(9,16) if p.area<2500 else rng.uniform(14,24) if d>900 else 22
        BN.append((p,-3.,h,rng.random()*.999+(3 if h>150 else 2 if h>60 else 1 if h>26 else 0)))
agac_=STRtree([b[0] for b in BN])
# parçası olan binaların gövdesi çakışmasın: parça varsa üstüne biner, sorun değil
for e in oku('bina'):
    t=T(e)
    if 'building:part' not in t or 'building' in t: continue
    a=alan(e)
    if a.is_empty or a.distance(Point(0,0))<75: continue
    h=yuk(t,0); 
    if h: BN+=[(p,say(t,'min_height','building:min_height') or 0.,h,rng.random()*.999+(3 if h>150 else 2 if h>60 else 1 if h>26 else 0)) for p in polys(a) if p.area>6]
BN=[(p,a,h+.25*((i*.618)%1),r) for i,(p,a,h,r) in enumerate(BN)]; kutu(BN,'bina')
BJ=[]
for e in oku('bina'):
    t=T(e)
    if 'building:part' in t:
        a=alan(e)
        if not a.is_empty and a.distance(Point(0,0))<75: BJ+=[(p,say(t,'min_height') or -1.,yuk(t,0) or 15.,0.) for p in polys(a)]
BJ=[(p,a,612. if 140<p.area<160 and b==710 else b,r) for p,a,b,r in BJ]; BJ.sort(key=lambda q:q[2]); kutu(BJ,'burj'); print([(round(b[0].area),b[1],b[2]) for b in BJ])
yol=unary_union(R).difference(W.buffer(1) if 0 else Polygon()); BU=unary_union([b[0] for b in BN if b[1]<1 and b[0].distance(Point(0,0))<2600]).buffer(0); yol=yol.difference(BU); duz('yol',polys(yol.simplify(.25)),.10)
kd=unary_union(KAL).difference(yol).difference(W).difference(BU); duz('kaldirim',polys(kd.simplify(.25)),.14)
G=[alan(e) for e in su if T(e).get('leisure') in('park','garden') or T(e).get('landuse')=='grass']; ya=unary_union(yaya).buffer(0)
yes=unary_union(G).buffer(0).difference(unary_union(KAL)).difference(W).difference(HV).difference(BU).difference(ya); duz('yesil',polys(yes.simplify(.3)),.11); duz('yaya',polys(ya.difference(yol).difference(W).difference(BU).simplify(.3)),.16)
kare=box(-26000,-26000,26000,26000); duz('zemin',polys(kare.difference(W.simplify(.3))),0.)
# göl kenarı duvarı
vs=[];fs=[];n=0
for p in polys(W.simplify(.3)):
    for ring in [p.exterior]+list(p.interiors): r=np.array(ring.coords)[:,:2]; m=len(r); vs.append(np.vstack([np.c_[r,np.full(m,-3.)],np.c_[r,np.full(m,.03)]])); i=np.arange(m-1); fs.append(np.vstack([np.c_[i,i+1,i+1+m],np.c_[i,i+1+m,i+m]])+n); n+=2*m
np.savez(C+'rihtim.npz',v=np.vstack(vs).astype('f4'),f=np.vstack(fs).astype('i4'))
# şerit çizgileri + arabalar
YB=STRtree(polys(yol)); [prepare(q) for q in YB.geometries]
SV=[];A=[];LM=[]; kesis=STRtree([s[0] for s in seg])
for l,w,h,tek,se in seg:
    if l.distance(Point(0,0))>1900: continue
    if h!='service':
        se=max(1,int(se)); O=[(-w/2+.35,0),(w/2-.35,0)]+[(-w/2+w*k/se,0 if (not tek and k*2==se) else 1) for k in range(1,se)]
        for o,kes in O:
            s=0. 
            while s<l.length-1:
                b=min(s+(3. if kes else 12.),l.length); p,q=l.interpolate(s),l.interpolate(b); dx,dy=q.x-p.x,q.y-p.y; u=math.hypot(dx,dy); s+=9. if kes else 12.
                if u<.5: continue
                nx,ny=-dy/u,dx/u; e_=.09
                if not kes and abs(o)>.01:   # kenar çizgisi yalnız yolun gerçekten bittiği yerde
                    k_=1 if o>0 else -1; mx,my=(p.x+q.x)/2,(p.y+q.y)/2
                    if any(YB.geometries[j].contains(Point(a_+nx*(o+k_*.9),b_+ny*(o+k_*.9))) for a_,b_ in((p.x,p.y),(mx,my),(q.x,q.y)) for j in YB.query(Point(a_+nx*(o+k_*.9),b_+ny*(o+k_*.9)))): continue
                elif len(kesis.query(Point((p.x+q.x)/2,(p.y+q.y)/2).buffer(1),'intersects'))>1: continue
                SV.append([(p.x+nx*(o+k),p.y+ny*(o+k),.125) for k in(-e_,e_)]+[(q.x+nx*(o+k),q.y+ny*(o+k),.125) for k in(e_,-e_)])
        if l.distance(Point(0,0))<900:
            for s in np.arange(8,l.length,34): p=l.interpolate(s); q=l.interpolate(min(s+1,l.length)); a=math.atan2(q.y-p.y,q.x-p.x); LM.append((p.x-math.sin(a)*(w/2+1.2),p.y+math.cos(a)*(w/2+1.2),a))
    for k in range(max(1,int(se))):
        o=-w/2+w*(k+.5)/max(1,int(se))
        for s in np.arange(rng.uniform(0,30),l.length-3,1):
            if rng.random()>(.030 if h!='service' else .008): continue
            p=l.interpolate(s); q=l.interpolate(s+1); a=math.atan2(q.y-p.y,q.x-p.x); ters=(not tek) and o>0; A.append((p.x-math.sin(a)*o,p.y+math.cos(a)*o,a+(math.pi if ters else 0)))
v=np.array(SV).reshape(-1,3); f=np.arange(len(v)).reshape(-1,4); np.savez(C+'serit.npz',v=v.astype('f4'),f=f.astype('i4')); print('şerit',len(f))
A=np.array(A); from scipy.spatial import cKDTree
al=[];kt=None; g={}
for i in rng.permutation(len(A)):
    k=(int(A[i,0]//7),int(A[i,1]//7)); 
    if any((k[0]+a,k[1]+b) in g and np.hypot(*(A[i,:2]-g[(k[0]+a,k[1]+b)]))<(6.2 if 1 else 0) and abs(np.sin(A[i,2]-A[i,2]))<1 for a in(-1,0,1) for b in(-1,0,1)): continue
    g[k]=A[i,:2]; al.append(i)
A=A[al]; np.save(C+'araba.npy',A.astype('f4')); print('araba',len(A))
LM=np.array([q for i,q in enumerate(LM) if not yol.buffer(.3).contains(Point(q[:2]))] if len(LM)<1500 else LM); np.save(C+'lamba.npy',LM.astype('f4')); print('lamba',len(LM))
# ağaç: gerçek noktalar + sıra + yeşil alan dolgusu + yol kenarı hurması ; salıncak koridoru boş
P=[];yp=polys(yes)
def kor(x,y): s=x*Y[0]+y*Y[1]; u=x*D[0]+y*D[1]; return abs(s-OFF)<7 and abs(u)<115
for e in su:
    t=T(e)
    if t.get('natural')=='tree': P.append((*nk(e),rng.uniform(7,11),1))
    if t.get('natural')=='tree_row':
        l=LineString([nk(p) for p in e['geometry']]); P+=[(q.x,q.y,rng.uniform(8,11),1) for q in(l.interpolate(s) for s in np.arange(0,l.length,8))]
for p in yp:
    if p.area<25: continue
    x0,y0,x1,y1=p.bounds; n=int((x1-x0)*(y1-y0)/46)+1; Q=rng.uniform((x0,y0),(x1,y1),(min(n,60000),2)); prepare(p); P+=[(x,y,rng.uniform(5,9) if k<.55 else rng.uniform(8,12),0 if k<.55 else 1) for (x,y),k in zip(Q,rng.random(len(Q))) if p.contains(Point(x,y))]
for l,w,h,tek,se in seg:
    if h in('service','motorway','motorway_link') or l.distance(Point(0,0))>1500: continue
    for s in np.arange(4,l.length,11):
        p=l.interpolate(s); q=l.interpolate(min(s+1,l.length)); a=math.atan2(q.y-p.y,q.x-p.x)
        for k in(-1,1): P.append((p.x-math.sin(a)*(w/2+1.7)*k,p.y+math.cos(a)*(w/2+1.7)*k,rng.uniform(8,11),1))
yb=STRtree(polys(yol)); YP=polys(yol); wb=STRtree(polys(W)); O=[];g={}
for x,y,h,t in P:
    if kor(x,y): continue
    q=Point(x,y); k=(int(x//4),int(y//4))
    if k in g or len(yb.query(q,'intersects')) or len(wb.query(q,'intersects')) or len(agac_.query(q.buffer(1.5),'intersects')): continue
    if math.hypot(x,y)<62 and any(b[0].distance(q)<3 for b in BJ[:8]): continue
    g[k]=1; O.append((x,y,h,t))
np.save(C+'agac.npy',np.array(O,'f4')); print('ağaç',len(O))

# çatı klimaları
K=[]
for p,a,h,r in BN:
    d=p.distance(Point(0,0))
    if d>2300 or a>1 or p.area<150: continue
    x0,y0,x1,y1=p.bounds; q=p.buffer(-3)
    if q.is_empty: continue
    n=int(min(600,p.area/(190 if d<1000 else 400)))+1
    for x,y in rng.uniform((x0,y0),(x1,y1),(n*2,2)):
        if q.contains(Point(x,y)): K.append((x,y,h,rng.uniform(.7,1.5),rng.integers(0,4)*1.5708))
np.save(C+'klima.npy',np.array(K,'f4')); print('klima',len(K))
