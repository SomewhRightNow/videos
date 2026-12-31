// nh106 yaprakli havaalani tablosu (split-flap). C: t1 kalkis, t2 inis, t3 gun geri donuyor, t4 dongu sonu
import * as T from 'three'
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js'
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js'
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js'
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js'
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
const W=innerWidth,H=innerHeight,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;document.body.appendChild(R.domElement)
const S=new T.Scene(),cam=new T.PerspectiveCamera(36,W/H,.1,80),C=globalThis.C,SR=globalThis.SURE;S.background=new T.Color(0x05070a);S.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.2
await new FontFace('BS','url(doku/bs.ttf)').load().then(f=>document.fonts.add(f))
const AB=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:',cw=1,ch=1.62,on={};let q=11;const r=()=>(q=(q*16807)%2147483647)/2147483647
// yipranmis plastik: ince cizik + toz
const pur=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#8a8a8a';x.fillRect(0,0,512,512);for(let i=0;i<900;i++){x.strokeStyle=`rgba(${r()>.5?255:0},${r()>.5?255:0},${r()>.5?255:0},${r()*.16})`;x.lineWidth=r()*1.4;x.beginPath();const a=r()*512,b=r()*512;x.moveTo(a,b);x.lineTo(a+(r()-.5)*90,b+(r()-.5)*26);x.stroke()}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;return t})()
function mal(k,renk){const id=k+renk;if(on[id])return on[id];const c=document.createElement('canvas');c.width=256;c.height=416;const x=c.getContext('2d');const g=x.createLinearGradient(0,0,0,416);g.addColorStop(0,'#24272c');g.addColorStop(.495,'#14161a');g.addColorStop(.505,'#22252a');g.addColorStop(1,'#15171b');x.fillStyle=g;x.fillRect(0,0,256,416);x.fillStyle=renk;x.font='700 372px BS';x.textAlign='center';x.textBaseline='alphabetic';x.fillText(k,128,342);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return on[id]=new T.MeshPhysicalMaterial({map:t,roughness:.55,roughnessMap:pur,bumpMap:pur,bumpScale:.4,clearcoat:.12,side:2})}
const yg=ust=>{const g=new T.PlaneGeometry(cw*.94,ch/2-.012),u=g.attributes.uv;for(let i=0;i<4;i++)u.setY(i,u.getY(i)*.5+(ust?.5:0));g.translate(0,ust?ch/4+.006:-ch/4-.006,0);return g},gU=yg(1),gA=yg(0),gAt=(()=>{const g=yg(0),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<4;i++){p.setY(i,-p.getY(i))}return g})()
const met=new T.MeshPhysicalMaterial({color:0x3a3f46,roughness:.42,metalness:.85,roughnessMap:pur}),kara=new T.MeshStandardMaterial({color:0x08090b,roughness:.8}),H_=[]
function hucre(x,y,son,te,renk,bas,ofs){const G=new T.Group();G.position.set(x,y,0);S.add(G);const b=new T.Mesh(new T.BoxGeometry(cw,ch+.1,.2),kara);b.position.z=-.16;b.receiveShadow=true;G.add(b);const m=[gU,gA,gU,gAt].map((g,i)=>{const z=new T.Mesh(g,mal(' ',renk));z.castShadow=i>1;z.receiveShadow=true;G.add(z);return z});m[0].position.z=m[1].position.z=0;
 for(const s of[-1,1]){const p=new T.Mesh(new T.CylinderGeometry(.03,.03,.05,12),met);p.rotation.z=Math.PI/2;p.position.set(s*cw*.485,0,.03);G.add(p)}
 const hz=13,n=Math.max(1,Math.ceil((te-ofs)*hz)),D=[];for(let i=0;i<n;i++)D.push(AB[1+Math.floor(r()*36)]);if(bas!=null)D[0]=bas;D.push(son);H_.push(t=>{const f=Math.min(n,Math.max(0,(t-ofs)*hz)),i=Math.min(n-1,Math.floor(f)),k=f>=n?1:f-i,a=D[i],z=D[i+1];const an=Math.PI*Math.pow(k,1.6);m[0].material=mal(k>0?z:a,renk);m[1].material=mal(k>=1?z:a,renk);m[2].visible=k>0&&k<1&&an<Math.PI/2;m[3].visible=k>0&&k<1&&an>=Math.PI/2;m[2].material=mal(a,renk);m[3].material=mal(z,renk);m[2].rotation.x=an;m[3].rotation.x=an;m[2].position.z=m[3].position.z=.012})}
