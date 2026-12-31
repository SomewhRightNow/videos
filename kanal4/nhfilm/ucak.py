# ucak.py : 787-8 (FlightGear 787-8, GPLv2) -> Blender nesnesi. kur(teker=False) -> kok bos (burun +Y'ye bakar, z yukari, metre)
import bpy,sys,math,os
sys.path.insert(0,'/home/user/Filmler/kanal4/nhfilm'); import ac3d
Y='/dev/shm/uf/m/787-8/Models/787-8.ac'
def kur(teker=False,gece=0.,fan=True):
    R=ac3d.yukle(Y,lambda o:o['ad'] not in('l.surge','r.surge','cargo_inside','cargo_door','fog') and (teker or not any(k in o['par']+o['ad'] for k in('NoseGear','RightGear','LeftGear','NoseWheel','NGear'))) and not(fan and o['ad'] in('eng1fan','eng2fan')) and 'windows-light' not in o['ad'])
    k=bpy.data.objects.new('ucak',None); bpy.context.collection.objects.link(k)
    for o in R: o.parent=k
    k.rotation_euler=(0,0,-math.pi/2); d=bpy.data.objects.new('ucak_dis',None); bpy.context.collection.objects.link(d); k.parent=d
    D=os.path.dirname(Y); os.path.exists(D+'/BOYA.png') or boya(); BY=bpy.data.images.load(D+'/BOYA.png'); PN=bpy.data.images.load(D+'/PENCERE.png'); PN.colorspace_settings.name='Non-Color'
    for m in {s.material for o in R for s in o.material_slots if s.material}:
        n=m.node_tree.nodes.get('Image Texture'); b=m.node_tree.nodes['Principled BSDF']; A=b.inputs['Alpha']
        for l in list(A.links): m.node_tree.links.remove(l)
        if n and n.image.name.startswith('BOE'):
            n.image=BY; e=m.node_tree.nodes.new('ShaderNodeTexImage'); e.image=PN; x=m.node_tree.nodes.new('ShaderNodeMath'); x.operation='MULTIPLY'; x.inputs[1].default_value=gece; m.node_tree.links.new(e.outputs[0],x.inputs[0]); m.node_tree.links.new(x.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=(1,.74,.42,1)
    for m in {s.material for o in R for s in o.material_slots if s.material}:
        b=m.node_tree.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.08; b.inputs['Roughness'].default_value=.38
        if m.node_tree.nodes.get('Image Texture') is None:
            c=b.inputs['Base Color'].default_value; 
    for o in R:
        if 'chrome' in o.name or 'slat' in o.name and not o.get('tex') or 'tailcone' in o.name:
            m=bpy.data.materials.get('krom') or bpy.data.materials.new('krom'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.72,.74,.77,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.22; o.data.materials.clear(); o.data.materials.append(m); [setattr(p,'material_index',0) for p in o.data.polygons]
    for o in R:
        if o.name.split('.')[0] in('no1enge','no2enge','no1engl','no2engl','lhreverser','rhreverser','chrome','eng1fanb','eng2fanb','ltailcone','rtailcone'):
            u=o.modifiers.new('s','SUBSURF'); u.levels=u.render_levels=2; u.boundary_smooth='PRESERVE_CORNERS' if 'fanb' not in o.name else 'ALL'
            for e in o.data.edges: e.use_edge_sharp=False
        if o.name.startswith('windscreen'):
            m=bpy.data.materials.new('cam'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.008,.010,.013,1); b.inputs['Roughness'].default_value=.06; b.inputs['Coat Weight'].default_value=1; b.inputs['Emission Color'].default_value=(1,.55,.25,1); b.inputs['Emission Strength'].default_value=.05*gece/3; o.data.materials.clear(); o.data.materials.append(m); [setattr(p,'material_index',0) for p in o.data.polygons]
    return d,R
def boya():
    """markasiz boya: BOE2 uzerinden kapi/pencere yerleri okunur, 8K temiz doku + isikli pencere maskesi"""
    import cv2,numpy as np
    D=os.path.dirname(Y); a=cv2.imread(D+'/Liveries/BOE2.png')[...,:3]; n=8192; q=n//2048; o=cv2.resize(a,(n,n),interpolation=cv2.INTER_LANCZOS4); g=int(1110*q); o[:g]=(243,242,240)
    K=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); H=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); gm=((K<130)&(H[...,1]<110)).astype(np.uint8); ms=np.zeros((n,n),np.uint8)
    for (y0,y1) in((330,420),(870,950)):
        N,_,st,_=cv2.connectedComponentsWithStats(gm[y0:y1]); 
        for x,y,w,h,s in st[1:]:
            if 7<=w<=16 and 10<=h<=22 and s>60:
                cx,cy=(x+w/2)*q,(y0+y+h/2)*q; W,Hh=11.5*q/2,19*q/2; b=np.array([[cx-W,cy-Hh],[cx+W,cy+Hh]]).astype(int)
                for im,r,c in((o,1.0,(190,186,180)),(o,.82,(38,30,24)),(ms,.80,255)):
                    w2,h2=W*r,Hh*r; rr=int(w2*.75); p0=(int(cx-w2),int(cy-h2)); p1=(int(cx+w2),int(cy+h2)); cv2.rectangle(im,(p0[0]+rr,p0[1]),(p1[0]-rr,p1[1]),c,-1); cv2.rectangle(im,(p0[0],p0[1]+rr),(p1[0],p1[1]-rr),c,-1)
                    for u,v in((p0[0]+rr,p0[1]+rr),(p1[0]-rr,p0[1]+rr),(p0[0]+rr,p1[1]-rr),(p1[0]-rr,p1[1]-rr)): cv2.circle(im,(u,v),rr,c,-1,cv2.LINE_AA)
    for xs,(y0,y1) in(((383,742,1289,1580),(349,416)),((437,730,1277,1636),(884,948))):      # kapilar: ince derz
        for x in xs: x0,x1=(x-16)*q,(x+16)*q; cv2.rectangle(o,(x0,y0*q),(x1,y1*q),(168,166,162),3,cv2.LINE_AA); cv2.circle(o,((x0+x1)//2,(y0+24)*q),9,(60,54,48),-1,cv2.LINE_AA)
    for x in range(0,2048,96):                                                              # govde panel derzleri
        for y0,y1 in((285,545),(810,1105)): cv2.line(o,(x*q,y0*q),(x*q,y1*q),(222,221,219),2,cv2.LINE_AA)
    E=o[1110*q:1512*q,0:740*q]; hs=cv2.cvtColor(E,cv2.COLOR_BGR2HSV); mk=cv2.dilate((hs[...,1]>25).astype(np.uint8),np.ones((41,41))); E[mk>0]=(242,242,242)      # motor amblemi silinir
    t=np.array([[-6,-6],[110,-6],[372,265],[372,300],[88,300]]); u=np.array([[2054,528],[1950,528],[1668,790],[1668,830],[1960,840]])
    for P in(t,u): m=np.zeros((n,n),np.uint8); cv2.fillPoly(m,[P*q],255); m[:0]=0; o[m>0]=(74,34,12)
    for P in(np.array([[-6,120],[150,-6],[200,40],[20,300],[-6,300]]),): pass
    # kuyrukta tek ince turuncu serit
    cv2.line(o,(40*q,250*q),(300*q,190*q),(40,140,245),16*q//2,cv2.LINE_AA); cv2.line(o,((2048-40)*q,784*q),((2048-300)*q,724*q),(40,140,245),16*q//2,cv2.LINE_AA)
    r=np.random.default_rng(3); k=cv2.resize(r.normal(0,1,(256,256)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC); o[:g]=np.clip(o[:g].astype(np.float32)*(1+k[:g,:,None]*.006),0,255).astype(np.uint8)
    cv2.imwrite(D+'/BOYA.png',o); cv2.imwrite(D+'/PENCERE.png',ms); return ms.mean()
