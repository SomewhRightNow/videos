#!/usr/bin/env python3
"""Kisa video denetimi (_skills/KISA_REHBER.md). kisa_denet.py video [--kanca "METIN"] [--vo temiz_vo.wav] [--max-cekim 4.5] [--istisna 2]
Olcer: sure, ilk 1 sn hareketi, cekim suresi, kanca kelime sayisi, konusma boslugu + son kelimeden sonraki kuyruk (temiz ses verilirse), ilk-son kare benzerligi. Cikis 2 = KALDI"""
import argparse,subprocess,sys,numpy as np
a=argparse.ArgumentParser(); a.add_argument('video'); a.add_argument('--kanca',default=''); a.add_argument('--vo'); a.add_argument('--max-cekim',type=float,default=4.5); a.add_argument('--istisna',type=int,default=0); a=a.parse_args()
w,h=144,256; b=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',a.video,'-an','-vf',f'fps=24,scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
f=np.frombuffer(b,np.uint8).reshape(-1,h,w).astype(np.float32); d=np.abs(np.diff(f,axis=0)).mean((1,2)); n=len(f)/24; R=[]
m=np.array([np.median(d[max(0,i-12):i+13]) for i in range(len(d))]); c=[i+1 for i in range(len(d)) if d[i]>12 and d[i]>4*m[i]+3]; c=[x for k,x in enumerate(c) if not k or x-c[k-1]>4]; t=[0]+[x/24 for x in c]+[n]; g=np.diff(t)
def yaz(ad,ok,s,uyari=False): R.append(ok or uyari); print(('GECTI ' if ok else 'UYARI ' if uyari else 'KALDI '),ad,s)
yaz('sure',15<=n<=45,f'{n:.1f} sn (hedef 25-40)',uyari=n<=60)
yaz('ilk 1 sn hareket',d[:24].mean()>=2.5,f'{d[:24].mean():.2f} (en az 2.5)')
u=[(round(t[i],1),round(float(g[i]),1)) for i in range(len(g)) if g[i]>a.max_cekim]; yaz('cekim suresi',len(u)<=a.istisna,f'{len(g)} cekim, ortalama {g.mean():.1f} sn, en uzun {g.max():.1f}; uzun olanlar (an, sure): {u}')
if a.kanca: k=len(a.kanca.split()); yaz('kanca',k<=7,f'{k} kelime')
s=np.abs(f[0]-f[-1]).mean(); yaz('dongu (ilk-son kare farki)',s<=30,f'{s:.0f} (30 alti iyi)',uyari=True)
if a.vo:
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',a.vo,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same'))[::160]; q=np.flatnonzero(e>max(.006,np.percentile(e,95)*.05)); z=np.diff(q)*.01; o=[(round(q[i]*.01,1),round(float(z[i]),2)) for i in np.flatnonzero(z>.45)]
    yaz('konusma boslugu',not o,f'0,45 sn ustu: {o}'); yaz('son kelimeden sonra',n-q[-1]*.01<=1.,f'{n-q[-1]*.01:.2f} sn (en cok 1)'); yaz('ilk kelime',q[0]*.01<=.35,f'{q[0]*.01:.2f} sn')
print('KISA DENETIM','GECTI' if all(R) else 'KALDI'); sys.exit(0 if all(R) else 2)