function satir(tx,y,te,renk,bas,ofs=-.3,ara=.09){const x0=-(tx.length-1)/2*1.06;[...tx].forEach((k,i)=>hucre(x0+i*1.06,y,k,te+i*ara,renk,bas&&bas[i],ofs+(bas?i*ara:0)))}
function etiket(s,y,renk){const c=document.createElement('canvas');c.width=1400;c.height=180;const x=c.getContext('2d');x.fillStyle=renk;x.font='700 150px BS';x.textBaseline='middle';x.fillText(s,20,96);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const m=new T.Mesh(new T.PlaneGeometry(6.4,.823),new T.MeshBasicMaterial({map:t,transparent:true}));m.position.set(-3.18+3.2,y,.02);S.add(m)}
let XO=0
function hz2(x,y,sg,renk){const G=new T.Group();G.position.set(x,y,0);S.add(G);const b=new T.Mesh(new T.BoxGeometry(cw,ch+.1,.2),kara);b.position.z=-.16;b.receiveShadow=true;G.add(b);const m=[gU,gA,gU,gAt].map((g,i)=>{const z=new T.Mesh(g,mal(' ',renk));z.castShadow=i>1;z.receiveShadow=true;G.add(z);return z});for(const s of[-1,1]){const p=new T.Mesh(new T.CylinderGeometry(.03,.03,.05,12),met);p.rotation.z=Math.PI/2;p.position.set(s*cw*.485,0,.03);G.add(p)}
 const hz=13,L=[];let on_=' ';for(const [ofs,te,son] of sg){const n=son==on_?0:Math.max(1,Math.round((te-ofs)*hz)),D=[on_];for(let i=1;i<n;i++)D.push(AB[1+Math.floor(r()*36)]);D.push(son);L.push([ofs,n,D]);on_=son}
 H_.push(t=>{let g=L[0];for(const l of L)if(t>=l[0])g=l;const [ofs,n,D]=g,f=Math.min(n,Math.max(0,(t-ofs)*hz)),i=Math.max(0,Math.min(n-1,Math.floor(f))),k=n==0||f>=n?1:f-i,a=D[n?i:0],z=D[n?i+1:0],an=Math.PI*Math.pow(k,1.6);m[0].material=mal(k>0?z:a,renk);m[1].material=mal(k>=1?z:a,renk);m[2].visible=k>0&&k<1&&an<Math.PI/2;m[3].visible=k>0&&k<1&&an>=Math.PI/2;m[2].material=mal(a,renk);m[3].material=mal(z,renk);m[2].rotation.x=an;m[3].rotation.x=an;m[2].position.z=m[3].position.z=.012})}
