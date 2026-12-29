# her cekimden 3 kare, sayfa basina 4 cekim: kontrol.py <video> <sayfa>  -> /dev/shm/ball/k/s<sayfa>.jpg (kare 853x480)
import sys,io,subprocess; from concurrent.futures import ThreadPoolExecutor; from PIL import Image,ImageDraw; sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); from kurgu import film as cekim
C=cekim(); C=C[0] if isinstance(C,tuple) else C; V=sys.argv[1]
for s in map(int,sys.argv[2].split(',')):
    L=[(c,q) for c in C[s*5:s*5+5] for q in (.12,.5,.9)]
    if not L: break
    def g(x): c,q=x; t=c['a']+(c['b']-c['a'])*q; im=Image.open(io.BytesIO(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',V,'-frames:v','1','-vf','scale=853:480','-f','image2pipe','-c:v','mjpeg','-q:v','3','-'],capture_output=True).stdout)); ImageDraw.Draw(im).text((6,4),f"{c.get('ad','?')} {t:.1f}",fill=(255,255,0)); return im
    with ThreadPoolExecutor(3) as ex: I=list(ex.map(g,L))
    o=Image.new('RGB',(853*3,480*-(-len(I)//3)))
    for i,im in enumerate(I): o.paste(im,(i%3*853,i//3*480))
    o.save(f'/dev/shm/ball/k/s{s}.jpg',quality=86)
