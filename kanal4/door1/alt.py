# 9 dil SRT -> cikti/srt/door1.<dil>.srt (satir zamani sesten, satir ici karakter oraniyla) + kanal4/door1/srt kopyasi
import json,os,re,shutil,sys
sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from tr1 import T1; from tr2 import T2; from tr3 import T3; from plan import SON
Z=json.load(open('/dev/shm/door/zaman.json'))['sat']; O='/dev/shm/door/cikti/srt'; os.makedirs(O,exist_ok=True); LOC={'pt':'pt-BR'}
E=json.load(open('/home/user/Filmler/kanal4/door1/lines.json')); E=E if isinstance(E,list) else E['lines']; EN=[x[1] for x in E]; T={'en':EN,**T1,**T2,**T3}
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
from tr4 import T4; from ek_metin import EK; T4['en']={101+k:EK[f'N{k+1}'] for k in range(5)}
KIS={25:lambda c:c[:1],30:lambda c:c[:4],45:lambda c:c[:2],51:lambda c:c[:2]+c[3:],67:lambda c:c[:-1],71:lambda c:c[1:]}   # kisa surum: satirin kalan cumleleri
def metin(lg,LN,z):
    if z['i']>100: return T4[lg][z['i']]
    s=LN[z['i']]
    if z['i'] in KIS and not z['tam']: c=re.split(r'(?<=[^\d][.!?؟।])\s+',s); s=' '.join(KIS[z['i']](c))
    return s
for lg,LN in T.items():
    n=1; o=''
    for i,z in enumerate(Z):
        s=metin(lg,LN,z)
        c=bol(s); tot=sum(map(len,c)); a=max(0,Z[i]['a']); b=min(Z[i]['b']+.35,(Z[i+1]['a'] if i+1<len(Z) else SON)-.03); t=a
        for x in c: d=(b-a)*len(x)/tot; o+=f'{n}\n{f(t)} --> {f(t+d-.01)}\n{sar(x)}\n\n'; n+=1; t+=d
    open(f'{O}/door1.{LOC.get(lg,lg)}.srt','w').write(o); print(lg,n-1,end=' ')
shutil.copytree(O,'/home/user/Filmler/kanal4/door1/srt',dirs_exist_ok=True); print()