// Z: [[baslangic, sure, metin],...]
function sat(y,Z,renk){const n=Z[0][2].length,x0=XO-(n-1)/2*1.06;for(let i=0;i<n;i++)hz2(x0+i*1.06,y,Z.map(z=>[z[0]+i*.05,z[0]+z[1]+i*.08,z[2][i]]),renk)}
const SA='#ffc83c',BE='#f4f1e8',Y=[.95,-.89],A1=globalThis.T1,A2=globalThis.T2;let GN=3.8
const et=(s,y)=>{etiket(s,y,'#8fa0b4');S.children[S.children.length-1].position.x+=XO}
if(C=='t1'){et('TOKYO',2.35);sat(Y[0],[[-1,.2,'      '],[.1,.7,'DEC 31'],[A1,.7,'JAN 01']],SA);sat(Y[1],[[-1,.2,'2026'],[A1,.7,'2027']],SA)}
if(C=='t2'){GN=7.4;XO=-3.7;et('TOOK OFF',2.35);sat(Y[0],[[-9,.2,'JAN 01']],SA);sat(Y[1],[[-9,.2,'2027']],SA);XO=3.7;et('LANDED',2.35);sat(Y[0],[[-9,.2,'      '],[.1,.8,'DEC 31']],BE);sat(Y[1],[[-9,.2,'    '],[A1,.8,'2026']],BE)}
if(C=='t3'){et('TODAY IS',2.35);sat(Y[0],[[-9,.2,'JAN 01'],[A1,.5,'DEC 31']],BE);sat(Y[1],[[-9,.2,'2027'],[A1+.05,.5,'2026']],BE)}
if(C=='t5'){et('SAMOA',2.35);sat(Y[0],[[-9,.2,'THU 29'],[A1,.35,'FRI 30'],[A1+.42,.45,'SAT 31']],SA);sat(Y[1],[[-9,.2,'DEC']],BE)}
if(C=='t6'){GN=4.6;et('LOCAL TIME',2.35);sat(Y[0],[[-9,.2,'12:50 AM'],[A1,.7,'10:50 AM']],SA);sat(Y[1],[[-9,.2,'JAN 01']],BE)}
if(C=='t7'){GN=7.4;XO=-3.7;et('TAKES OFF',2.35);sat(Y[0],[[-9,.2,'      '],[.1,.6,'DEC 31']],BE);sat(Y[1],[[-9,.2,'11 PM']],BE);XO=3.7;et('LANDS',2.35);sat(Y[0],[[-9,.2,'      '],[A1,.8,'JAN 02']],SA);sat(Y[1],[[-9,.2,'    '],[A1+.1,.8,'2027']],SA)}
XO=0
const cr=new T.Mesh(new T.BoxGeometry(60,60,.3),new T.MeshStandardMaterial({color:0x23272e,roughness:.9,metalness:.15,bumpMap:pur,bumpScale:.6}));cr.position.z=-.36;cr.receiveShadow=true;S.add(cr)
for(const y of [3.1,-1.98]){const b=new T.Mesh(new T.BoxGeometry(GN*2,.1,.3),met);b.position.set(0,y,-.05);b.castShadow=true;S.add(b)}
for(const s of[-1,1])for(const y of[2.7,-1.6]){const v=new T.Mesh(new T.CylinderGeometry(.09,.09,.06,20),met);v.rotation.x=Math.PI/2;v.position.set(s*(GN-.25),y,-.19);S.add(v)}
const sp=new T.SpotLight(0xffe2b8,560,50,.62,.7);sp.position.set(-6,9,13);sp.target.position.set(0,0,0);sp.castShadow=true;sp.shadow.mapSize.set(2048,2048);sp.shadow.radius=5;sp.shadow.bias=-.0006;const ke=new T.PointLight(0x5fa0ff,170,40);ke.position.set(13,-7,9);const u2=new T.PointLight(0xffb45a,120,40);u2.position.set(-13,-3,8);S.add(sp,sp.target,ke,u2)
// tozlar
const tz=(()=>{const g=new T.BufferGeometry(),a=[];for(let i=0;i<150;i++)a.push((r()-.5)*11,(r()-.5)*15,1+r()*7);g.setAttribute('position',new T.Float32BufferAttribute(a,3));const p=new T.Points(g,new T.PointsMaterial({color:0xffe6c0,size:.035,transparent:true,opacity:.5}));S.add(p);return p})()
const cmp=new EffectComposer(R,new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:2}));cmp.addPass(new RenderPass(S,cam));const bk=new BokehPass(S,cam,{focus:12,aperture:.0011,maxblur:.006});cmp.addPass(bk);cmp.addPass(new UnrealBloomPass(new T.Vector2(W,H),.22,.6,.8));cmp.addPass(new OutputPass())
const e=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)}
window.kare=t=>{const v=t/SR;H_.forEach(f=>f(t));tz.position.set(t*.12,-t*.09,0);let p,h
 const D=GN>7?15.2:GN>4?11.6:10.6;p=[(C=='t1'||C=='t6'?-1:1)*(2.6-3.2*v),-.8+1.3*v,D+1.0-1.5*e(v)];h=[(C=='t1'?-.4:.3)*(1-v),.18,0]
 cam.position.set(p[0]+.03*Math.sin(t*4.7),p[1]+.03*Math.sin(t*6.1),p[2]);cam.lookAt(...h);bk.uniforms.focus.value=cam.position.length();cmp.render()}
window.hazir=1
