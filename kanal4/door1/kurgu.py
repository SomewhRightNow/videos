# kurgu.py : KISA SURUM (kullanici 29.12 '13 dk cok uzun'). Eski saat (13:03, zaman_uzun.json + vo_ham.wav + ESKI_P) -> film saati.
# kurgu.py yap : /dev/shm/door/vo.wav + zaman.json + kurgu.json yazar ; import: yeni(t) eski saniye -> film saniyesi (kesilen yer: None), PL cekim listesi
# Cikan yerler: 7 (kaya batiyor), 9 (Drummond Castle), 11-14 (kucuk kule, tanitim), 19-23 (is saatleri dokumu), 25b (avukat), 28 (cam), 30c, 31b, 35-42 (nobet, Jean, tutku), 45c, 51b, 63, 67c, 71a, 74
import json,os,sys,numpy as np
D='/dev/shm/door'; UZ=D+'/zaman_uzun.json'; KJ=D+'/kurgu.json'
# parca: ('v', eski bas, eski son) konusma ; ('n', blok). Kesim yerleri +-.22 sn icinde en sessiz ana kayar
PR=[('v',0,62.85),('v',71.08,80.65),('v',94.62,106.15),('n','N1'),('n','N2'),('v',220.72,225.95),('v',236.45,256.72),('v',269.72,285.72),('n','N3'),('v',310.72,345.12),('n','N4'),('v',451.4,465.0),('v',468.9,529.45),('v',532.05,643.95),('v',647.3,659.75),('n','N5'),('v',677.2,689.25),('v',692.6,718.65),('v',723.55,747.75),('v',757.3,783.0)]
BOS={'N1':.55,'N2':.45,'N3':.42,'N4':.75,'N5':.75}              # bloktan once sessizlik
NO={'N1':101,'N2':102,'N3':103,'N4':104,'N5':105}
# blok cekimleri: (soz ya da saniye, kacinci, sahne)
NP={'N1':[(0,0,'c0'),('and',0,'c3'),('on',0,'m48524'),('but',0,'m46423'),('if',0,'c4'),('now',0,'d0'),('but',1,'d4')],
 'N2':[(0,0,'d7'),('they',2,'d6')],'N3':[('so',0,'m43603'),('drilled',0,'e7'),('steel',0,'e8')],'N4':[(0,0,'f11a'),('poured',0,'f11c')],'N5':[(0,0,'i2b'),('motion',0,'i2'),('on',0,'i3')]}
TASI={'e2':-.6,'i10':-1.35,'h10b':1.11}                                      # cekim basini kaydir
AT=set('b2 b4 b4b m1089 c1 c2 c5 c6 c7 m21114 m47822 m6973 m9666 m34741 f11b e4 e4b e4c m15504 g6l_ h11 i8'.split())      # eski plandan gelmeyecek cekimler
if os.path.exists(KJ):
    K=json.load(open(KJ)); SON=K['son']
    def yeni(t):
        for a,b,n in K['h']:
            if a-.02<=t<=b+.02: return round(n+t-a,3)
        return None
