"""Yufflo ses adayları: python3 ses_dene.py 'Ses:tohum:tını' ... (tını = yarım ton, biçim de kayar -> çizgi karakter). Çıktı /dev/shm/swing2/ses/y_<ad>.wav"""
import sys,subprocess as sp; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku
T="Whoa... I'm on a swing at the Burj Khalifa! At what height would YOU close your eyes?"
for q in A:
    v,s,p=q.split(':'); o=f'/dev/shm/swing2/ses/y_{v}'; oku(T,v,o+'_ham.wav',16.,seed=int(s)); k=2**(float(p)/12)
    sp.run(['ffmpeg','-v','error','-y','-i',o+'_ham.wav','-af',f'asetrate={int(44100*k)},aresample=48000,atempo={1/k*1.04:.4f},highpass=f=90,loudnorm=I=-15:TP=-1.5',o+'.wav'],check=True); print('OK',v,flush=True)
