// eski seyir defteri: mum isiginda sayfa, murekkep yazi ilerler. d1: gunler tek tek yazilir, d2: WEDNESDAY / THURSDAY, d3: sayfada tarama (eksik gun yok)
import * as T from 'three'
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js'
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js'
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js'
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js'
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js'
const W=innerWidth,H=innerHeight,C=globalThis.C,SR=globalThis.SURE,A1=globalThis.T1,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;document.body.appendChild(R.domElement)
const S=new T.Scene(),cam=new T.PerspectiveCamera(32,W/H,.05,60);S.background=new T.Color(0x030201)
await new FontFace('EL','url(doku/el.ttf)').load().then(f=>document.fonts.add(f))
const L=(u,c)=>new Promise((o,e)=>new T.TextureLoader().load('doku/'+u,t=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;if(c)t.colorSpace=T.SRGBColorSpace;o(t)},0,e))
const [ah,an,ar]=await Promise.all([L('ahsap_diff.jpg',1),L('ahsap_nor.jpg'),L('ahsap_rough.jpg')]);[ah,an,ar].forEach(t=>t.repeat.set(3,3))
let q=5;const r=()=>(q=(q*16807)%2147483647)/2147483647
const ms=new T.Mesh(new T.PlaneGeometry(30,30),new T.MeshStandardMaterial({map:ah,normalMap:an,roughnessMap:ar,color:0x8a6a4c}));ms.rotation.x=-Math.PI/2;ms.receiveShadow=true;S.add(ms)
// parsomen dokusu
const PW=1536,PH=2048,kag=document.createElement('canvas');kag.width=PW;kag.height=PH;{const x=kag.getContext('2d');x.fillStyle='#d9c08e';x.fillRect(0,0,PW,PH);for(let i=0;i<420;i++){const a=r()*PW,b=r()*PH,c=30+r()*230,g=x.createRadialGradient(a,b,0,a,b,c),k=r()>.45?'96,60,22':'250,232,190';g.addColorStop(0,`rgba(${k},${r()*.09})`);g.addColorStop(1,`rgba(${k},0)`);x.fillStyle=g;x.fillRect(a-c,b-c,2*c,2*c)}for(let i=0;i<5200;i++){x.strokeStyle=`rgba(${r()>.5?'80,50,20':'255,240,205'},${r()*.11})`;x.lineWidth=.6+r();const a=r()*PW,b=r()*PH;x.beginPath();x.moveTo(a,b);x.lineTo(a+(r()-.5)*70,b+(r()-.5)*12);x.stroke()}for(let i=0;i<90;i++){x.fillStyle=`rgba(70,40,14,${r()*.28})`;x.beginPath();x.arc(r()*PW,r()*PH,1+r()*5,0,7);x.fill()}for(const [a,b,c,d] of[[0,0,120,0],[PW,0,-120,0],[0,0,0,120],[0,PH,0,-120]]){const g=x.createLinearGradient(a,b,a+c,b+d);g.addColorStop(0,'rgba(70,38,12,.6)');g.addColorStop(1,'rgba(70,38,12,0)');x.fillStyle=g;x.fillRect(0,0,PW,PH)}}
const GN=['Friday','Saturday','Sunday','Monday','Tuesday','Wednesday'];
function sayfa(sol){const c=document.createElement('canvas');c.width=PW;c.height=PH;const x=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
 // satirlar: [metin,y,boy,baslangic,sure]
 const Z=sol?[['Monday',0],['Tuesday',1],['Wednesday',2],['Thursday',3],['Friday',4],['Saturday',5],['Sunday',6]].map(([a,i])=>[a,250+i*262,170,-9,1]):C=='d2'?[['Monday',330,200,-9,1],['Tuesday',650,200,-9,1],['Wednesday',1010,265,-9,1]]:GN.map((a,i)=>[a,270+i*300,190,C=='d1'&&i>2?.25+(i-3)*.95:-9,.8]);
 return {t,ciz(z){x.drawImage(kag,0,0);for(const [a,y,b,t0,su] of Z){const k=Math.min(1,Math.max(0,(z-t0)/su));if(k<=0)continue;x.save();x.beginPath();const w0=PW*.82;x.rect(0,y-b*1.4,PW*.13+w0*k*(a.length/9.2),b*2.4);x.clip();x.font=`${b}px EL`;x.fillStyle='rgba(38,20,8,.93)';x.fillText(a,PW*.13,y);x.fillStyle='rgba(38,20,8,.35)';x.fillText(a,PW*.13+1.5,y+1.5);x.restore()}
  if(C=='d2'&&!sol){const k=Math.min(1,Math.max(0,(z-A1)/.55));x.strokeStyle='rgba(120,16,8,.9)';x.lineWidth=13;x.lineCap='round';x.beginPath();for(let i=0;i<=60*k;i++){const f=-2.4+i/60*6.9,X=PW*.45+PW*.40*Math.cos(f)*(1+.02*Math.sin(f*3)),Y=950+190*Math.sin(f);i?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke()}
  t.needsUpdate=true}}}
const g0=(s)=>{const g=new T.PlaneGeometry(3,4,60,2),p=g.attributes.position;for(let i=0;i<p.count;i++){const u=(p.getX(i)+1.5)/3,k=s>0?u:1-u;p.setZ(i,.30*Math.pow(Math.sin(Math.PI*Math.min(1,k*.92+.03)),.7)*(1-.55*k)+.12*(1-k)*0+.06)}g.computeVertexNormals();return g}
const P=[sayfa(1),sayfa(0)],kn=new T.CanvasTexture(kag);[-1,1].forEach((s,i)=>{const m=new T.Mesh(g0(s),new T.MeshStandardMaterial({map:P[i].t,roughness:.86,bumpMap:kn,bumpScale:1.2,side:2}));m.rotation.x=-Math.PI/2;m.position.set(s*1.5,.12,0);m.castShadow=m.receiveShadow=true;S.add(m);for(let k=1;k<7;k++){const y=new T.Mesh(g0(s),new T.MeshStandardMaterial({color:0xcdb27e,roughness:.95,side:2}));y.rotation.x=-Math.PI/2;y.scale.set(1+.004*k,1+.003*k,1);y.position.set(s*(1.5+.012*k),.12-k*.02,0);S.add(y)}})
const kp=new T.Mesh(new T.BoxGeometry(6.35,.06,4.25),new T.MeshStandardMaterial({color:0x3a1d0e,roughness:.7,normalMap:an}));kp.position.y=.0;kp.castShadow=true;S.add(kp)
// mum (kadraj disi), titrek isik
const mu=new T.SpotLight(0xffa550,150,30,.95,.6,1.8);mu.position.set(-3.6,3.6,-2.6);mu.target.position.set(.6,0,.3);mu.castShadow=true;mu.shadow.mapSize.set(2048,2048);mu.shadow.radius=8;mu.shadow.bias=-.001;const ay=new T.DirectionalLight(0x4a6ea8,.45);ay.position.set(6,5,5);S.add(mu,mu.target,ay)
const tz=(()=>{const g=new T.BufferGeometry(),a=[];for(let i=0;i<220;i++)a.push((r()-.5)*7,.3+r()*3,(r()-.5)*6);g.setAttribute('position',new T.Float32BufferAttribute(a,3));const p=new T.Points(g,new T.PointsMaterial({color:0xffc890,size:.012,transparent:true,opacity:.7}));S.add(p);return p})()
const cmp=new EffectComposer(R,new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:2}));cmp.addPass(new RenderPass(S,cam));const bk=new BokehPass(S,cam,{focus:4,aperture:.006,maxblur:.011});cmp.addPass(bk);cmp.addPass(new UnrealBloomPass(new T.Vector2(W,H),.25,.6,.85));cmp.addPass(new OutputPass())
const e=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)}
window.kare=t=>{const v=t/SR;P.forEach(p=>p.ciz(t));mu.intensity=150*(1+.07*Math.sin(t*11)+.05*Math.sin(t*17.3)+.04*Math.sin(t*29));mu.position.x=-3.6+.05*Math.sin(t*9);tz.position.set(.12*t,.05*Math.sin(t),.05*t);let p,h
 if(C=='d1'){p=[3.3-.7*v,2.5-.25*v,3.9-.35*v];h=[1.35,.15,.75+.35*v]}
 if(C=='d2'){p=[.6+.5*v,3.0-.5*e(v),3.2-.5*e(v)];h=[1.4,.15,.02]}
 if(C=='d3'){p=[-2.5+1.1*v,1.75-.25*v,1.2+1.5*v];h=[-1.95+.35*v,.2,-1.0+1.75*v]}
 cam.position.set(p[0]+.006*Math.sin(t*4.7),p[1]+.006*Math.sin(t*6.1),p[2]);cam.lookAt(...h);bk.uniforms.focus.value=cam.position.distanceTo(new T.Vector3(...h));cmp.render()}
window.hazir=1
