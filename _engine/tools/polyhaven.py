#!/usr/bin/env python3
"""Poly Haven (CC0: ticari serbest, atif gerekmez) indirici. polyhaven.py <klasor> hdri:ad[:4k] tex:ad[:2k] model:ad[:1k] ...  Onizleme: https://cdn.polyhaven.com/asset_img/thumbs/<ad>.png?width=320"""
import sys,os,json,urllib.request
from concurrent.futures import ThreadPoolExecutor as T
O=sys.argv[1]; UA={'User-Agent':'Mozilla/5.0'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def yaz(u,f):
    if os.path.exists(f) and os.path.getsize(f)>0: return 0
    os.makedirs(os.path.dirname(f),exist_ok=True); b=g(u); open(f,'wb').write(b); return len(b)
def al(s):
    k,n,*r=s.split(':'); r=r[0] if r else {'hdri':'4k','tex':'2k','model':'1k'}[k]; F=json.loads(g(f'https://api.polyhaven.com/files/{n}')); J=[]
    if k=='hdri': J=[(F['hdri'][r]['hdr']['url'],f'{O}/{n}.hdr')]
    elif k=='tex':
        for m,a in (('Diffuse','renk'),('nor_gl','normal'),('Rough','puruz'),('Displacement','yukseklik'),('AO','ao')):
            if m in F: J.append((F[m][r]['jpg']['url'],f'{O}/{n}/{a}.jpg'))
    else:
        q=F['gltf'][r]['gltf']; J=[(q['url'],f'{O}/{n}/{n}.gltf')]+[(v['url'],f'{O}/{n}/{p}') for p,v in q['include'].items()]
    return n,sum(yaz(*j) for j in J)//1024
with T(6) as p:
    for n,b in p.map(al,sys.argv[2:]): print(n,b,'KB',flush=True)
