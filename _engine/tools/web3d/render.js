// Ekran kartsiz web 3D -> video. Sahne dosyasi: window.kare = (t, i) => {...}  (t saniye; zaman SADECE t'den gelir), hazir olunca window.hazir=1
// node render.js <sahne.js> <cikti.mp4> <sure_sn> [fps=24] [gen=1280] [yuk=720] [isci=2] | tek kare: <cikti.png> ve <sure_sn>=t
const {chromium}=require('playwright'),cp=require('child_process'),fs=require('fs'),path=require('path'),http=require('http');
const [,,src,out,dur,fps=24,W=1280,H=720,N=2]=process.argv,D='/dev/shm/web3d',id=path.basename(out).replace(/\W/g,'_'),w=`${D}/is_${id}`;
fs.mkdirSync(w,{recursive:true});
cp.execFileSync(`${D}/node_modules/.bin/esbuild`,[path.resolve(src),'--bundle','--format=esm','--log-level=error','--loader:.png=dataurl','--loader:.jpg=dataurl','--loader:.hdr=dataurl','--loader:.frag=text',`--outfile=${w}/s.js`],{env:{...process.env,NODE_PATH:`${D}/node_modules`},stdio:'inherit'});
fs.writeFileSync(`${w}/i.html`,'<!doctype html><meta charset=utf8><body style="margin:0;background:#000;overflow:hidden"><script type=module src="s.js"></script>');
const mime={'.html':'text/html','.js':'text/javascript','.wasm':'application/wasm'},root=path.dirname(path.resolve(src));
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),n=path.normalize(u).replace(/^(\.\.[/\\])+/,'');const f=[path.join(w,n),path.join(root,n)].find(x=>fs.existsSync(x)&&fs.statSync(x).isFile());if(!f){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1',async()=>{
 const url=`http://127.0.0.1:${srv.address().port}/i.html`,one=/\.png$/.test(out),T=one?1:Math.round(dur*fps),n=one?1:Math.min(+N,T),t0=Date.now();
 const isci=async k=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:+W,height:+H}});p.on('pageerror',e=>console.log('HATA',e.message));p.on('console',m=>m.type()==='error'&&console.log('KONSOL',m.text().slice(0,200)));
  await p.goto(url);await p.waitForFunction('window.hazir',null,{timeout:60000});
  for(let i=Math.floor(k*T/n),e=Math.floor((k+1)*T/n);i<e;i++){await p.evaluate(async([t,i])=>{await window.kare(t,i)},[one?+dur:i/fps,i]);await p.screenshot(one?{path:out}:{path:`${w}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:96})}await b.close()};
 await Promise.all([...Array(n).keys()].map(isci));
 if(!one)cp.execFileSync('ffmpeg',['-v','error','-y','-framerate',fps,'-i',`${w}/%05d.jpg`,'-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],{stdio:'inherit'});
 console.log('TAMAM',out,T,'kare',((Date.now()-t0)/T/1000).toFixed(2),'sn/kare');fs.rmSync(w,{recursive:true,force:true});srv.close()});
