"""gercekci_gpu.py (PC, ComfyUI acikken): kisa klipleri Wan ile 'uzerinden gecerek' gercekcilestirir (video -> video, kismi gurultu).
  python gercekci_gpu.py <is_klasoru> [ad ...]     is_klasoru/is.json: {"klip":[{"ad","dosya5","dosya14","istem","tohum"}],"ayar":[{"ad","model":"5b|14b","den":.45,"adim":4}]}
UZUN KLIP: 49 kareden uzun kaynak parca parca islenir ("parca": 49 ya da 81); her parca bir oncekinin SON 9 karesini sabit tutarak baslar (gurultu maskesi) -> ek yeri surer.
"maske": gri video, siyah = kaynak aynen kalir. "ayarlar": ["14b35"] klip yalniz bu ayarlarla. "buyut": 1 -> PC'deki buyutme modeliyle ayrica <ad>_hd.mp4. Yarim kalirsa ayni komut kaldigi parcadan surer (is_klasoru/ara).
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
BAG=9
def grafik(dosya,istem,tohum,a,on,maske=None):
    m=M[a['model']]; g={}
    def e(c,**k): i=str(len(g)+1); g[i]=dict(class_type=c,inputs=k); return i
    u=e('UnetLoaderGGUF',unet_name=m['unet']); l=e('LoraLoaderModelOnly',model=[u,0],lora_name=m['lora'],strength_model=1.); s=e('ModelSamplingSD3',model=[l,0],shift=m['shift'])
    t=e('CLIPLoader',clip_name=TE,type='wan',device='default'); p=e('CLIPTextEncode',clip=[t,0],text=istem); n=e('ConditioningZeroOut',conditioning=[p,0]); v=e('VAELoader',vae_name=m['vae'])
    k=e('GetVideoComponents',video=[e('LoadVideo',file=dosya),0]); q=dict(tile_size=512,overlap=64,temporal_size=64,temporal_overlap=8)
    z=e('VAEEncodeTiled',pixels=[k,0],vae=[v,0],**q)
    if maske: z=e('SetLatentNoiseMask',samples=[z,0],mask=[e('ImageToMask',image=[e('GetVideoComponents',video=[e('LoadVideo',file=maske),0]),0],channel='red'),0])
    x=e('KSampler',model=[s,0],seed=tohum,steps=a['adim'],cfg=1.,sampler_name='euler',scheduler='simple',positive=[p,0],negative=[n,0],latent_image=[z,0],denoise=a['den'])
    d=e('VAEDecodeTiled',samples=[x,0],vae=[v,0],**q); e('SaveImage',images=[d,0],filename_prefix=on); return g
def buyut_grafik(dosya,model,on):
    return {'1':dict(class_type='LoadVideo',inputs=dict(file=dosya)),'2':dict(class_type='GetVideoComponents',inputs=dict(video=['1',0])),'3':dict(class_type='UpscaleModelLoader',inputs=dict(model_name=model)),
            '4':dict(class_type='ImageUpscaleWithModel',inputs=dict(upscale_model=['3',0],image=['2',0])),'5':dict(class_type='ImageScale',inputs=dict(image=['4',0],upscale_method='lanczos',width=2560,height=1408,crop='disabled')),'6':dict(class_type='SaveImage',inputs=dict(images=['5',0],filename_prefix=on))}
def ff(*a): subprocess.run([FF,'-y','-v','error',*map(str,a)],check=True)
def bekle(g):                                                     # kuyruga at, bitince PNG baytlari (sirali); hata -> None
    pid=json.loads(iste('/prompt',json.dumps(dict(prompt=g,client_id='gck')).encode(),{'Content-Type':'application/json'}))['prompt_id']
    if E('GCK_DRY'): return []
    while 1:
        time.sleep(float(E('GCK_BEKLE','5'))); H=json.loads(iste('/history/'+pid)).get(pid)
        if not H: continue
        if H['status'].get('status_str')=='error': print('HATA',json.dumps(H['status'])[-1500:],flush=True); return None
        if H['status'].get('completed'): break
    I=[i for n in H['outputs'].values() for i in n.get('images',[]) if i['filename'].endswith('.png')]
    return [iste('/view?'+urllib.parse.urlencode({k:i[k] for k in ('filename','subfolder','type')})) for i in I]
def bosalt():                                                      # parcalar arasi bellek bosalt: 2. ve 3. denemede sure klip basina 4 -> 17 dk'ya tirmanmisti
    try: iste('/free',b'{"unload_models":true,"free_memory":true}',{'Content-Type':'application/json'})
    except SystemExit: pass
    time.sleep(0 if E('GCK_BEKLE') else 4)
def plan(N,P,b=BAG):                                              # [(baslangic, uzunluk 4k+1)]; kuyrukta <=4 kare kalirsa son kare tekrarlanir
    O=[(0,min(P,-(-(N-1)//4)*4+1))]; son=O[0][1]
    while N-son>4: s=son-b; L=min(P,-(-(N-s-1)//4)*4+1); O.append((s,L)); son=s+L
    return O
def main():
    J=os.path.abspath(sys.argv[1]); S=json.load(open(J+'/is.json',encoding='utf-8')); O=J+'/out'; os.makedirs(O,exist_ok=True); sec=sys.argv[2:]
    def log(s): print(s,flush=True); open(O+'/sureler.txt','a',encoding='utf-8').write(s+'\n')
    for a in S['ayar']:                                            # ayar disarida: model bir kez yuklenir
        for c in S['klip']:
            ad=f"{c['ad']}_{a['ad']}"; h=f'{O}/{ad}.mp4'
            if (sec and ad not in sec and c['ad'] not in sec) or a['ad'] not in c.get('ayarlar',[a['ad']]): continue
            if not os.path.exists(h):
                W=f'{J}/ara/{ad}'; os.makedirs(W,exist_ok=True)
                if not os.path.exists(W+'/k0000.png'):
                    ff('-i',os.path.join(J,c['dosya5' if a['model']=='5b' else 'dosya14']),'-start_number',0,W+'/k%04d.png')
                    if c.get('maske'): ff('-i',os.path.join(J,c['maske']),'-start_number',0,W+'/m%04d.png')
                N=len([x for x in os.listdir(W) if x[0]=='k']); n0=lambda j:min(j,N-1); T0=time.time(); tamam=True
                if not os.path.exists(W+'/siyah.png'): ff('-i',W+'/k0000.png','-vf','geq=0:128:128,format=rgb24','-frames:v',1,W+'/siyah.png'); ff('-i',W+'/siyah.png','-vf','negate',W+'/beyaz.png')
                P=plan(N,c.get('parca',49))
                for i,(s,L) in enumerate(P):
                    say=f'{W}/p{i}.tamam'
                    if os.path.exists(say): continue
                    t0=time.time(); T=tempfile.mkdtemp()
                    for j in range(L):
                        b=i>0 and j<BAG; shutil.copyfile(f'{W}/o{s+j:04d}.png' if b else f'{W}/k{n0(s+j):04d}.png',f'{T}/g{j:04d}.png')
                        shutil.copyfile(W+'/siyah.png' if i>0 and j<BAG+2 else f'{W}/m{n0(s+j):04d}.png' if c.get('maske') else W+'/beyaz.png',f'{T}/m{j:04d}.png')   # +2: maske zamanda 4'e 1 iner, 3. gizil kare tam kapali kalsin
                    ek=uuid.uuid4().hex[:6]; V=f'{T}/{ad}_{i}_{ek}.mp4'; ff('-framerate',24,'-i',T+'/g%04d.png','-c:v','libx264','-crf',4,'-pix_fmt','yuv420p',V); mk=None
                    if i or c.get('maske'): mk=f'{T}/{ad}_{i}_{ek}_m.mp4'; ff('-framerate',24,'-i',T+'/m%04d.png','-c:v','libx264','-crf',2,'-pix_fmt','yuv420p',mk); mk=yukle(mk)
                    R=bekle(grafik(yukle(V),c['istem'],c['tohum']+i,a,'gck/'+uuid.uuid4().hex[:8],mk)); shutil.rmtree(T,ignore_errors=True)
                    if E('GCK_DRY'): print(ad,i,'kuyrukta',flush=True); tamam=False; break
                    if not R or len(R)!=L: print('EKSIK',ad,i,R and len(R),L,flush=True); tamam=False; break
                    for j in range(BAG if i else 0,L): open(f'{W}/o{s+j:04d}.png','wb').write(R[j])
                    open(say,'w').write('1'); log(f'{ad} parca {i+1}/{len(P)} kare {s}-{s+L-1} {(time.time()-t0)/60:.1f} dk'); bosalt()
                if not tamam: continue
                for j in range(P[-1][0]+P[-1][1],N): shutil.copyfile(f'{W}/o{j-1:04d}.png',f'{W}/o{j:04d}.png')
                ff('-framerate',24,'-i',W+'/o%04d.png','-frames:v',N,'-c:v','libx264','-crf',12,'-preset','slow','-pix_fmt','yuv420p',h); log(f"{ad} BITTI {N} kare, ek yerleri {[s+BAG for s,_ in P[1:]]}, {(time.time()-T0)/60:.1f} dk")
            if c.get('buyut') and os.path.exists(h) and not os.path.exists(f'{O}/{ad}_hd.mp4'):
                X=json.loads(iste('/object_info/UpscaleModelLoader'))['UpscaleModelLoader']['input']['required']['model_name']; X=X[0] if isinstance(X[0],list) else X[1].get('options',[]); X=sorted(X,key=lambda n:('ultrasharp' not in n.lower(),'realesrgan' not in n.lower(),'x4' not in n.lower()))
                if not X: log('BUYUTME MODELI YOK, atlandi'); continue
                t0=time.time(); T=tempfile.mkdtemp(); K=24; n=0; iyi=True; N=int(c.get('buyutkare',48))
                while n<N and iyi:                                       # 24'er kare: bellek tasmasin
                    V=f'{T}/b{n}_{uuid.uuid4().hex[:6]}.mp4'; ff('-i',h,'-vf',f'select=between(n\\,{n}\\,{min(n+K,N)-1}),setpts=N/24/TB','-r',24,'-c:v','libx264','-crf',4,'-pix_fmt','yuv420p',V); R=bekle(buyut_grafik(yukle(V),X[0],'gck/'+uuid.uuid4().hex[:8])); iyi=bool(R)
                    for j,b in enumerate(R or []): open(f'{T}/u{n+j:04d}.png','wb').write(b)
                    n+=K
                if iyi: ff('-framerate',24,'-i',T+'/u%04d.png','-c:v','libx264','-crf',14,'-pix_fmt','yuv420p',f'{O}/{ad}_hd.mp4'); log(f'{ad}_hd {X[0]} {(time.time()-t0)/60:.1f} dk')
                shutil.rmtree(T,ignore_errors=True); bosalt()
if __name__=='__main__': main()
