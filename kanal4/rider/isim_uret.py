import sys,itertools,random; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from isim_tara import bak; import concurrent.futures as cf
bas=['B','D','F','G','H','J','K','L','M','N','P','R','T','V','Z','Br','Bl','Fl','Gr','Pl','Tr','']; orta=['bb','dd','ff','gg','ll','mm','nn','pp','tt','zz','lb','ld','lm','lp','mb','mp','nd','nj','rb','rd','rm','rv','lv','vv','bl','fl','pl']; son=['o','i','oo']
H=[b+v+m+s for b in bas for v in 'oiuea' for m in orta for s in son if not(b=='' and m in('bl','fl','pl'))]; random.Random(int(sys.argv[1])).shuffle(H); A=[x.capitalize() for x in H[:int(sys.argv[2])]]
with cf.ThreadPoolExecutor(6) as e: R=list(e.map(bak,A))
print('hata',sum(r[1]!=200 for r in R),'toplam',len(R))
for n,k,c,t,i,h,ilk in sorted(R,key=lambda r:r[0]):
    if k==200 and len(t)+len(i)==0: print(n,c,'@BOŞ' if h==404 else h,[x[:22] for x in ilk[:2]])
