"""Yufflo ses adayları: python3 ses_dene.py 'Ses:tohum:tını' ... (tını = yarım ton, biçim de kayar -> çizgi karakter). Çıktı /dev/shm/swing2/ses/y_<ad>.wav"""
import sys,subprocess as sp; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku
import os; T=os.environ.get('METIN',"Hey, I'm Yufflo! Today, we're at the Burj Khalifa. Let's swing! At what height would YOU close your eyes?"); H=float(os.environ.get('HIZ','16')); EK=os.environ.get('EK','')
for q in A:
    v,s,p=q.split(':'); o=f'/dev/shm/swing2/ses/y_{v}{EK}_{s}'; oku(T,v,o+'_ham.wav',H,seed=int(s)); k=2**(float(p)/12)
    sp.run(['ffmpeg','-v','error','-y','-i',o+'_ham.wav','-af',f'asetrate={int(44100*k)},aresample=48000,atempo={1/k*1.04:.4f},highpass=f=90,loudnorm=I=-15:TP=-1.5',o+'.wav'],check=True); print('OK',v,flush=True)
