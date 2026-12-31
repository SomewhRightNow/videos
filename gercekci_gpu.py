"""gercekci_gpu.py (PC, ComfyUI acikken): kisa klipleri Wan ile 'uzerinden gecerek' gercekcilestirir (video -> video, kismi gurultu).
  python gercekci_gpu.py <is_klasoru> [ad ...]     is_klasoru/is.json: {"klip":[{"ad","dosya5","dosya14","istem","tohum"}],"ayar":[{"ad","model":"5b|14b","den":.45,"adim":4}]}
Cikti: is_klasoru/out/<klip>_<ayar>.mp4 + out/sureler.txt. Sadece standart kutuphane; ffmpeg: FFMPEG ortam degiskeni. GCK_DRY=1: grafigi dogrulatir, uretmez."""
import json,os,sys,time,uuid,subprocess,shutil,tempfile,urllib.request,urllib.parse,urllib.error
C=os.environ.get('COMFY','http://127.0.0.1:8188'); FF=os.environ.get('FFMPEG','ffmpeg'); E=os.environ.get
M={'5b':dict(unet=E('W5_UNET','ti2v5b-Q8_0.gguf'),lora=E('W5_LORA','turbo.safetensors'),vae=E('W5_VAE','wan2.2_vae.safetensors'),shift=8.),
   '14b':dict(unet=E('W14_UNET','Wan2.2-T2V-A14B-LowNoise-Q4_K_M.gguf'),lora=E('W14_LORA','wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors'),vae=E('W14_VAE','wan_2.1_vae.safetensors'),shift=5.)}
TE=E('W_TE','umt5_xxl_fp8_e4m3fn_scaled.safetensors')
def iste(y,veri=None,bas=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(C+y,data=veri,headers=bas or {}),timeout=600) as f: return f.read()
    except urllib.error.HTTPError as e: sys.exit(f'HATA {y}: '+e.read().decode('utf-8','replace')[:3000])
def yukle(p):
    b=uuid.uuid4().hex; n=os.path.basename(p); g=(f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{n}"\r\nContent-Type: video/mp4\r\n\r\n').encode()+open(p,'rb').read()+(f'\r\n--{b}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n--{b}--\r\n').encode()
    return json.loads(iste('/upload/image',g,{'Content-Type':f'multipart/form-data; boundary={b}'}))['name']
def grafik(dosya,istem,tohum,a,on):
    m=M[a['model']]; g={}
    def e(c,**k): i=str(len(g)+1); g[i]=dict(class_type=c,inputs=k); return i
    u=e('UnetLoaderGGUF',unet_name=m['unet']); l=e('LoraLoaderModelOnly',model=[u,0],lora_name=m['lora'],strength_model=1.); s=e('ModelSamplingSD3',model=[l,0],shift=m['shift'])
    t=e('CLIPLoader',clip_name=TE,type='wan',device='default'); p=e('CLIPTextEncode',clip=[t,0],text=istem); n=e('ConditioningZeroOut',conditioning=[p,0]); v=e('VAELoader',vae_name=m['vae'])
    k=e('GetVideoComponents',video=[e('LoadVideo',file=dosya),0]); q=dict(tile_size=512,overlap=64,temporal_size=64,temporal_overlap=8)
    z=e('VAEEncodeTiled',pixels=[k,0],vae=[v,0],**q); x=e('KSampler',model=[s,0],seed=tohum,steps=a['adim'],cfg=1.,sampler_name='euler',scheduler='simple',positive=[p,0],negative=[n,0],latent_image=[z,0],denoise=a['den'])
    d=e('VAEDecodeTiled',samples=[x,0],vae=[v,0],**q); e('SaveImage',images=[d,0],filename_prefix=on); return g
def main():
    J=os.path.abspath(sys.argv[1]); S=json.load(open(J+'/is.json',encoding='utf-8')); O=J+'/out'; os.makedirs(O,exist_ok=True); sec=sys.argv[2:]
    for a in S['ayar']:                                            # ayar disarida: model bir kez yuklenir
        for c in S['klip']:
            ad=f"{c['ad']}_{a['ad']}"; h=f'{O}/{ad}.mp4'
            if (sec and ad not in sec and c['ad'] not in sec) or os.path.exists(h): continue
            t0=time.time(); g=grafik(yukle(os.path.join(J,c['dosya5' if a['model']=='5b' else 'dosya14'])),c['istem'],c['tohum'],a,'gck/'+uuid.uuid4().hex[:8])
            r=json.loads(iste('/prompt',json.dumps(dict(prompt=g,client_id='gck')).encode(),{'Content-Type':'application/json'})); pid=r['prompt_id']; print(ad,'kuyrukta',flush=True)
            if E('GCK_DRY'): continue
            while 1:
                time.sleep(5); H=json.loads(iste('/history/'+pid)).get(pid)
                if not H: continue
                if H['status'].get('status_str')=='error': print('HATA',ad,json.dumps(H['status'])[-1500:],flush=True); H=None; break
                if H['status'].get('completed'): break
            if not H: continue
            T=tempfile.mkdtemp(); I=[i for n in H['outputs'].values() for i in n.get('images',[]) if i['filename'].endswith('.png')]
            for j,i in enumerate(I): open(f'{T}/{j:04d}.png','wb').write(iste('/view?'+urllib.parse.urlencode({k:i[k] for k in ('filename','subfolder','type')})))
            subprocess.run([FF,'-y','-v','error','-framerate','24','-i',T+'/%04d.png','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',h],check=True); shutil.rmtree(T,ignore_errors=True)
            s=f'{ad} {len(I)} kare {(time.time()-t0)/60:.1f} dk'; print(s,flush=True); open(O+'/sureler.txt','a',encoding='utf-8').write(s+'\n')
if __name__=='__main__': main()
