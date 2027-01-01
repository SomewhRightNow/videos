# srt -> sikisik SBV (YouTube bicimi): yakin iki altyaziyi 84 karaktere/6.5 sn'ye kadar birlestirir
import re,sys,glob,os
def t(s): h,m,x=s.replace(',','.').split(':'); return int(h)*3600+int(m)*60+float(x)
f=lambda v:'0:%02d:%02d.%d00'%(int(v+.05)//60,int(v+.05)%60,int((v+.05)*10)%10)
for p in sorted(glob.glob('srt/*.srt')):
    L=[]
    for b in open(p).read().strip().split('\n\n'):
        q=b.split('\n'); a,c=map(t,q[1].split(' --> ')); x=' '.join(q[2:])
        if L and a-L[-1][1]<.2 and c-L[-1][0]<6.6 and len(L[-1][2])+len(x)<84: L[-1][1]=c; L[-1][2]+=' '+x
        else: L.append([a,c,x])
    for u,v in zip(L,L[1:]): u[1]=min(u[1],v[0])
    s='\n\n'.join(f'{f(a)},{f(c)}\n{x}' for a,c,x in L)+'\n'; open(p[:-3]+'sbv','w').write(s); print(p,len(L),len(s),file=sys.stderr)
