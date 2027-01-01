#!/usr/bin/env python3
"""KISA KONU ÖLÇÜMÜ: python3 kisa_konu.py "ad=sorgu|ad=sorgu"  -> bu ay çıkan <4 dk videolar (alaka sırası): adet, ortanca, %10B+, en iyi; ayrıca tüm zamanlar en iyi.
Alaka sıralaması izlenmeye yanlıdır; konuları KARŞILAŞTIRMAK için, başarı ihtimali değil."""
import sys,os,statistics as st,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import panel_scan as P
AY='EgQIBBgB'; TUM='CAMSAhgB'
def f(x):
    a,q=x.split('='); return a,P.search(q,AY,30) or [],P.search(q,TUM,8) or []
with cf.ThreadPoolExecutor(5) as ex:
    R=list(ex.map(f,sys.argv[1].split('|')))
for a,m,t in sorted(R,key=lambda r:-st.median([e.get('view_count') or 0 for e in r[1]] or [0])):
    V=[e.get('view_count') or 0 for e in m]
    print(f"\n## {a}: bu ay {len(V)} | ortanca {int(st.median(V or [0])):,} | 10B+ %{100*sum(v>=1e4 for v in V)//max(len(V),1)} | en iyi {max(V or [0]):,}")
    for n,L in (('ay',sorted(m,key=lambda e:-(e.get('view_count') or 0))[:3]),('tüm',t[:3])):
        for e in L: print('  ',n,f"{e.get('view_count') or 0:,}",e.get('channel'),e.get('duration'),(e['title'] or '')[:80])
