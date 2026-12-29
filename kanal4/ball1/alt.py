# 9 dil SRT -> /dev/shm/ball/cikti/srt/ball1.<dil>.srt (Ingilizce kelime zamanli; digerleri satir zamani karakter oraniyla)
import json,os,re,sys
sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); from metin2 import TM; from kurgu import SON,ATILAN
Z=json.load(open('/dev/shm/ball/zaman_k.json'))['sat']; O='/dev/shm/ball/cikti/srt'; os.makedirs(O,exist_ok=True); T={k:[s for i,s in enumerate(v) if i not in ATILAN] for k,v in TM.items()}; LOC={'pt':'pt-BR'}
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
for lg,LN in T.items():
    assert len(LN)==len(Z),(lg,len(LN)); n=1; o=''
    for i,s in enumerate(LN):
        c=bol(s); tot=sum(map(len,c)); a=max(0,Z[i]['a']); b=min(Z[i]['b']+.35,(Z[i+1]['a'] if i+1<len(Z) else SON)-.03); t=a
        for x in c: d=(b-a)*len(x)/tot; o+=f'{n}\n{f(t)} --> {f(t+d-.01)}\n{sar(x)}\n\n'; n+=1; t+=d
    open(f'{O}/ball1.{LOC.get(lg,lg)}.srt','w').write(o); print(lg,n-1,end=' ')
print()
