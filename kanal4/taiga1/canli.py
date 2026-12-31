# canli.py : iskeletli insanlari sahneye getir + canlandir (nefes, bas cevirme, yuruyus)
from orman import *
from mathutils import Quaternion as Q_
def adam(ad,x,y,rot=0.,z=0.,olcek=1.,egik=0.):
    with bpy.data.libraries.load(f'/dev/shm/taiga/kisi/{ad}.blend') as (f,t): t.objects=[ad,ad+'_rig']
    [setattr(i,'filepath','/dev/shm/taiga/ph/'+i.filepath.replace(chr(92),'/').split('/taiga/ph/')[1]) for i in bpy.data.images if '/taiga/ph/' in i.filepath.replace(chr(92),'/')]   # Windows'ta doku yolu (paket.py bastaki yolu cevirir)
    o,g=t.objects; [bpy.context.scene.collection.objects.link(q) for q in (g,o)]; g.location=(x,y,z); g.rotation_euler=(math.radians(egik),0,math.radians(rot)); g.scale=(olcek,)*3; g.hide_render=True; g['em']=o['el']; cilt(o); return g
_S=lambda s:math.sin(s)
def oynat(g,T,L):
    """L=[(kemik,eksen,fn(t)->derece)] dinlenme pozuna gore, kisi ekseninde"""
    D={}
    for b,e,f in L: D.setdefault(b,[]).append((e,f))
    E=dict(X=V((1,0,0)),Y=V((0,1,0)),Z=V((0,0,1)))
    for b,l in D.items():
        pb=g.pose.bones.get(b)
        if not pb: continue
        R=pb.bone.matrix_local.to_quaternion(); pb.rotation_mode='QUATERNION'
        for fr in range(-1,int(T*RF)+3):
            t=max(0,fr/RF); q=Q_()
            for e,f in l: q=Q_(E[e],math.radians(f(t)))@q
            pb.rotation_quaternion=R.inverted()@q@R; pb.keyframe_insert('rotation_quaternion',frame=fr)
    act=g.animation_data.action
def nefes(t0=0.,g=1.): return [('spine03','X',lambda t:g*1.1*_S(1.75*t+t0)),('spine01','X',lambda t:g*.7*_S(1.75*t+t0+.3)),('head','X',lambda t:g*(1.4*_S(.9*t+t0*2)+.8*_S(1.7*t))),('head','Z',lambda t:g*2.2*_S(.62*t+t0*3)),('upperarm01.L','X',lambda t:g*.8*_S(1.2*t+t0)),('upperarm01.R','X',lambda t:g*.8*_S(1.1*t+t0+1))]
def ease(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def etek(g):
    """etek ve ceket ucu iki bacagin arasindan YIRTILMASIN: bacak agirliklari ortada yumusak gecer"""
    import numpy as np
    for o in [q for q in bpy.data.objects if q.type=='MESH' and any(m.type=='ARMATURE' and m.object is g for m in q.modifiers)]:
        if o.get('etek'): continue
        o['etek']=1; m=o.data; n=len(m.vertices); co=np.zeros(n*3,np.float32); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); E=np.zeros(len(m.edges)*2,np.int32); m.edges.foreach_get('vertices',E); E=E.reshape(-1,2); lb=np.arange(n)
        while 1:                                                  # bagli parcalar
            y=lb.copy(); k=np.minimum(lb[E[:,0]],lb[E[:,1]]); np.minimum.at(y,E[:,0],k); np.minimum.at(y,E[:,1],k); y=y[y]
            if (y==lb).all(): break
            lb=y
        h=g.data.bones['upperleg01.L'].head_local.z; f=g.data.bones['foot.L'].head_local.z; B=h-f; orta=(np.abs(co[:,0])<.03)&(co[:,2]<h-.16*B)&(co[:,2]>f+.1*B); P=np.unique(lb[orta]); V_=np.nonzero(np.isin(lb,P)&(co[:,2]<h+.06))[0]; G=o.vertex_groups; ad=[(k,G.get(k+'.L'),G.get(k+'.R')) for k in ('pelvis','upperleg01','upperleg02','lowerleg01','lowerleg02')]; ix={}
        for j,(k,l,r) in enumerate(ad):
            if l: ix[l.index]=j
            if r: ix[r.index]=j
        for v in V_.tolist():
            w=[0.]*5
            for q in m.vertices[v].groups:
                if q.group in ix: w[ix[q.group]]+=q.weight
            x,z=float(co[v,0]),float(co[v,2]); u=min(1.,max(0.,(x+.15)/.30)); u=u*u*(3-2*u)
            for j,(k,l,r) in enumerate(ad):
                if w[j]>0 and l and r: l.add([v],w[j]*u,'REPLACE'); r.add([v],w[j]*(1-u),'REPLACE')
        print('ETEK',o.name,len(P),'parca',len(V_),'nokta',flush=True)