def yap():
    import soundfile as sf,subprocess
    if not os.path.exists(UZ): import shutil; shutil.copy(D+'/zaman.json',UZ)
    y,sr=sf.read(D+'/vo_ham.wav',dtype='float32'); Z={s['i']:s for s in json.load(open(UZ))['sat']}; e=np.sqrt(np.convolve(y**2,np.ones(int(.05*sr))/int(.05*sr),'same'))
    def sessiz(t):
        if t<=0 or t>=len(y)/sr: return min(max(t,0),len(y)/sr)
        a,b=int((t-.22)*sr),int((t+.22)*sr); q=e[a:b]; ix=np.flatnonzero(q<=max(.0015,q.min()*1.3)); return (a+ix[len(ix)//2])/sr
    rms=lambda x:float(np.sqrt((x[np.abs(x)>.01]**2).mean())); gR=rms(y); out=[]; t=0.; h=[]; SA=[]; blok={}
    for tur,*p in PR:
        if tur=='v':
            a,b=sessiz(p[0]),sessiz(p[1]); x=y[int(a*sr):int(b*sr)].copy(); r=int(.012*sr); x[:r]*=np.linspace(0,1,r); x[-r:]*=np.linspace(1,0,r)
            if h and out and a-h[-1][1]>.5 and out[-1][0]=='v': bos=max(0,.34-0.); out.append(('b',np.zeros(int(bos*sr),np.float32))); t+=bos
            elif out and out[-1][0]=='n': out.append(('b',np.zeros(int(.38*sr),np.float32))); t+=.38
            h.append([a,b,t]); out.append(('v',x)); print('eski',round(a,2),round(b,2),'->',round(t,2),'kenar',round(float(e[int(min(a*sr,len(e)-1))]),4),round(float(e[int(min(b*sr,len(e)-1))]),4))
            for i,s in Z.items():
                w=[(q,round(u-a+t,3),round(v-a+t,3)) for q,u,v in s['w'] if (a==0 or a-.12<=u) and u<b-.03]
                if len(w)>2 or (w and len(w)==len(s['w'])): SA.append(dict(i=i,a=w[0][1],b=round(min(s['b'],b)-a+t,3),w=w,tam=len(w)==len(s['w'])))
            t+=len(x)/sr
        else:
            ad=p[0]; out.append(('b',np.zeros(int(BOS[ad]*sr),np.float32))); t+=BOS[ad]; x,s2=sf.read(f'{D}/ek/{ad}.wav',dtype='float32'); x=x if x.ndim==1 else x.mean(1)
            if s2!=sr: x=np.interp(np.arange(0,len(x),s2/sr),np.arange(len(x)),x).astype(np.float32)
            x=x*(gR/rms(x)); r=int(.012*sr); x[:r]*=np.linspace(0,1,r); x[-r:]*=np.linspace(1,0,r); J=json.load(open(f'{D}/ek/{ad}.json')); out.append(('n',x)); w=[]; son=0.
            for q,u,v in J['w']:
                if u is None: continue
                w.append((q,round(max(u,.05)+t,3),round(max(v,.1)+t,3)))
            SA.append(dict(i=NO[ad],a=round(t,3),b=round(t+len(x)/sr-.08,3),w=w,tam=True)); blok[ad]=[t,t+len(x)/sr]; print('blok',ad,round(t,2),round(len(x)/sr,2)); t+=len(x)/sr
    Y=np.concatenate([x for _,x in out]); sf.write(D+'/vo_kisa_ham.wav',Y,sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/vo_kisa_ham.wav','-af','highpass=f=65,equalizer=f=220:t=q:w=1:g=-1.2,equalizer=f=3400:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.2:attack=12:release=160:makeup=2,aecho=0.9:0.35:11|17:0.05|0.035,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000',D+'/vo.wav'],check=True)
    M_={}
    for z in SA:                                                 # ortasi kesilen satir tek kayit olur
        if z['i'] in M_: m=M_[z['i']]; m['w']+=z['w']; m['b']=z['b']; m['tam']=False
        else: M_[z['i']]=z
    SA=list(M_.values())
    json.dump(dict(sure=t,sat=SA),open(D+'/zaman.json','w')); son=round(t+3.7,3)                       # sonda soru karti
    # cekimler
    from plan import eski; o=[]; zs={s['i']:s for s in SA}
    for c in eski():
        ad=('m%d'%c['ad']) if c['tur']=='m' else c['ad']
        if ad in AT: continue
        for a,b,n in h:
            u,v=max(c['a'],a),min(c['b'],b)
            if v-u>.9 or (v-u>.3 and c['a']>=a and c['b']<=b): o.append([round(n+u-a,3),ad]); break
    for ad,L in NP.items():
        for s,k,sh in L:
            if sh in [x[1] for x in o]: o=[x for x in o if x[1]!=sh]
            q=[x[1] for x in zs[NO[ad]]['w'] if x[0].lower()==s]; assert s==0 or len(q)>k,(ad,s,k,q); u=blok[ad][0]-.12 if s==0 else q[k]-.06
            o.append([round(u,3),sh])
    o=[[round(t_+TASI.get(a_,0),3),a_] for t_,a_ in o]; o.sort(); o[0][0]=0.; json.dump(dict(son=son,h=h,blok=blok,p=o),open(KJ,'w')); print('SON',son,f'{int(son//60)}:{son%60:04.1f}',len(o),'cekim')
if __name__=='__main__' and sys.argv[1:2]==['yap']: sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); yap()
