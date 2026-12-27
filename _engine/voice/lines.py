# VO lines with a fixed narrator (reference clip) : lines.py REFWAV REFTEXT_FILE lines.json outdir lang idx...
import sys,os,json,re,time,difflib,subprocess; sys.path.insert(0,'/dev/shm/vox'); import vx,torch,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
ref,reft,lj,out,lang=sys.argv[1:6]; only=[int(x) for x in sys.argv[6:]]; os.makedirs(out,exist_ok=True)
L=json.load(open(lj)); m=vx.load(); sr=m.tts_model.sample_rate; w=WhisperModel('small.en' if lang=='en' else 'small',device='cpu',compute_type='int8',cpu_threads=2)
NUM=set('zero one two three four five six seven eight nine ten eleven twelve nineteen twenty thirty fifty sixty hundred thousand million billion trillion and percent'.split())
FIX={'metres':'meters','kilometres':'kilometers','colour':'color'}
def norm(s):
    s=re.sub(r'[\d][\d,.]*(st|nd|rd|th|s)?%?',' ',s.lower().replace('-',' ')); s=re.sub(r"[^\w\s]",'',s); return [FIX.get(x,x) for x in s.split() if x not in NUM]
rt=open(reft).read().strip(); R={}; STY=os.environ.get('STY','(calm, slow, unhurried documentary narration, natural pauses between sentences)')
for i,l in enumerate(L):
    if only and i not in only: continue
    o=f'{out}/{i:02d}.wav'
    if os.path.exists(o) and not only: continue
    text=l[1] if isinstance(l,list) else l; best=(-1,)
    for k in range(3):
        torch.manual_seed(500+i*7+k*101); t=time.time()
        a=m.generate(text=STY+text,reference_wav_path=ref,cfg_value=2.0,inference_timesteps=10); a=np.asarray(a,dtype='float32').squeeze()
        a16=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype('float32')
        h=' '.join(s.text for s in w.transcribe(a16,language=lang,temperature=0.0,condition_on_previous_text=False,beam_size=3)[0]); r=difflib.SequenceMatcher(None,norm(text),norm(h)).ratio()
        wps=len(text.split())/(len(a)/sr)
        sc=r-max(0,wps-3.5)*.15-max(0,2.1-wps)*.3
        if sc>best[0]: best=(sc,a,h,wps)
        if sc>=float(os.environ.get('ACC','.95')): break
    a=best[1]; e=np.convolve(np.abs(a),np.ones(480)/480,'same'); idx=np.where(e>.012*max(1e-3,e.max()/.3))[0]; a=a[max(0,idx[0]-int(.04*sr)):idx[-1]+int(.12*sr)]
    sf.write('/dev/shm/vox/tmp/l_%s_%02d.wav'%(lang,i),a,sr); subprocess.run(['ffmpeg','-y','-v','error','-i','/dev/shm/vox/tmp/l_%s_%02d.wav'%(lang,i),'-af','highpass=f=60','-ar','48000','-ac','1',o],check=True)
    R[i]=[round(best[0],3),round(best[3],2),best[2]]; json.dump(R,open(f'{out}/check_{os.getpid()}.json','w'),indent=1,ensure_ascii=False); print(i,round(best[0],3),'wps',round(best[3],2),'try',k+1,'sec',round(time.time()-t),flush=True)
print('VO_DONE',flush=True)
