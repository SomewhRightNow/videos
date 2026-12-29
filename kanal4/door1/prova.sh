# prova.sh ad:sure ... : her cekimden 2 kucuk kare (basi, sonu) -> k/pr.png ; 3'er paralel
cd /dev/shm/door; export RF=6 TH=1
cat > pr_py.py <<'P'
import sys,os; sys.argv=['x','--']+sys.argv[sys.argv.index('--')+1:]; import runpy
sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); import motor,bpy,time
def kucuk(ad,T,S=6,poz=0.,W=1280,H=720,sic=4,tek=None,**k):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=6; c.use_denoising=True; c.max_bounces=max(4,k.get("gec",2)); c.transmission_bounces=k.get("gec",2); c.use_light_tree=True; c.sample_clamp_indirect=4; r.resolution_x=480; r.resolution_y=270; r.threads_mode='FIXED'; r.threads=1; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=poz; r.image_settings.file_format='PNG'
    for i,t in enumerate((T*.12,T*.92)): a=time.time(); s.frame_set(round(t*motor.RF)); r.filepath=f'/dev/shm/door/k/pr_{ad}_{i}.png'; bpy.ops.render.render(write_still=True)
    print('PROVA',ad,round(time.time()-a,1),flush=True)
motor.ciz=kucuk; src=open('/home/user/Filmler/kanal4/door1/sahne.py').read(); exec(compile(src,'sahne.py','exec'),{'__name__':'__main__'})
P
printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'a={}; timeout 100 blender -b --python pr_py.py -- ${a%:*} ${a#*:} 2>&1 </dev/null | grep -E "PROVA|Error|sahne.*line|File.*line [0-9]+, in [a-z]" | grep -v CUEW | sed "s/^/${a%:*} /"'
python3 - "$@" <<'P'
import sys,os; from PIL import Image,ImageDraw
A=[a.split(':')[0] for a in sys.argv[1:]]; n=2; S=Image.new('RGB',(480*4,270*((len(A)+1)//2)))
for k,a in enumerate(A):
    for i in (0,1):
        f=f'/dev/shm/door/k/pr_{a}_{i}.png'
        if os.path.exists(f): im=Image.open(f).convert('RGB'); ImageDraw.Draw(im).text((6,4),a,fill=(255,255,0)); S.paste(im,((k%2*2+i)*480,k//2*270))
S.save('/dev/shm/door/k/pr.png')
P
