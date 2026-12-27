# vofit.py <in dir> <out dir> [wps]: gentle per-line pace evening (max 1.12x, pitch kept) + equal loudness per line
import json,soundfile as sf,subprocess,sys,os,numpy as np
A,O=sys.argv[1:3]; tgt=float(sys.argv[3]) if len(sys.argv)>3 else 2.8; os.makedirs(O,exist_ok=True); L=[x[1] for x in json.load(open('lines.json'))]; T=0; out=[]
for i,s in enumerate(L):
    f=f'{A}/{i:02d}.wav'; a,sr=sf.read(f); d=len(a)/sr; w=len(s.split())/d; k=min(1.12,max(1.,tgt/w)); fr=a[:len(a)//480*480].reshape(-1,480); e=np.sqrt((fr**2).mean(1)); g=-23-20*np.log10(np.sqrt((e[e>e.max()*.1]**2).mean())); g=max(-6,min(6,g))
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'volume={g:.2f}dB'+(f',atempo={k:.4f}' if k>1.005 else ''),'-ar','48000','-ac','1',f'{O}/{i:02d}.wav'],check=True); n=sf.info(f'{O}/{i:02d}.wav').duration; T+=n; out.append(f'{i}:{n:.1f}s/{len(s.split())/n:.2f}')
print(*out); print('total',round(T,1))