# gercek yuruyus: olculmus eklem acilari (derece), adim dongusunun %0..%100'u; topuk basisi = 0
_KL=[0,25,24,20,15,8,0,-6,-10,-9,-2,9,19,26,30,30,28,26,25][1:]; _DZ=[3,9,15,16,13,9,6,6,9,17,32,50,61,60,46,24,7,3]; _BL=[0,4,1,-4,-7,-9,-10,-10,-6,5,16,14,7,2,0,-1,-1,0]   # kalca bukme, diz bukme, bilek (+ = parmak ucu asagi)
def _eg(L,c): c=(c%1)*(len(L)-1); i=int(c); u=c-i; n=len(L)-1; a,b,d,e=L[(i-1)%n],L[i],L[i+1],L[(i+2)%n]; return .5*(2*b+(d-a)*u+(2*a-5*b+4*d-e)*u*u+(3*b-a-3*d+e)*u**3)
def yurut(g,T,A=20.,f=.85,yon=None,t0=0.,zf=None,kol=9.,ek=(),dur=None,on=None):
    """yuruyus: olculmus kalca/diz/bilek egrileri; basan ayak yerde KAYMAZ (ilerleme ayaktan hesaplanir), dar adim, kol sallanir.
    A: adim buyuklugu (17 = rahat yuruyus), on: onkolu asagi acma derecesi (None: el onde duruyorsa kendisi acar)"""
    etek(g); B=g.data.bones; H,K,F=[B[k+'.L'].head_local for k in ('upperleg01','lowerleg01','foot')]; et=any(k in g.name for k in ('akulina','ag_')); s_=A/17.*.86*(.72 if et else 1.); k=lambda t:1. if dur is None else 1-ease(t,dur-.5,dur+.2); c=lambda t:f*t+t0/6.2832
    top=lambda x:math.degrees(math.asin(max(-.3,min(.3,x)))); ice=max(0,top((F.x-.085*F.x/.19-.0)/(H.z-F.z)))*(.55 if et else 1.)            # ayaklar govdenin altina
    kal=lambda t,q:(_eg(_KL,c(t)+q)-4)*s_*k(t); diz=lambda t,q:_eg(_DZ,c(t)+q)*min(1.,.45+.55*s_)*(.35+.65*k(t)); bil=lambda t,q:_eg(_BL,c(t)+q)*s_*k(t)
    def ayak(t,q):                                                # bilek yeri (y ileri=-, z), kalcaya gore
        a=-math.radians(kal(t,q)); b=a+math.radians(diz(t,q)); R=lambda v,o:(v.y*math.cos(o)-v.z*math.sin(o),v.y*math.sin(o)+v.z*math.cos(o)); u,w=R(K-H,a),R(F-K,b); return u[0]+w[0],u[1]+w[1]
    w1,w2=B['lowerarm01.L'].head_local,B['wrist.L'].head_local; ac=math.degrees(math.atan2(-(w2.y-w1.y),-(w2.z-w1.z))); 
    if on is None: on=max(0,ac-24) if ac<75 else 0.                # eller onde kavusuk duruyorsa ac; kayis tutan (yukari) el kalir
    KS=kol/9.*13*(1 if ac<75 else .25)*(.7 if et else 1.); L=[]
    for y,q,i in (('L',0.,1),('R',.5,-1)):
        L+=[('upperleg01.'+y,'X',lambda t,q=q:-kal(t,q)),('upperleg01.'+y,'Y',lambda t,i=i:i*ice),('lowerleg01.'+y,'X',lambda t,q=q:diz(t,q)),('foot.'+y,'X',lambda t,q=q:bil(t,q)),('foot.'+y,'Y',lambda t,i=i:-i*ice*.8),
            ('upperarm01.'+y,'X',lambda t,q=q:(3+KS*math.cos(6.2832*(c(t)+q)))*k(t)),('lowerarm01.'+y,'X',lambda t,q=q:on+KS*.45*(math.cos(6.2832*(c(t)+q))-.4)*k(t))]
    w=lambda t:6.2832*c(t); L+=[('spine05','Z',lambda t:-4.*math.cos(w(t))*k(t)*s_),('spine03','Z',lambda t:7.*math.cos(w(t))*k(t)*s_),('spine05','Y',lambda t:2.2*math.sin(w(t))*k(t)),('spine03','Y',lambda t:-2.8*math.sin(w(t))*k(t)),('spine03','X',lambda t:-2.5+1.2*math.cos(2*w(t))),('head','Z',lambda t:-3.*math.cos(w(t))*k(t)*s_+2*_S(.5*t+t0)),('head','X',lambda t:1.5-.9*math.cos(2*w(t)))]+list(ek)
    oynat(g,T,L); a=g.rotation_euler.z if yon is None else math.radians(yon); x0,y0,z0=g.location; d=V((math.sin(a),-math.cos(a),0)); n=V((d.y,-d.x,0)); O=g.scale.x; s=0.; dt=1/480.; N=int((T+3/RF)/dt)+2; S=[]; dd=F.z-H.z
    for i in range(N):
        t=i*dt; l,r=ayak(t,0.),ayak(t,.5); m=[]
        for j in range(-12,13,3): u=max(0,t+j*dt); m.append(min(ayak(u,0.)[1],ayak(u,.5)[1]))
        S.append((s,dd-sum(m)/len(m))); q=0. if c(t+dt/2)%1<.5 else .5; s+=(ayak(t+dt,q)[0]-ayak(t,q)[0])*O    # yalniz basan ayak iter
    for fr in range(-1,int(T*RF)+3):
        t=max(0,fr/RF); s,u=S[min(N-1,round(t/dt))]; e=.016*math.sin(w(t))*k(t)*O; x,y=x0+d.x*s+n.x*e,y0+d.y*s+n.y*e; g.location=(x,y,(zf(x,y) if zf else z0)+u*O-.008); g.keyframe_insert('location',frame=fr)
    dogrusal(g)

