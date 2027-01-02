import sys,re,time,urllib.parse,random; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from isim_tara import al; import concurrent.futures as cf
H=sorted({a+v+b+s for a in 'BDGHJKLMNPRTWYZ' for v in 'oui' for b in ('ft','fl','fk','lf','mf','fn') for s in 'oi'}); random.Random(2).shuffle(H); H=H[int(sys.argv[1])::2]
d=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def b(n):
    m=n.lower()
    for dn in range(3):
        k,t=al('https://www.youtube.com/results?sp=EgIQAkICCAE%253D&search_query='+urllib.parse.quote(n))
        if k==200: break
        time.sleep(4)
    time.sleep(.15); ad=re.findall(r'"channelRenderer":\{"channelId":"[^"]+","title":\{"simpleText":"((?:[^"\\]|\\.)*)"',t); return n,k,len(ad),sum(d(a)==m for a in ad),sum(m in [d(w) for w in a.split()] and d(a)!=m for a in ad)
with cf.ThreadPoolExecutor(3) as e: R=list(e.map(b,H))
print(len(R),'hata',[r[0] for r in R if r[1]!=200]); print('SIFIR',' '.join(sorted(n for n,k,c,t,i in R if k==200 and t+i==0))); print('1',' '.join(sorted(n for n,k,c,t,i in R if k==200 and t+i==1)))
