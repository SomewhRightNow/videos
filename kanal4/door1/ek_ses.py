# ek_ses.py : gecis bloklarini okur (Zonos3 Wyatt) + kelime zamani -> /dev/shm/door/ek/<ad>.wav/.json (kirpilmis: bas .05, son .10)
import sys,os,json,difflib,numpy as np,soundfile as sf
P='/home/user/Filmler/kanal4/door1'; sys.path[:0]=[P,'/home/user/Filmler/_engine/voice']; os.chdir(P)
from ek_metin import EK; import vo; from faster_whisper import WhisperModel; from zonos import oku
O='/dev/shm/door/ek'; os.makedirs(O,exist_ok=True); w=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
for ad,t in EK.items():
    if os.path.exists(f'{O}/{ad}.json') and ad not in sys.argv: continue
    ref=vo.say(t).replace('2018','twenty eighteen'); best=None
    for sd in (7,21,33,54):
        f=f'{O}/{ad}_{sd}.wav'; os.path.exists(f) or oku(ref,'Wyatt',f,15.,sd); r,rw,h,sm=vo.kontrol(f,ref,w); q=lambda a,b:difflib.SequenceMatcher(None,a,b).ratio(); b=q(rw[:4],[x[0] for x in h[:4]]); s=q(rw[-4:],[x[0] for x in h[-4:]]); print(ad,sd,round(r,3),b,s,[(' '.join(rw[a:b_]),' '.join(x[0] for x in h[c:d])) for t_,a,b_,c,d in sm.get_opcodes() if t_!='equal'][:5],flush=True)
        if not best or r+.05*(b+s)>best[0]: best=(r+.05*(b+s),f,r,rw,h,sm)
        if r>.95 and b>=.74 and s>=.74: break
    _,f,r,rw,h,sm=best; mp={}
    for a,b,c in sm.get_matching_blocks():
        for k in range(c): mp[a+k]=b+k
    y,sr=sf.read(f); y=y if y.ndim==1 else y.mean(1); e=np.sqrt(np.convolve(y**2,np.ones(int(.02*sr))/int(.02*sr),'same')); i=np.flatnonzero(e>max(.006,np.percentile(e,95)*.05)); a=max(0,i[0]/sr-.05); b=min(len(y)/sr,i[-1]/sr+.12); sf.write(f'{O}/{ad}.wav',y[int(a*sr):int(b*sr)],sr)
    json.dump(dict(sure=b-a,r=r,w=[(rw[x],h[mp[x]][1]-a if x in mp else None,h[mp[x]][2]-a if x in mp else None) for x in range(len(rw))]),open(f'{O}/{ad}.json','w')); print('TAMAM',ad,round(b-a,2),flush=True)
print('EK BITTI',flush=True)
