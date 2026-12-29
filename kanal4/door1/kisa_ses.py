# kisa_ses.py : kisalarin ses yatagi (film ses.py'nin arac kismi + kisaya ozel olaylar) -> ks_<ad>_vo.wav, _yatak.wav, vo_mix -> ks_<ad>.wav
import json,subprocess,numpy as np,soundfile as sf
def yap(AD,CZ,tot,Z,dugme,muz,KV):
    P='/home/user/Filmler/kanal4/door1'; s=open(P+'/ses.py').read(); ns={'__name__':'yatak'}; exec(compile(s[:s.index("O={x.split()[0]")],'ses_arac','exec'),ns)
    sr=ns['sr']; n=int(tot*sr); out=np.zeros(n+4*sr,np.float32); ns['out']=out; ek,gur,dalg,ort=ns['ek'],ns['gurultu'],ns['dalg'],ns['ort']; q_,PI=np.sin,2*np.pi
    O={x.split()[0]:x.split()[1] for x in ns['ORT'].replace('\n','|').split('|')}; O.update(k1='S',k10='S',k5='S',o1='C',o9='C',n9='S',i7='R'); B={a:(b,e) for a,g,b,e in CZ}
    w=lambda i,k,m=0:[a for q,a,b in Z[i]['w'] if q.lower().startswith(k)][m]; bs=lambda a,d=0.:B[a][0]+d
    for i,(a,g,b,e) in enumerate(CZ):
        for h in O[a]: ort(h,b,e,300+7*i)
        if i: ek('whooshes/whoosh-fast-soft',b-.10,.10)
    def patla(t,g=1.): ek('impacts/impact-heavy-hard',t,.5*g); ek('booms-and-bass/boom-drop-strong',t,.42*g); gur(t-.05,t+2.2,120,4200,.95*g,.05,2.,int(t*7)+3)
    ek('cinematic-hits/cinematic-thunder-massive',0,.30)
    if AD=='kapi':
        patla(.05,.55); ek('booms-and-bass/boom-hit-soft',w(0,'second'),.44); ns['pervane'](B['a2'][0],B['a2'][1],.8); ek('reverse-whooshes/reverse-whoosh-medium-strong',bs('a3',-.7),.26); ek('risers-and-fallers/riser-2s-soft',w(1,'tower')-1.8,.28); ek('booms-and-bass/boom-drop-soft',w(2,'gone'),.34)
        [ek('whooshes/whoosh-medium-soft',bs('h4p',.2+.25*k),.12) for k in range(4)]; ek('impacts/impact-deep-firm',w(3,'other'),.26); patla(w(4,'hit')-.05,.95); ek('whooshes/whoosh-slow-hard',w(4,'around')-.6,.3); [ek('booms-and-bass/bass-808-short',bs('h5c',.2+.95*k),.30) for k in range(3)]; ek('risers-and-fallers/riser-1s-strong',w(5,'closing')-1.,.36)
        ek('mechanical/mechanical-latch-heavy',w(6,'shut')-.06,.7,hiz=.6); ek('impacts/impact-heavy-hard',w(6,'shut')-.04,.8); ek('booms-and-bass/boom-drop-strong',w(6,'shut'),.5); ek('booms-and-bass/boom-hit-soft',w(7,'open'),.36)
    if AD=='oda':
        ek('risers-and-fallers/riser-2s-soft',bs('f2b',-1.9),.26); ek('mechanical/mechanical-latch-heavy',bs('f2b',-.08),.36,hiz=.7); ek('foley/foley-wood-touch',w(1,'floor'),.4,hiz=.7); ek('shimmers/shimmer-medium-soft',bs('f2a',.3),.18); ek('shimmers/shimmer-short-soft',w(1,'bronze'),.2); ek('booms-and-bass/boom-hit-soft',w(2,'feet'),.34); gur(bs('f6b',.8),B['f6b'][1],60,420,.12,.4,.4,9,dalg(.6,.5)); patla(bs('f3b',.9),.45)
        [ek('mechanical/mechanical-ratchet-heavy',bs('f4a',.3+.8*k),.22,hiz=.8) for k in range(3)]; ek('risers-and-fallers/riser-1s-strong',w(4,'snapped')-1.,.3); ek('impacts/impact-medium-hard',w(4,'snapped')+.02,.7,hiz=1.3); ek('whooshes/whoosh-fast-hard',w(4,'snapped')+.08,.42)
        gur(bs('f4c'),B['f4c'][1]-.02,300,2600,.5,1.2,.05,71); t=w(5,'hit')+.02; ek('everyday-props/props-splash',t,.75); patla(t,.55); gur(t+.1,t+2.6,200,1500,.42,.05,1.8,72); ek('booms-and-bass/boom-hit-soft',w(6,'work'),.4)
    if AD=='halat':
        patla(.12,.95); ek('booms-and-bass/boom-hit-soft',w(0,'holding'),.36); [ek('impacts/impact-deep-soft',bs('d4',.2+.42*k),.2,hiz=.85+.03*k) for k in range(6)]; gur(bs('e7',.2),bs('e7',2.6),50,180,.6,.2,.6,64,lambda s:.6+.4*q_(PI*19*s)); gur(bs('e7',1.2),bs('e7',2.8),260,3400,.4,.15,.5,63,lambda s:.7+.3*q_(PI*27*s)); ek('cinematic-hits/cinematic-metal-big',w(2,'cables'),.32)
        [ek('impacts/impact-deep-firm',bs('i6',.62*4.27+.04*k),.28) for k in range(3)]; ek('booms-and-bass/boom-drop-strong',w(3,'one'),.4); [ek('foley/foley-wood-slide',bs('i7',.4+1.*k),.22,hiz=.3) for k in range(2)]; ek('digital/digital-power-down',w(4,'nothing')-.1,.28); gur(*B['i4a'],700,3600,.18,.1,.3,95,lambda s:.3+.7*(q_(PI*3.7*s)>0)); ek('booms-and-bass/boom-hit-soft',w(5,'three'),.4); patla(w(6,'own')-.05,.5)
    ek('mechanical/mechanical-switch-light',dugme,.4,hiz=1.2); fx=out[:n].copy(); fx/=max(1.,np.abs(fx).max()/.92)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(muz[1]),'-t',str(tot),'-i',f'/dev/shm/door/muz/{muz[0]}.mp3','-ac','1','-ar',str(sr),'-af','acompressor=threshold=-26dB:ratio=2.2:attack=30:release=400','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); a/=np.sqrt((a**2).mean())+1e-9; mus=np.zeros(n,np.float32); mus[:min(n,len(a))]=a[:n]*.10; e=int(.25*sr); mus[:e]*=np.linspace(0,1,e); mus[-e:]*=np.linspace(1,.2,e)
    y=mus+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write(KV+'_yatak.wav',y,sr); vo,r=sf.read(f'/dev/shm/door/kv/{AD}_s.wav',dtype='float32'); vo=vo.mean(1) if vo.ndim>1 else vo; vo=np.interp(np.arange(0,len(vo),r/sr),np.arange(len(vo)),vo).astype(np.float32); v=np.zeros(n,np.float32); v[:min(n,len(vo))]=vo[:n]; sf.write(KV+'_vo.wav',v,sr)
    q=subprocess.run(['/home/user/.ttsvenv/bin/python','/home/user/Filmler/_engine/tools/vo_mix.py','--vo',KV+'_vo.wav','--music',KV+'_yatak.wav','--dur',f'{tot:.3f}','--out',KV+'.wav','--gap','13'],capture_output=True,text=True); print(AD,tot,q.returncode,q.stdout[-420:],q.stderr[-300:])