def cilt(o):
    """ten: yipranmis, lekeli, gozenekli (duz plastik gorunmesin)"""
    for m in o.data.materials:
        if not m or not m.name.startswith('ten') or m.get('ok'): continue
        m['ok']=1; b=bs(m); N,L=nodlar(m); c=b.inputs['Base Color']; k=tuple(c.default_value[:3]); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=38; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[1].position=.70; e[0].color=(k[0]*.34,k[1]*.22,k[2]*.17,1); e[1].color=(k[0]*.70,k[1]*.55,k[2]*.45,1); L(n.outputs[0],r.inputs[0])
        for q in list(c.links): m.node_tree.links.remove(q)
        L(r.outputs[0],c); n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=260; n2.inputs['Detail'].default_value=4; L(tc.outputs['Object'],n2.inputs['Vector']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0016; bu.inputs['Strength'].default_value=.9; L(n2.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.62
def bagla(q,g,kemik='spine03'):                                  # q'yu (dunyadaki yerini koruyarak) kemige bagla
    bpy.context.view_layer.update(); W=q.matrix_world.copy(); q.parent=g; q.parent_type='BONE'; q.parent_bone=kemik; bpy.context.view_layer.update(); q.matrix_world=W; return q
def yerel(g,p): bpy.context.view_layer.update(); return g.matrix_world@V(p)
