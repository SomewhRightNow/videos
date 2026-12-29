# kurgu.py : sikmayan kurgu (kullanici 29.12 "izlerken sikilmamasi lazim"). Eski saat (517 sn, plan.py/lines.json) -> film saati.
# Atilan yerler: 5. satir (uc kisi tanitimi, sonra zaten geliyor), Lindon hikayesi, "kendi icadi/kendi kulubu", 1937, "hic tanimayacagin kisi", "kagit ustunde daha iyi"
from plan import cekim,SON as ESKI
KG=[(31.10,41.60),(189.32,215.42),(404.20,408.70),(412.42,416.42),(461.40,468.70),(481.56,486.50)]   # goruntu + efekt + yazi
KV=[(31.10,41.60),(189.45,215.55),(404.20,408.70),(413.70,417.70),(461.40,468.70),(481.56,486.50)]   # konusma (kesimler sessiz ana denk)
assert all(abs((a[1]-a[0])-(b[1]-b[0]))<1e-6 for a,b in zip(KG,KV))
ATILAN={5,26,27,55,63,65}                                       # lines.json satir no; 57 kisalir
def yeni(t,K=KG): return t-sum(min(max(t-a,0),b-a) for a,b in K)
def icinde(t,K=KG): return any(a<=t<b for a,b in K)
SON=round(yeni(ESKI),3)
def film():
    o=[]
    for c in cekim():
        p=[(c['a'],c['b'])]
        for a,b in KG: p=[(x,y) for u,v in p for x,y in ((u,min(v,a)),(max(u,b),v)) if y-x>.02]
        for u,v in p: o.append(dict(c,a=round(yeni(u),3),b=round(yeni(v),3),ic=round(u-c['a'],3)))
    for x,y in zip(o,o[1:]): assert abs(x['b']-y['a'])<.002,(x,y)
    return o
if __name__=='__main__':
    C=film(); print(len(C),'cekim, film',SON,'sn =',f'{int(SON//60)}:{SON%60:04.1f}'); print([(c['ad'],c['a'],round(c['b']-c['a'],2),c['ic']) for c in C if c['b']-c['a']>8 or c['ic']])
