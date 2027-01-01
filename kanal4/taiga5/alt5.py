# alt5.py : kisa surum (taiga5) 9 dil SRT. Eski 49 satirlik ceviriden kesilen cumleleri atar -> /dev/shm/taiga/cikti/srt/taiga5.<dil>.srt + taiga5/srt
import json,os,re,shutil,sys
P='/home/user/Filmler/kanal4/taiga1'; sys.path.insert(0,P)
import importlib.util as iu
def al(n,p): s=iu.spec_from_file_location(n,p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
T1,T2,T3=(getattr(al(f'tr{i}',f'{P}/tr{i}.py'),f'T{i}') for i in(1,2,3)); EN=[t for _,t in al('script',P+'/script.py').L]; SON=414.69
src=open(P+'/alt.py').read(); g={'re':re}; exec(src[src.index('def bol'):src.index("if __name__")],g); bol,f,sar=g['bol'],g['f'],g['sar']
Z=json.load(open('/dev/shm/taiga/zaman.json'))['sat']; T={'en':EN,**{k:v.split('\n') for k,v in {**T1,**T2,**T3}.items()}}; LOC={'pt':'pt-BR'}
AT={4:[2],6:[2],8:[1],9:[1],10:[2,3],11:[2],16:[1],19:[2,3,4],20:[2,3],26:[3],28:[1],29:[1],37:[0],39:[3],40:[1],46:[2]}; TR={10:[3,4],11:[3],20:[2,3,4]}
B37={'en':'And she sets off along the frozen river to tell somebody.','tr':'Birine haber vermek için donmuş nehir boyunca yola çıkıyor.','pt':'Ela parte pelo rio congelado para avisar alguém.','es':'Sale por el río helado para avisar a alguien.','de':'Sie macht sich auf den Weg den gefrorenen Fluss entlang, um jemandem Bescheid zu sagen.','fr':"Elle part le long de la rivière gelée pour prévenir quelqu'un.",'id':'Ia berangkat menyusuri sungai beku untuk memberi tahu seseorang.','hi':'वह किसी को बताने के लिए जमी हुई नदी के साथ निकल पड़ती है।','ar':'تنطلق على طول النهر المتجمد لتخبر أحدًا.'}
def kes(lg,i,s):
    q=re.split(r'(?<=[.!?؟।])\s+',s); at=(TR if lg=='tr' and i in TR else AT).get(i,[])
    if at: assert max(at)<len(q),(lg,i,q)
    q=[x for n,x in enumerate(q) if n not in at]

    if i==37: q[0]=B37[lg]
    return ' '.join(q)
if __name__=='__main__':
    O='/dev/shm/taiga/cikti/srt'; os.makedirs(O,exist_ok=True)
    for lg,LN in T.items():
        assert len(LN)==49; L=[]
        for n,z in enumerate(Z):
            s=kes(lg,z['i'],LN[z['i']]); c=bol(s); tot=sum(map(len,c)); a=max(0,z['a']); b=min(z['b']+1.1,(Z[n+1]['a'] if n+1<len(Z) else SON)-.03); t=a
            if lg=='en': open(O+'/../en.txt','a' if n else 'w').write(s+'\n')
            for x in c: d=(b-a)*len(x)/tot; L.append([t,t+d-.01,x]); t+=d
        atla=set()
        while True:                                              # cok hizli geceni yakin komsuyla birlestir
            k=next((k for k,q in enumerate(L) if q[2] not in atla and (len(q[2])/(q[1]-q[0])>21 or q[1]-q[0]<.9)),None)
            if k is None: break
            A=[j for j in (k-1,k+1) if 0<=j<len(L) and len(L[j][2])+len(L[k][2])<83 and min(abs(L[k][0]-L[j][1]),abs(L[j][0]-L[k][1]))<.9]
            if not A: atla.add(L[k][2]); continue
            j=min(A,key=lambda j:len(L[j][2])/(L[j][1]-L[j][0])); u,v=sorted((j,k)); L[u:v+1]=[[L[u][0],L[v][1],L[u][2]+' '+L[v][2]]]
        assert all(L[i][1]<=L[i+1][0]+1e-6 and L[i][1]>L[i][0] for i in range(len(L)-1)) and L[-1][1]<=SON
        h=sorted(((round(len(q[2])/(q[1]-q[0]),1),q[2][:45]) for q in L),reverse=True)[:2]
        open(f'{O}/taiga5.{LOC.get(lg,lg)}.srt','w').write(''.join(f'{i+1}\n{f(q[0])} --> {f(q[1])}\n{sar(q[2])}\n\n' for i,q in enumerate(L))); print(lg,len(L),h)
    shutil.copytree(O,'/home/user/Filmler/kanal4/taiga5/srt',dirs_exist_ok=True)
