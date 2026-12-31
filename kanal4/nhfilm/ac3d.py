"""AC3D (.ac) -> Blender. yukle(yol, atla=set()) -> kok bos nesne; FlightGear eksenleri (x geri, y yukari, z sola) -> Blender (x geri, y saga, z yukari)."""
import bpy,os,shlex,math
def oku(p):
    L=open(p,encoding='latin-1').read().split('\n'); M=[]; i=1; ob=[]
    def nesne(i,par,ofs):
        o=dict(ad='',tex=None,loc=(0,0,0),v=[],f=[],cr=45.,rep=(1,1),par=par)
        while i<len(L):
            t=L[i].split()
            if not t: i+=1; continue
            k=t[0]
            if k=='name': o['ad']=shlex.split(L[i])[1]
            elif k=='texture' and o['tex'] is None: o['tex']=shlex.split(L[i])[1]
            elif k=='loc': o['loc']=tuple(map(float,t[1:4]))
            elif k=='crease': o['cr']=float(t[1])
            elif k=='data': i+=1
            elif k=='numvert':
                n=int(t[1]); o['v']=[tuple(map(float,L[i+1+j].split()[:3])) for j in range(n)]; i+=n
            elif k=='numsurf':
                n=int(t[1]); i+=1
                for _ in range(n):
                    while not L[i].startswith('SURF'): i+=1
                    fl=int(L[i].split()[1],16); m=0
                    i+=1
                    if L[i].startswith('mat'): m=int(L[i].split()[1]); i+=1
                    r=int(L[i].split()[1]); q=[L[i+1+j].split() for j in range(r)]; i+=1+r
                    if fl&15==0 and r>2: o['f'].append((m,fl,[int(a[0]) for a in q],[(float(a[1]),float(a[2])) for a in q]))
                i-=1
            elif k=='kids':
                n=int(t[1]); of=tuple(a+b for a,b in zip(ofs,o['loc'])); o['of']=of; ob.append(o); i+=1
                for _ in range(n):
                    while not L[i].startswith('OBJECT'): i+=1
                    i=nesne(i+1,o['ad'],of)
                return i
            i+=1
        return i
    while i<len(L) and L[i].startswith('MATERIAL'):
        t=shlex.split(L[i]); g=lambda k,n:[float(x) for x in t[t.index(k)+1:t.index(k)+1+n]]; M.append(dict(ad=t[1],rgb=g('rgb',3),em=g('emis',3),tr=g('trans',1)[0],shi=g('shi',1)[0])); i+=1
    nesne(i+1,'',(0,0,0)); return M,ob
def yukle(p,sec=None,mal=None):
    M,ob=oku(p); D=os.path.dirname(p); R=[]; C={}
    def mt(m,tx):
        k=(m,tx)
        if k in C: return C[k]
        q=M[m]; z=bpy.data.materials.new(q['ad']); z.use_nodes=True; b=z.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*q['rgb'],1); b.inputs['Roughness'].default_value=.3; b.inputs['Alpha'].default_value=1-q['tr']
        if tx:
            f=os.path.join(D,tx); f=f if os.path.exists(f) else os.path.join(D,os.path.basename(tx))
            if os.path.exists(f):
                n=z.node_tree.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f,check_existing=True); z.node_tree.links.new(n.outputs[0],b.inputs['Base Color'])
                if n.image.depth==32: z.node_tree.links.new(n.outputs[1],b.inputs['Alpha'])
        C[k]=z; return z
    for o in ob:
        if not o['f'] or (sec and not sec(o)): continue
        me=bpy.data.meshes.new(o['ad']); a,b,c=o['of']; me.from_pydata([(x+a,-(z+c),y+b) for x,y,z in o['v']],[],[f[2] for f in o['f']]); 
        S=[]; 
        for f in o['f']:
            k=(f[0],o['tex']); 
            if k not in S: S.append(k); me.materials.append(mt(*k))
        if len(me.polygons)==len(o['f']):
            u=me.uv_layers.new(); j=0
            for pl,f in zip(me.polygons,o['f']):
                pl.material_index=S.index((f[0],o['tex'])); pl.use_smooth=True
                for l,w in zip(pl.loop_indices,f[3]): u.data[l].uv=w
        me.validate(); x=bpy.data.objects.new(o['ad'],me); bpy.context.collection.objects.link(x); x['tex']=o['tex'] or ''; x['par']=o['par']
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bm.to_mesh(me); bm.free()
        try: me.set_sharp_from_angle(angle=math.radians(min(o['cr'],50)))
        except Exception: pass
        R.append(x)
    return R
