import sys,numpy as np,librosa,onnxruntime as ort
s=ort.InferenceSession('/dev/shm/vox/mos/sig_bak_ovr.onnx'); p8=ort.InferenceSession('/dev/shm/vox/mos/model_v8.onnx')
def mel(a): 
    m=librosa.feature.melspectrogram(y=a,sr=16000,n_fft=321,hop_length=160,n_mels=120); return ((librosa.power_to_db(m,ref=np.max)+40)/40).T
for f in sys.argv[1:]:
    y,_=librosa.load(f,sr=16000); y=y/abs(y).max()*.7; N=int(9.01*16000)
    while len(y)<N: y=np.append(y,y)
    R=[];Q=[]
    for i in range(0,max(1,len(y)-N+1),16000):
        x=y[i:i+N].astype('float32'); r=s.run(None,{'input_1':x[None]})[0][0]; R.append(r); Q.append(p8.run(None,{'input_1':mel(x[:-160]).astype('float32')[None]})[0][0][0])
    r=np.mean(R,0); print(f.split('/')[-1],'SIG %.2f BAK %.2f OVR %.2f P808 %.2f'%(*r,np.mean(Q)))
