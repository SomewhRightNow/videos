# alt.py : 9 dil SRT -> /dev/shm/taiga/cikti/srt/taiga1.<dil>.srt (satir zamani sesten, satir ici karakter oraniyla) + kanal4/taiga1/srt kopyasi
import json,os,re,shutil,sys
P='/home/user/Filmler/kanal4/taiga1'; sys.path.insert(0,P); import script; from tr1 import T1; from tr2 import T2; from tr3 import T3; from plan import SON
Z=json.load(open('/dev/shm/taiga/zaman.json')); Z=Z['sat'] if isinstance(Z,dict) else Z; O='/dev/shm/taiga/cikti/srt'; os.makedirs(O,exist_ok=True); LOC={'pt':'pt-BR'}
EN=next(v for v in vars(script).values() if isinstance(v,(list,tuple)) and len(v)==49); EN=[x if isinstance(x,str) else next(y for y in x[::-1] if isinstance(y,str)) for x in EN]; T={'en':EN,**{k:v.split('\n') for k,v in {**T1,**T2,**T3}.items()}}
def bol(s,m=74):
    out=[]
    for p in [p for p in re.split(r'(?<=[.!?؟।:,،])\s+',s) if p]:
        if out and len(out[-1])+len(p)+1<=m: out[-1]+=' '+p
        else: out.append(p)
    r=[]
    for p in out:
        while len(p)>m+14: k=p.rfind(' ',0,m); r.append(p[:k]); p=p[k+1:]
        r.append(p)
    return r
f=lambda t:(lambda m:'%02d:%02d:%02d,%03d'%(m//3600000,m//60000%60,m//1000%60,m%1000))(round(t*1000))
def sar(s):
    if len(s)<=42: return s
    k=min((abs(i-len(s)/2),i) for i,c in enumerate(s) if c==' ')[1]; return s[:k]+'\n'+s[k+1:]
if __name__=='__main__':
    for lg,LN in T.items():
        assert len(LN)==len(Z)==49,(lg,len(LN),len(Z)); L=[]
        for i,z in enumerate(Z):
            c=bol(LN[i]); tot=sum(map(len,c)); a=max(0,z['a']); b=min(z['b']+1.1,(Z[i+1]['a'] if i+1<len(Z) else SON)-.03); t=a
            for x in c: d=(b-a)*len(x)/tot; L.append([t,t+d-.01,x]); t+=d
        while True:                                              # cok hizli gecen altyaziyi yakin komsusuyla birlestir / sureyi paylas
            k=next((k for k,q in enumerate(L) if len(q[2])/(q[1]-q[0])>21 or q[1]-q[0]<.9),None)
            if k is None: break
            A=[j for j in (k-1,k+1) if 0<=j<len(L) and len(L[j][2])+len(L[k][2])<83 and min(abs(L[k][0]-L[j][1]),abs(L[j][0]-L[k][1]))<.9]
            if not A: L[k].append(1); L[k][1]+=1e-9; m=[q for q in L if len(q)>3]; L[k][1]-=1e-9; break
            j=min(A,key=lambda j:len(L[j][2])/(L[j][1]-L[j][0])); u,v=sorted((j,k)); L[u:v+1]=[[L[u][0],L[v][1],L[u][2]+' '+L[v][2]]]
        hiz=max((len(q[2])/(q[1]-q[0]),q[2][:40]) for q in L); n=len(L)+1; o=''.join(f'{i+1}\n{f(q[0])} --> {f(q[1])}\n{sar(q[2])}\n\n' for i,q in enumerate(L))
        open(f'{O}/taiga1.{LOC.get(lg,lg)}.srt','w').write(o); print(lg,n-1,'en hizli kr/sn',round(hiz[0],1),hiz[1])
    shutil.copytree(O,P+'/srt',dirs_exist_ok=True); print()
