"""Açılış sorusunu zemine bindirir: burj.wav (kurgu.py ses) + ses/y_Jetts_33.wav (Yufflo'nun sesi) -> burj_sesli.wav"""
import subprocess as s,numpy as np,soundfile as sf
G='/dev/shm/swing2/'; R=48000
def lufs(p): o=s.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float(o.split('Summary')[1].split('I:')[1].split('LUFS')[0])
b,_=sf.read(G+'burj.wav'); s.run(['ffmpeg','-v','error','-y','-i',G+'ses/y_Jetts_33.wav','-ar','48000','-ac','1','-af','highpass=f=70,silenceremove=start_periods=1:start_threshold=-45dB,acompressor=threshold=-20dB:ratio=2.5:attack=2:release=120',G+'t.wav'],check=True)
v,_=sf.read(G+'t.wav'); v=v*10**((-15-lufs(G+'t.wav'))/20); i=int(.2*R); n=len(v); t=np.arange(len(b))/R; e=.2+n/R; d=10**(-13/20)
x=b*np.interp(t,[0,e-.15,e+.9],[d,d,1])[:,None]; x[i:i+n]+=v[:,None]; sf.write(G+'h.wav',x,R,subtype='FLOAT')
k=0.
for _ in range(3): s.run(['ffmpeg','-v','error','-y','-i',G+'h.wav','-af',f'volume={k}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=60:level=0,aresample=48000',G+'burj_sesli.wav'],check=True); k+=-14-lufs(G+'burj_sesli.wav')
print('soru bitişi',round(e,2),'LUFS',lufs(G+'burj_sesli.wav'),len(x)/R)
