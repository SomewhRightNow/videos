# ac_vo.py : yeni acilisin sesi (31.12 kisaltma) tek nefeste; Wyatt, hiz 15; whisper denetimi vo.py'deki gibi
import sys,os,json; sys.argv=['x','birlestir']; exec(open('/home/user/Filmler/kanal4/taiga1/vo.py').read().split("if __name__=='__main__'")[0]); sys.path.insert(0,'/home/user/Filmler/_engine/voice')
A=["That isn't a person. It's a scarecrow, in a red shirt. And it's not there for the birds.",
"A few weeks ago, a wolf came right up to this door. So the woman inside fired a gun, and then she put that out there, so the wolf would think she wasn't alone.",
"She is.",
"She's eighty-one. That light is hers. There's no road to it, and the nearest village is about a hundred and fifty miles away.",
"But she isn't lost. She's seen our world. People have begged her to come and live in it. She went, she had a look, and then she came back to this.",
"So what's out there? It starts with a pilot, looking down at something that shouldn't exist."]
if __name__=='__main__':
    from zonos import oku; from faster_whisper import WhisperModel; w=WhisperModel('small.en',compute_type='int8',cpu_threads=2); ref=' '.join(A)
    for sd in (7,21,33):
        f=f'/dev/shm/taiga/vo_ac/a{sd}.wav'; os.path.exists(f) or oku(ref,'Wyatt',f,15.,sd); r,rw,h,sm=kontrol(f,ref,w); json.dump(dict(r=r,h=h),open(f[:-3]+'json','w')); print(sd,round(r,3),'sure',round(h[-1][2]-h[0][1],1),[(' '.join(rw[a:b]),' '.join(x[0] for x in h[c:d])) for t,a,b,c,d in sm.get_opcodes() if t!='equal'][:6],flush=True)
