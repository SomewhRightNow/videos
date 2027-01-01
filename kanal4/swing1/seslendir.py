# kisa_vo.py <ad..> : Zonos3 Wyatt, whisper kontrolu, en iyi tohum -> /dev/shm/swing1/kv/<ad>.wav + .json ; sonra bosluklari kisaltir (cumle arasi .22, virgul .14) -> <ad>_s.wav + zaman
import sys,os,json,difflib,numpy as np,soundfile as sf
P='/home/user/Filmler/kanal4/swing1'; sys.path[:0]=[P,'/home/user/Filmler/kanal4/taiga1','/home/user/Filmler/_engine/voice']; os.chdir(P)
from metin import K; import vo; from faster_whisper import WhisperModel
O='/dev/shm/swing1/kv'; os.makedirs(O,exist_ok=True); w=WhisperModel('small.en',compute_type='int8',cpu_threads=2)
def bas(ad):
    from zonos import oku
    ref=' '.join(K[ad]['s']); best=None
    for sd in (7,21,33,54):
        f=f'{O}/{ad}_{sd}.wav'; os.path.exists(f) or oku(ref,'Wyatt',f,15.,sd); r,rw,h,sm=vo.kontrol(f,ref,w); b=h and difflib.SequenceMatcher(None,rw[:4],[x[0] for x in h[:4]]).ratio(); s=h and difflib.SequenceMatcher(None,rw[-4:],[x[0] for x in h[-4:]]).ratio(); print(ad,sd,round(r,3),b,s,round(len(sf.read(f)[0])/sf.info(f).samplerate,1),'sn',flush=True)
        if not best or r+.05*(b+s)>best[0]: best=(r+.05*(b+s),f,r,rw,h,sm)
        if r>.96 and b>=.74 and s>=.74: break
    _,f,r,rw,h,sm=best; mp={}
    for a,b,c in sm.get_matching_blocks():
        for q in range(c): mp[a+q]=b+q
    json.dump(dict(f=f,r=r,w=[(rw[x],h[mp[x]][1],h[mp[x]][2]) if x in mp else (rw[x],None,None) for x in range(len(rw))]),open(f'{O}/{ad}.json','w'))
def sik(ad):                                                    # duraksamalari kes: enerji < esik olan araliklar en cok .20 sn
    d=json.load(open(f'{O}/{ad}.json')); y,sr=sf.read(d['f']); y=y if y.ndim==1 else y.mean(1); h=int(.01*sr); e=np.sqrt(np.convolve(y**2,np.ones(3*h)/(3*h),'same'))[::h]; q=e<max(.006,np.percentile(e,95)*.035); T=[]; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*.01>.20: T.append((i*.01+.09,j*.01-.11) if i and j<len(q) else ((0,j*.01-.05) if not i else (i*.01+.12,len(y)/sr)))
            i=j
        else: i+=1
    o=[]; p=0
    for a,b in T:
        s=y[int(p*sr):int(a*sr)].copy(); n=int(.008*sr)
        if len(s)>2*n: s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n)
        o.append(s); p=b
    o.append(y[int(p*sr):]); z=np.concatenate(o); g=lambda t:t-sum(min(max(t-a,0),b-a) for a,b in T)
    sf.write(f'{O}/{ad}_s.wav',z,sr); W=[]; L=d['w']; k=0; S=[]
    for i,s in enumerate(K[ad]['s']):
        m=len(vo.n(vo.say(s))); w_=[(a,round(g(b),3),round(g(c),3)) for a,b,c in L[k:k+m] if b is not None]; k+=m; S.append(dict(i=i,a=w_[0][1],b=w_[-1][2],w=w_))
    json.dump(dict(sure=len(z)/sr,sat=S),open(f'{O}/{ad}_z.json','w')); print('SIK',ad,round(len(y)/sr,2),'->',round(len(z)/sr,2),[round(s['a'],2) for s in S],flush=True)
for ad in sys.argv[1:]:
    if not os.path.exists(f'{O}/{ad}.json'): bas(ad)
    sik(ad)
