#!/usr/bin/env python3
"""UZUN KONU ÖLÇÜMÜ: python3 uzun_konu.py "ad=sorgu=anahtar1,anahtar2|..."  -> 4-20 dk videolar; yalnız başlığında anahtarlardan biri geçenler sayılır.
bu ay: adet/ortanca/en iyi = doygunluk; tüm zamanlar en iyi = talep. En iyi aday: talep yüksek + bu ay az yapılmış. Garanti değil."""
import sys,os,statistics as st,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import panel_scan as P
AY='EgYIBBABGAM='; TUM='CAMSBBABGAM='
def f(x):
    a,q,k=x.split('='); k=k.lower().split(',')
    s=lambda sp,n:[e for e in (P.search(q,sp,n) or []) if any(w in (e.get('title') or '').lower() for w in k)]
    return a,s(AY,30),s(TUM,20)
with cf.ThreadPoolExecutor(7) as ex: R=list(ex.map(f,sys.argv[1].split('|')))
v=lambda e:e.get('view_count') or 0
for a,m,t in sorted(R,key=lambda r:-max(map(v,r[2]),default=0)):
    b=max(m,key=v,default=None); c=max(t,key=v,default=None)
    print(f"{a[:24]:24s}| ay {len(m):2d} ort {int(st.median(map(v,m))) if m else 0:>7,} en iyi {v(b) if b else 0:>10,} {(b or {}).get('title','')[:60]} || tüm {v(c) if c else 0:>11,} {(c or {}).get('title','')[:60]}")
