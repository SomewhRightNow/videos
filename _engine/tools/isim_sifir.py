"""Hiç kullanılmamış ad: .com (RDAP) -> YouTube kanal + video (yazım düzeltmesi KAPALI) -> @kullanıcı adı. Kalanlar elle web aramasına gider."""
import sys,re,time,random,urllib.parse,concurrent.futures as cf; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from isim_tara import al
d=lambda s:re.sub(r'[^a-z0-9]','',s.lower()); T=time.time()
H={a+v+b+s for a in 'BDGHJKLMNPRTWYZ' for v in 'oui' for b in ('ft','fl','fk','lf','mf','fn','ffl','fty'[:2]) for s in 'oi'}|{a+v+b+s for a in ('Br','Bl','Dr','Fl','Gl','Gr','Kl','Pl','Sn','Tr','Tw','Sm') for v in 'oui' for b in ('ft','fl','mf','fk') for s in 'oi'}|{a+v+b+s for a in 'BDHJLMNPRTWZ' for v in 'oui' for b in ('mbl','mpl','ndl','lfo'[:2]) for s in 'oi'}
H=sorted(H); random.Random(7).shuffle(H)
def com(n):
    for _ in range(3):
        k,_t=al(f'https://rdap.verisign.com/com/v1/domain/{n.lower()}.com')
        if k in(200,404): return n,k
        time.sleep(1.5)
    return n,k
with cf.ThreadPoolExecutor(6) as e: C=list(e.map(com,H))
B=[n for n,k in C if k==404]; print('aday',len(H),'.com boş',len(B),'bilinmeyen',sum(k not in(200,404) for n,k in C),round(time.time()-T),flush=True)
def yt(n):
    if time.time()-T>100: return n,None
    m=n.lower(); u='https://www.youtube.com/results?search_query='+urllib.parse.quote(n)
    for dn in range(2):
        k,t=al(u+'&sp=EgIQAkICCAE%253D'); k2,t2=al(u+'&sp=QgIIAQ%253D%253D')
        if k==k2==200: break
        time.sleep(3)
    if not(k==k2==200): return n,None
    ad=re.findall(r'"title":\{"simpleText":"((?:[^"\\]|\\.)*)"',t)+re.findall(r'"title":\{"runs":\[\{"text":"((?:[^"\\]|\\.)*)"',t2)+re.findall(r'"canonicalBaseUrl":"/@([^"]+)"',t+t2); return n,sum(m in d(a) for a in ad)
with cf.ThreadPoolExecutor(3) as e: R=list(e.map(yt,B))
print('SIFIR',' '.join(sorted(n for n,x in R if x==0))); print('bakılamadı',' '.join(sorted(n for n,x in R if x is None)))
