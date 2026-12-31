# gpuac.py (Blender icinde): Cycles'i ekran kartina baglar, her kareden sonra karti dinlendirir
import bpy,os,time,sys
def ac(s):
    ay=os.environ.get('AYGIT','HIP'); c=s.cycles; r=s.render; r.use_persistent_data=True
    if ay!='CPU':
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=ay; p.get_devices(); G=[d for d in p.devices if d.type==ay]
        if not G: print('EKRAN KARTI YOK: '+ay+' aygiti bulunamadi',[(d.name,d.type) for d in p.devices],flush=True); sys.stdout.flush(); os._exit(7)
        for d in p.devices: d.use=d.type==ay and 'Graphics' not in d.name.replace('RX','').replace('Radeon(TM) Graphics','Graphics') or (d.type==ay and len(G)==1)
        if not any(d.use for d in G): G[0].use=True
        print('KART',[d.name for d in p.devices if d.use],flush=True); c.device='GPU'; c.denoising_use_gpu=True
    else: c.device='CPU'
def dinlen(sn): time.sleep(min(20.,sn*float(os.environ.get('DINLEN','0'))))
