import sys,random; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from isim_tara import bak; import concurrent.futures as cf
H=sorted({a+v+b+s for a in 'Bl Br Dr Fl Fr Gl Gr Kl Pl Tr Sn Sm Tw'.split() for v in 'oui' for b in 'b d f g k l m n p t v z'.split() for s in 'oi'}|{a+v+b+s for a in 'BDFGHJKLMNPTVWZ' for v in 'ou' for b in 'lk mk nk rk ft ks ps sk sp st lt nt rt lg rg ng'.split() for s in 'oi'}); random.Random(3).shuffle(H); n=len(H)//2; H=H[:n] if sys.argv[1]=='0' else H[n:]
with cf.ThreadPoolExecutor(8) as e: R=list(e.map(bak,H))
print('hata',sum(r[1]!=200 for r in R),len(R)); g=sorted((n,h==404) for n,k,c,t,i,h,_ in R if k==200 and not t and len(i)<=1)
print('BOŞ @:',' '.join(n for n,x in g if x)); print('@ dolu:',' '.join(n for n,x in g if not x))
