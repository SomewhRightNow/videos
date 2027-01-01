#!/usr/bin/env python3
"""Paris'in gerçek verisi (IGN BD TOPO, Etalab 2.0 + Ville de Paris les-arbres ODbL) -> Blender için npz. Yerel koordinat: kule = 0,0; x doğu, y kuzey, z kule zemininden."""
import json,math,numpy as np,mapbox_earcut as ec
from shapely.geometry import shape,Point,LineString,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
V='/dev/shm/sal/veri/'; X,Y=648235.88,6862268.36
def yer(g): 
    from shapely.affinity import translate
    from shapely import force_2d
    return translate(force_2d(g),-X,-Y)
def ucgen(p):
    P=[np.array(p.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in p.interiors]; P=[q for q in P if len(q)>2]
    v=np.vstack(P).astype(np.float64); return v,ec.triangulate_float64(v,np.cumsum([len(q) for q in P]).astype(np.uint32)).reshape(-1,3)
def polys(g):
    if g.is_empty: return []
    if g.geom_type=='Polygon': return [g]
    return [q for q in getattr(g,'geoms',[]) if q.geom_type=='Polygon']
def duz(ad,G,z):
    vs=[];fs=[];n=0
    for p in G:
        if p.area<1: continue
        v,t=ucgen(p); vs.append(np.c_[v,np.full(len(v),z)]); fs.append(t+n); n+=len(v)
    v=np.vstack(vs); f=np.vstack(fs); a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; k=np.cross(b-a,c-a)[:,2]<0; f[k]=f[k][:,::-1]; np.savez(V+ad+'.npz',v=v.astype('f4'),f=f.astype('i4')); print(ad,len(v),len(f),flush=True)
# SU
W=unary_union([yer(shape(f['geometry'])).buffer(0) for f in json.load(open(V+'surface_hydrographique.json')) if f['geometry']]); duz('su',polys(W),-6.0)
# YOL (kaldırım + asfalt)
R=[];K=[];seg=[]
for f in json.load(open(V+'troncon_de_route.json')):
    p=f['properties']
    if str(p.get('position_par_rapport_au_sol') or '0').startswith('-') or p['nature'] in('Sentier','Escalier','Chemin'): continue
    g=yer(shape(f['geometry'])); w=p.get('largeur_de_chaussee') or 5
    if g.distance(Point(0,0))<95: continue
    R.append(g.buffer(w/2,quad_segs=3)); K.append(g.buffer(w/2+3.2,quad_segs=3))
    for q in (getattr(g,'geoms',None) or [g]): seg.append((list(q.coords),w))
yol=unary_union(R); duz('yol',polys(yol.simplify(.3)),.12)
# YEŞİL
G=[yer(shape(f['geometry'])).buffer(0) for f in json.load(open(V+'zone_de_vegetation.json')) if f['geometry']]
yes=unary_union(G).difference(yol).difference(W); duz('yesil',polys(yes.simplify(.4)),.06)
# BİNA: duvar (uv: metre), mansart çatı, düz tepe
DV=[];DF=[];DU=[];DC=[];CV=[];CF=[];CC=[];nd=nc=0; rng=np.random.default_rng(3); ayak=[]
for f in json.load(open(V+'bina.json')):
    h=f['properties'].get('hauteur') or (f['properties'].get('nombre_d_etages') or 2)*3.1
    if not f['geometry']: continue
    for p in polys(yer(shape(f['geometry'])).buffer(0).simplify(.25)):
        if p.area<14 or h<2.2: continue
        c=p.centroid
        if math.hypot(c.x,c.y)<70: continue          # kulenin kendisi: elle modellenir
        ayak.append(p); ren=rng.random(); man=12<h<32 and p.area>60; hd=h-4.2 if man else h
        ust=p
        if man:
            q=p.buffer(-1.7,join_style=2)
            if q.geom_type=='Polygon' and not q.is_empty and len(q.interiors)==len(p.interiors): ust=q
            else: man=False; hd=h
        for ring in [p.exterior]+list(p.interiors):
            r=np.array(ring.coords)
            if ring is p.exterior and not ring.is_ccw or ring is not p.exterior and ring.is_ccw: r=r[::-1]
            L=np.r_[0,np.cumsum(np.hypot(*np.diff(r,axis=0).T))]; m=len(r)-1
            a=np.c_[r[:-1],np.zeros(m)-8]; b=np.c_[r[1:],np.zeros(m)-8]; c_=np.c_[r[1:],np.full(m,hd)]; d=np.c_[r[:-1],np.full(m,hd)]
            DV.append(np.stack([a,b,c_,d],1).reshape(-1,3)); i=np.arange(m)*4+nd; DF.append(np.c_[i,i+1,i+2,i+3]); nd+=4*m
            z=np.zeros(m)-8; t=np.full(m,hd); DU.append(np.stack([np.c_[L[:-1],z],np.c_[L[1:],z],np.c_[L[1:],t],np.c_[L[:-1],t]],1).reshape(-1,2)); DC.append(np.full(4*m,ren))
        v,t=ucgen(ust); CV.append(np.c_[v,np.full(len(v),h)]); CF.append(t+nc); base=nc; nc+=len(v); CC.append(np.full(len(v),ren+(2 if man else 0)))
        if man:  # eğimli mansart: alt halka -> üst halkada en yakın izdüşüm
            from shapely.ops import nearest_points
            for ro,ru in zip([p.exterior]+list(p.interiors),[ust.exterior]+list(ust.interiors)):
                r=np.array(ro.coords)[:-1]; s=np.array([ru.interpolate(ru.project(Point(x))).coords[0] for x in r]); m=len(r)
                CV.append(np.vstack([np.c_[r,np.full(m,hd)],np.c_[s,np.full(m,h)]])); i=np.arange(m); j=(i+1)%m
                CF.append(np.vstack([np.c_[i,j,j+m],np.c_[i,j+m,i+m]])+nc); nc+=2*m; CC.append(np.full(2*m,ren+4))
np.savez(V+'duvar.npz',v=np.vstack(DV).astype('f4'),f=np.vstack(DF).astype('i4'),uv=np.vstack(DU).astype('f4'),r=np.concatenate(DC).astype('f4'))
np.savez(V+'cati.npz',v=np.vstack(CV).astype('f4'),f=np.vstack(CF).astype('i4'),r=np.concatenate(CC).astype('f4')); print('bina',len(ayak),'duvar',nd//4,'çatı',nc,flush=True)
# AĞAÇ: gerçek şehir ağaçları + park dolgusu; salıncak koridoru boş
d=np.array([.7071,-.7071]); yan=np.array([.7071,.7071]); OFF=82.
def koridor(x,y): u=x*d[0]+y*d[1]; s=x*yan[0]+y*yan[1]; return abs(s-OFF)<13 and abs(u)<150
def l93(lon,lat):
    e=0.0818191910428158;n=0.725607765053267;C=11754255.426096;f=math.radians(lat);L=math.atanh(math.sin(f))-e*math.atanh(e*math.sin(f));r=C*math.exp(-n*L);g=n*math.radians(lon-3);return 700000+r*math.sin(g)-X,12655612.049876-r*math.cos(g)-Y
T=[]; ist=STRtree(ayak)
for a in json.load(open(V+'agac.json')):
    p=a['geo_point_2d']; x,y=l93(p['lon'],p['lat']); h=a.get('hauteurenm') or 0
    T.append((x,y,min(max(h,6),24)))
ys=STRtree(polys(yes)); YP=polys(yes); eski=STRtree([Point(t[:2]) for t in T])
orm=[shape(f['geometry']) for f in json.load(open(V+'zone_de_vegetation.json')) if f['properties']['nature'] not in('Haie','Lande ligneuse') and f['geometry']]
for g in orm:
    g=yer(g).buffer(0); x0,y0,x1,y1=g.bounds; n=int(g.area/95)
    P=rng.uniform((x0,y0),(x1,y1),(int(n*(x1-x0)*(y1-y0)/max(g.area,1))+1,2))
    for x,y in P:
        q=Point(x,y)
        if g.contains(q) and not len(eski.query(q.buffer(4),'intersects')): T.append((x,y,rng.uniform(9,17)))
T=[t for t in T if not koridor(*t[:2]) and math.hypot(t[0],t[1])>48 and not len(ist.query(Point(t[:2]),'intersects')) and not yol.contains(Point(t[:2]))] if len(T)<150000 else T
np.save(V+'agac.npy',np.array(T,'f4')); print('ağaç',len(T),flush=True)
# ARABA: yol parçaları üstünde
A=[]
for co,w in seg:
    l=LineString(co)
    if w<5 or l.length<25: continue
    for s in np.arange(rng.uniform(0,20),l.length,rng.choice([14,24,40])):
        p=l.interpolate(s); q=l.interpolate(min(s+1,l.length)); a=math.atan2(q.y-p.y,q.x-p.x); k=rng.choice([-1,1]); o=w*.27
        A.append((p.x-math.sin(a)*o*k,p.y+math.cos(a)*o*k,a+(0 if k<0 else math.pi)))
np.save(V+'araba.npy',np.array(A,'f4')); print('araba',len(A))
# ZEMİN: nehir yatağı oyuk; rıhtım duvarı; köprüler
if True:
    from shapely.geometry import box
    N_=[q for q in polys(W) if q.area>20000]; NE=unary_union(N_); kare=box(-15000,-15000,15000,15000); duz('zemin',polys(kare.difference(NE.simplify(.4))),0.)
    duz('nehir',polys(NE.buffer(1)),-6.2); duz('golet',[q for q in polys(W) if q.area<=20000],.06)
    def kalin(ad,G,z0,z1):
        vs=[];fs=[];n=0
        for p in G:
            for ring in [p.exterior]+list(p.interiors):
                r=np.array(ring.coords)[:,:2]; m=len(r); vs.append(np.vstack([np.c_[r,np.full(m,z0)],np.c_[r,np.full(m,z1)]])); i=np.arange(m-1); fs.append(np.vstack([np.c_[i,i+1,i+1+m],np.c_[i,i+1+m,i+m]])+n); n+=2*m
            v,t=ucgen(p)
            for z in(z0,z1): vs.append(np.c_[v,np.full(len(v),z)]); fs.append(t+n); n+=len(v)
        np.savez(V+ad+'.npz',v=np.vstack(vs).astype('f4'),f=np.vstack(fs).astype('i4')); print(ad,n)
    kalin('rihtim',[q for q in polys(NE.simplify(.4)) if 1],-9,0.02)
    kop=[q for q in polys(unary_union(K).buffer(2).intersection(NE.buffer(4))) if q.area>150]; kalin('kopru',kop,-1.6,.25)
    b=[]   # köprü ayakları
    for q in kop:
        mr=q.minimum_rotated_rectangle; c=list(mr.exterior.coords); a_,b_=LineString(c[:2]),LineString(c[1:3]); uzun=a_ if a_.length>b_.length else b_; kisa=b_ if uzun is a_ else a_; L=uzun.length
        dx,dy=(uzun.coords[1][0]-uzun.coords[0][0])/L,(uzun.coords[1][1]-uzun.coords[0][1])/L; cc=mr.centroid; kn=int(L//34)
        for i in range(1,kn): s=(i/kn-.5)*L; b.append(LineString([(cc.x+dx*s-dy*kisa.length*.46,cc.y+dy*s+dx*kisa.length*.46),(cc.x+dx*s+dy*kisa.length*.46,cc.y+dy*s-dx*kisa.length*.46)]).buffer(2.0,cap_style=3).intersection(q.buffer(.8)))
    kalin('ayak',[w_ for z_ in b for w_ in polys(z_) if 12<w_.area<260],-9,-1.5)
