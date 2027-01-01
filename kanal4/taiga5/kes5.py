# kes5.py (01.01, kullanici 'ekran kartiyla ugrastirma; duzeltemiyorsan kisalt, daha oz sun'): bitmis sesi kelime sinirlarindan keser -> /dev/shm/taiga/vo.wav + zaman.json
import json,re,numpy as np,soundfile as sf
E='/home/user/taiga_tmp/ek/'; Z={z['i']:z for z in json.load(open(E+'zaman.json'))['sat']}; y,SR=sf.read(E+'vo.wav',dtype='float32'); y=y[:,0] if y.ndim>1 else y
n=lambda s:[re.sub(r"[^a-z0-9']",'',q) for q in s.lower().replace('-',' ').split()]
AT={6:['Just trees, for days, in every direction'],8:['And just in case, the woman in charge checks the pistol on her hip'],9:['Then a walking stick, leaning on a tree'],10:["Then she tries. Hello, grandfather. We've come to visit"],11:['one of out loud that this must be a punishment for their sins'],
16:['The moment they were over the hill, the family was digging up the potatoes'],19:['The clothes go, so you grow hemp, and weave it, and patch it. Then the pots rust through. And you can make nearly anything out of birch bark, except something to cook in'],20:["years later, somebody asked karp what the hardest part had been, and he didn't say the cold. he said salt"],21:None,22:None,26:["So even if they lived, there'd never be any grain again"],4:['People have begged her to come and live in it'],28:['Five grown people, standing guard over one plant'],
29:['They wrapped them in a dry cloth, put them in a tiny box, and hung it from the ceiling, like treasure'],32:None,33:['Then'],37:['So she prays. She takes down a pair of skis, and'],39:['Think how many potatoes they must need'],40:["She even wrote that when her father was gone, she'd go and live with her relatives"],46:['Her priest told her to dress warmly, and keep the cats close']}
k=int(.010*SR); env=np.sqrt(np.convolve(y**2,np.ones(k)/k,'same')); q=np.r_[False,env<.006,False]; d=np.flatnonzero(q[1:]!=q[:-1]); S=[(a/SR,b/SR) for a,b in zip(d[::2],d[1::2]) if b-a>.05*SR]
def orta(t): return min(S,key=lambda s:0 if s[0]-.02<=t<=s[1]+.02 else min(abs(s[0]-t),abs(s[1]-t)))
W=[(i,j)+tuple(w) for i in sorted(Z) for j,w in enumerate(Z[i]['w'])]; sil=set()
for i,L in AT.items():
    T=[n(w[0])[0] if n(w[0]) else '' for w in Z[i]['w']]
    if L is None: sil|={(i,j) for j in range(len(T))}; continue
    for s in L:
        f=n(s); h=[j for j in range(len(T)-len(f)+1) if T[j:j+len(f)]==f]; 
        if not h: print('BULUNAMADI',i,f,T); continue
        sil|={(i,j) for j in range(h[0],h[0]+len(f))}
P=[];bas=0.;onc=None                                  # tutulan araliklar
for m,(i,j,w,a,b) in enumerate(W):
    s=(i,j) in sil; o=m and (W[m-1][0],W[m-1][1]) in sil
    if s and not o: g=orta((W[m-1][4]+a)/2); P.append([bas,min(g[1],g[0]+.34)])
    if not s and o: g=orta((W[m-1][4]+a)/2); bas=max(g[0],g[1]-.10)
P.append([bas,len(y)/SR]); r=int(.008*SR); X=[];M=[];p=0.
for a,b in P: x=y[int(a*SR):int(b*SR)].copy(); x[:r]*=np.linspace(0,1,r); x[-r:]*=np.linspace(1,0,r); X.append(x); M.append((a,b,p)); p+=len(x)/SR
f=lambda t:next(round(q+t-a,3) for a,b,q in M if t<=b+.05)
L=[]
for i in sorted(Z):
    w=[(u,f(a),f(b)) for j,(u,a,b) in enumerate(Z[i]['w']) if (i,j) not in sil]
    if w: L.append(dict(i=i,a=w[0][1],b=w[-1][2],w=w))
sf.write('/dev/shm/taiga/vo.wav',np.concatenate(X),SR); json.dump(dict(sure=p,sat=L),open('/dev/shm/taiga/zaman.json','w')); json.dump(M,open('harita5.json','w')); print('sure',round(p,1),len(P),'parca')
for z in L: print(z['i'],z['a'],z['b'],' '.join(w[0] for w in z['w']))
