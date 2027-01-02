import subprocess as s,numpy as np,soundfile as sf,sys
V='/tmp/claude-0/s/785881050587/scratchpad/eyfel/eyfel_2K.mp4'; R=48000
s.run(['ffmpeg','-v','error','-y','-i',V,'-ar','48000','-ac','2','zemin.wav']); b,_=sf.read('zemin.wav')
def lufs(p): 
    o=s.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float(o.split('Summary')[1].split('I:')[1].split('LUFS')[0])
for k in('a_Rupert','a_Wyatt','a_Jett','b_Rupert'):
    s.run(['ffmpeg','-v','error','-y','-i',k+'.wav','-ar','48000','-ac','1','-af','highpass=f=70,silenceremove=start_periods=1:start_threshold=-45dB,acompressor=threshold=-20dB:ratio=2.5:attack=2:release=120','t.wav'])
    v,_=sf.read('t.wav'); sf.write('t2.wav',v,R); v=v*10**((-16-lufs('t2.wav'))/20); i=int(.25*R); n=len(v)
    t=np.arange(len(b))/R; e=.25+n/R; g=np.interp(t,[0,e-.15,e+.9],[10**(-13/20),10**(-13/20),1]); x=b*g[:,None]; x[i:i+n]+=v[:,None]; 
    pk=np.abs(x).max(); sf.write('h.wav',x,R,subtype='FLOAT'); s.run(['ffmpeg','-v','error','-y','-i','h.wav','-af','aresample=192000,alimiter=limit=0.82:attack=4:release=60:level=0,aresample=48000',f'tam_{k}.wav']); s.run(['ffmpeg','-v','error','-y','-i',f'tam_{k}.wav','-t','7',f'mix_{k}.wav']); print(k,'bitis',round(e,2),'tepe',round(pk,2),'LUFS',lufs(f'tam_{k}.wav'),flush=True)
