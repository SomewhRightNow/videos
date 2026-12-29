# ek_vo.py : 29.12 "acilis ve baslik tamamen merakli, akici, merak hep iceride kalsin" -> yeniden yazilan 4 blok, Zonos WYATT rate 15. python ek_vo.py <blok> tohum,tohum...
import sys,json,os; sys.argv=[sys.argv[0],*sys.argv[1:]]
B={'acilis':[(0,"This is the view from inside a football. One hole left. And somebody out there has to sew it shut."),
 (1,"But a ball like this is sewn from the inside. So their hands are on the wrong side."),
 (2,"And yet they do it. And once it's closed, you will never find the place."),
 (3,"Turn it over as long as you like. No knot. No loose thread. It just doesn't end."),
 (4,"For almost four hundred years, the best anyone could do was cheat. The real answer is still hiding inside the ball.")],
'polo':[(34,"Then, five hundred kilometres from Buenos Aires, in a town called Bell Ville, somebody finally got sick of it."),
 (35,"He wasn't a ball maker. Romano Luis Polo looked after the town's power station. But at the weekend, he was a striker.")],
'nasil':[(43,"The strange thing is, nobody seems to have written down how they did it in 1931. But this is how ball makers do it today. So watch the thread.")],
'mac':[(54,"So the three friends had a ball with no way in. But would it survive a real match? In 1931 they patented it, and called it the Superball. And that May, Polo's own team took it onto the pitch.")],
'tabela':[(0,"There's something wrong with this British road sign. More than twenty-two thousand people signed a petition to fix it. Can you see it?"),   # kisa 1'in acilisi (kullanici 'videoyu merakla ac'): cevap verilmez, izleyici arar
 (1,"Look at the ball. It's made only of hexagons. And a ball made only of hexagons can't exist."),
 (2,"So, did the government fix it?")]}
if __name__=='__main__':
    O='/dev/shm/ball/ek'; os.makedirs(O,exist_ok=True); from vo import say,kontrol; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku; from faster_whisper import WhisperModel; w=WhisperModel('small.en',compute_type='int8',cpu_threads=2)
    for ad in sys.argv[1].split(','):
        ref=say(' '.join(t for _,t in B[ad]))
        for sd in sys.argv[2].split(','):
            f=f'{O}/{ad}_{sd}.wav'
            if os.path.exists(f): continue
            oku(ref,'Wyatt',f,15.,int(sd)); r,rw,h,sm=kontrol(f,ref,w); print('BLOK',ad,sd,round(r,3),'sure',round(h[-1][2],1),[(' '.join(rw[a:b]),' '.join(x[0] for x in h[c:d])) for t,a,b,c,d in sm.get_opcodes() if t!='equal'][:5],flush=True)
