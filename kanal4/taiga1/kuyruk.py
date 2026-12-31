# kuyruk.py : vo_mix son kelimede kesiyor (sidechain) -> filmin son saniyelerine ayni muzik kaldigi yerden, sonerek eklenir. mix.wav -> mix_tam.wav
import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1'); from plan import SON
D='/dev/shm/taiga/'; x,sr=sf.read(D+'mix.wav',dtype='float32'); N=int(round(SON*sr)); Z={z['i']:z for z in json.load(open(D+'zaman.json'))['sat']}
b0=170.-(Z[47]['a']-.4); t0=len(x)/sr-.45; d=SON-t0        # muzigin kaynaktaki yeri = b0 + film zamani
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{b0+t0:.4f}','-t',f'{d:.4f}','-i',D+'muz/Clean_Soul.mp3','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
a*=10**(-31/20)/(np.sqrt((a**2).mean())+1e-9); m=len(a); r=int(.9*sr); e=np.ones(m,np.float32); e[:r]=np.linspace(0,1,r)**1.3; f=int(2.*sr); e[-f:]*=np.linspace(1,0,f)
y=np.zeros((N,2),np.float32); y[:len(x)]=x[:N]; k=int(t0*sr); q=min(m,N-k); y[k:k+q]+=(a*e[:,None])[:q]; s=int(.02*sr); sf.write(D+'mix_tam.wav',np.clip(y,-.89,.89),sr); print('kuyruk',round(t0,2),'->',round(N/sr,2))
