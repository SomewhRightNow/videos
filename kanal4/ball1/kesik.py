# planlanmamis kesme / flas kare denetimi: kesik.py <video> [20 sn'lik parca no,..]
import sys,re,subprocess; from concurrent.futures import ThreadPoolExecutor; sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); from kurgu import film as cekim
C=cekim(); C=C[0] if isinstance(C,tuple) else C; K=[c['a'] for c in C]; S=C[-1]['b']; V=sys.argv[1]
def r(k):
    a=k*20; e=subprocess.run(['ffmpeg','-v','info','-threads','1','-skip_loop_filter','all','-flags2','fast','-ss',str(a),'-t','20.2','-i',V,'-vf',"scale=320:-2,select='gt(scene,0.16)',showinfo",'-an','-f','null','-'],capture_output=True,text=True).stderr
    return [a+float(x) for x in re.findall(r'pts_time:([\d.]+)',e)]
with ThreadPoolExecutor(4) as ex: T=sorted({round(x,2) for l in ex.map(r,[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(int(S//20)+1)) for x in l})
b=[(t,round(min(abs(t-c) for c in K),2)) for t in T if min(abs(t-c) for c in K)>.06]; print('tepe',len(T),'planli',len(K)-1,'plansiz (an, uzaklik):',b)
