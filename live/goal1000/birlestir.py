# bloklari birlestirir, uzun nefesleri kisaltir -> /dev/shm/g1000/vo.wav + zaman.json (yazili kelime, bas, son, satir)
import json,re,difflib,sys,numpy as np,soundfile as sf
sys.path.insert(0,'.'); from metin import L; from vo_ortak import say
O='/dev/shm/g1000'; B=[(0,4),(4,7),(7,11)]; SD=sys.argv[1].split(',') if len(sys.argv)>1 else ['7','7','7']; UZ=.46
OZEL={('purpose','his'):.95,('booed',''):.75,('nine','and'):.55,('thousand','but'):.75,('nine','was'):.35,('thousand','they'):.80,('it','now'):.80,('counting','so'):.55,('team',''):.75,('again','nine'):.6}   # bilerek birakilan sessizlik
nr=lambda s:re.findall(r"[a-z']+",s.lower().replace('é','e').replace('-',' ')); P=[];Z=[];t=0; sr=None
for b,(a,c) in enumerate(B):
    y,sr=sf.read(f'{O}/b{b}_{SD[b]}.wav'); W=json.load(open(f'{O}/b{b}_{SD[b]}.json')); W=[('thousand' if w[0]=='zero' else w[0],w[1],w[2]) for w in W]; s0=max(0,W[0][1]-.04) if b else 0
    kes=[]                                                       # (kaynak bas, kaynak son) parcalar
    p=s0; yer=[]
    for i,w in enumerate(W):
        nx=W[i+1] if i+1<len(W) else None; h=OZEL.get((w[0],nx[0] if nx else ''),UZ)
        if nx is None: kes.append((p,min(len(y)/sr,w[2]+.10),h-.10)); break
        g=nx[1]-w[2]
        if g>h+.05 or (w[0],nx[0]) in OZEL: kes.append((p,w[2]+min(g/2,.16),h-2*min(g/2,.16))); p=nx[1]-min(g/2,.16)
    # sozler -> yazili metin
    ds=[(x,li) for li in range(a,c) for x in L[li].split()]; ref=[];ix=[]
    for k,(x,_) in enumerate(ds):
        for q in nr(say(x)): ref.append(q); ix.append(k)
    sm=difflib.SequenceMatcher(None,[r if r!='pel' else 'pele' for r in ref],[w[0] for w in W],autojunk=False); mp={}
    for m in sm.get_matching_blocks():
        for q in range(m.size): mp[m.a+q]=m.b+q
    def yeni(x):
        u=t
        for q0,q1,sus in kes:
            if x<=q1+1e-6: return u+max(0,x-q0)
            u+=(q1-q0)+sus
        return u
    for k,(x,li) in enumerate(ds):
        J=[mp[i] for i,q in enumerate(ix) if q==k and i in mp]
        if J: Z.append([x,round(yeni(W[min(J)][1]),3),round(yeni(W[max(J)][2]),3),li])
        else: print('ESLESMEDI',x)
    for q0,q1,sus in kes:
        s=y[int(q0*sr):int(q1*sr)].copy(); n=int(.008*sr); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); P+=[s,np.zeros(max(0,int(sus*sr)))]; t+=len(s)/sr+max(0,int(sus*sr))/sr
v=np.concatenate(P); sf.write(f'{O}/vo.wav',v,sr); json.dump(Z,open('zaman.json','w'),ensure_ascii=False); print('sure',round(len(v)/sr,2))
for li,l in enumerate(L): q=[z for z in Z if z[3]==li]; print(li,q[0][1],q[-1][2],l[:80])
