// nh106 kure cekimleri (three.js). Cekim adi: globalThis.C (render oncesi esbuild'e satir olarak eklenir). Gunes: 31 Aralik'in gercek konumu.
import * as T from 'three'
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js'
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js'
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js'
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js'
const W=innerWidth,H=innerHeight,R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); R.setSize(W,H); R.toneMapping=T.ACESFilmicToneMapping; R.toneMappingExposure=1.05; document.body.appendChild(R.domElement)
const S=new T.Scene(),cam=new T.PerspectiveCamera(34,W/H,.005,60),rd=Math.PI/180
const P=(la,lo,r=1)=>new T.Vector3(Math.cos(la*rd)*Math.sin(lo*rd),Math.sin(la*rd),Math.cos(la*rd)*Math.cos(lo*rd)).multiplyScalar(r)
const L=u=>new Promise((o,e)=>new T.TextureLoader().load('doku/'+u,t=>{t.anisotropy=8;t.wrapS=T.RepeatWrapping;o(t)},0,e))
const [gun,gece,bulut]=await Promise.all([L('2_no_clouds_4k.jpg'),L('earth_lights_2048.png'),L('fair_clouds_4k.png')]); gun.colorSpace=gece.colorSpace=T.SRGBColorSpace
const U={gun:{value:gun},gece:{value:gece},bl:{value:bulut},s:{value:P(-23,-100)},sh:{value:0},g:{value:0},cz:{value:0}}
const vs=`varying vec3 n,w;void main(){n=normalize(position);w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`
// yer: gunduz/gece dokusu, bulut golgesi, okyanus parlamasi, tarih cizgisinin iki yanina hafif renk
const fs=`varying vec3 n,w;uniform sampler2D gun,gece,bl;uniform vec3 s;uniform float sh,g,cz;const float PI=3.14159265;
void main(){vec3 N=normalize(n);float lo=atan(N.x,N.z);vec2 u=vec2(lo/(2.*PI)+.5,asin(N.y)/PI+.5);vec2 du=vec2(1./4096.,0.);vec3 V=normalize(cameraPosition-w);
vec2 gx=dFdx(u),gy=dFdy(u);gx.x-=floor(gx.x+.5);gy.x-=floor(gy.x+.5);
vec3 d=textureGrad(gun,u,gx,gy).rgb;vec3 ni=textureGrad(gece,u,gx,gy).rgb;float c=textureGrad(bl,u+vec2(sh,0.),gx,gy).a;float cg=textureGrad(bl,u+vec2(sh+.002,.0015),gx,gy).a;
float k=dot(N,s);float tw=smoothstep(-.12,.16,k);float oc=clamp((d.b-d.r)*4.,0.,1.);vec3 hv=normalize(V+s);
vec3 a=pow(d,vec3(1.05))*1.5*(1.-cg*.45);a=a*(.03+1.25*max(k,0.))+oc*pow(max(dot(N,hv),0.),70.)*.28*vec3(1.,.9,.75);
vec3 bc=vec3(1.05)*(.05+1.2*max(k,0.));bc*=mix(vec3(1.,.62,.4),vec3(1.),smoothstep(.0,.35,k));a=mix(a,bc,c*.8);
vec3 y=a*tw+pow(ni,vec3(1.5))*vec3(1.,.74,.42)*3.4*(1.-tw)*(1.-c*.5)+vec3(.006,.012,.026)*(1.-tw)+vec3(.03,.045,.08)*c*(1.-tw);
float f=pow(1.-max(dot(N,V),0.),3.);y+=f*vec3(.25,.5,1.)*(.12+.9*clamp(k+.3,0.,1.));
float dl=lo<0.?lo+2.*PI:lo;float x=dl-PI;float ya=smoothstep(.55,.0,abs(x))*cz;y=mix(y,y*(x<0.?vec3(1.35,1.,.55):vec3(.55,.95,1.5)),ya*.8);y+=exp(-abs(x)*46.)*vec3(1.,.95,.85)*cz*.5;
gl_FragColor=vec4(y,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`
S.add(new T.Mesh(new T.SphereGeometry(1,220,160),new T.ShaderMaterial({uniforms:U,vertexShader:vs,fragmentShader:fs})))
S.add(new T.Mesh(new T.SphereGeometry(1.06,128,96),new T.ShaderMaterial({uniforms:U,vertexShader:vs,transparent:true,side:T.BackSide,blending:T.AdditiveBlending,depthWrite:false,fragmentShader:`varying vec3 n,w;uniform vec3 s;void main(){vec3 V=normalize(cameraPosition-w);vec3 N=normalize(n);float a=pow(clamp(-dot(N,V)*2.6,0.,1.),2.6);gl_FragColor=vec4(vec3(.22,.5,1.)*a*(.1+1.3*clamp(dot(N,s)+.35,0.,1.)),1.);}`})))
{let g=new T.BufferGeometry(),a=[],q=7;const r=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<2600;i++){const z=r()*2-1,f=r()*6.283,h=Math.sqrt(1-z*z);a.push(h*Math.cos(f)*30,z*30,h*Math.sin(f)*30)}g.setAttribute('position',new T.Float32BufferAttribute(a,3));S.add(new T.Points(g,new T.PointsMaterial({color:0xbfd0ff,size:1.6,sizeAttenuation:false,transparent:true,opacity:.75})))}
const gu=new T.DirectionalLight(0xfff1dd,3.4),am=new T.HemisphereLight(0x9ec4ff,0x203048,.9); S.add(gu,am,gu.target)
// yolcu ucagi (kod modeli, markasiz)
function ucak(){const G=new T.Group(),m=new T.MeshPhysicalMaterial({color:0xf4f6f8,roughness:.28,metalness:.1,clearcoat:.6}),k=new T.MeshStandardMaterial({color:0x2d5fa8,roughness:.35}),d=new T.MeshStandardMaterial({color:0x1a1d22,roughness:.4}),gr=new T.MeshStandardMaterial({color:0xc3c9cf,roughness:.35,metalness:.4});
 const pr=[[0,-3.1],[.07,-3.05],[.17,-2.85],[.27,-2.45],[.32,-1.9],[.33,-1],[.33,1.3],[.31,1.9],[.25,2.4],[.16,2.75],[.07,2.95],[0,3]].map(a=>new T.Vector2(...a)); const f=new T.Mesh(new T.LatheGeometry(pr,48),m); f.rotation.x=Math.PI/2; G.add(f)   // burun +z
 const pl=(p,e,mt)=>{const s=new T.Shape(p.map(a=>new T.Vector2(...a))),o=new T.Mesh(new T.ExtrudeGeometry(s,{depth:e,bevelEnabled:true,bevelSize:e*.5,bevelThickness:e*.4,bevelSegments:2}),mt);return o}
 for(const s of[1,-1]){const k1=pl([[0,.75],[2.95*s,-1.05],[3.15*s,-1.35],[2.85*s,-1.33],[1.1*s,-.62],[0,-.62]],.035,gr);k1.rotation.x=Math.PI/2;k1.position.set(.2*s,-.12,.2);k1.rotation.y=-.09*s;G.add(k1)
  const k2=pl([[0,.35],[1.05*s,-.35],[1.05*s,-.6],[0,-.3]],.022,gr);k2.rotation.x=Math.PI/2;k2.position.set(.08*s,.08,-2.5);G.add(k2)
  const mo=new T.Mesh(new T.CylinderGeometry(.17,.13,.72,28),m);mo.rotation.x=Math.PI/2;mo.position.set(1.12*s,-.36,.42);G.add(mo);const ag=new T.Mesh(new T.CylinderGeometry(.145,.145,.02,28),d);ag.rotation.x=Math.PI/2;ag.position.set(1.12*s,-.36,.785);G.add(ag)
  for(let i=0;i<34;i++){const c=new T.Mesh(new T.BoxGeometry(.012,.045,.035),d);c.position.set(.322*s,.075,1.95-i*.115);G.add(c)}
  const kn=new T.Mesh(new T.SphereGeometry(.045,10,8),new T.MeshBasicMaterial({color:s>0?0x33ff66:0xff3322}));kn.position.set(3.2*s,.17,-1.05);G.add(kn)}
 const ku=pl([[-2.05,.2],[-2.72,1.28],[-3.05,1.28],[-2.86,.12]],.03,k);ku.rotation.y=-Math.PI/2;ku.position.x=.015;G.add(ku)
 const cm=new T.Mesh(new T.BoxGeometry(.3,.09,.12),d);cm.position.set(0,.125,2.66);cm.rotation.x=.62;cm.scale.set(.75,.7,.8);G.add(cm);return G}
const A=[35.55,139.78],B=[33.94,-118.41],va=P(...A),vb=P(...B),an=va.angleTo(vb),yol=(u,h=.035)=>{const s=Math.sin(an);return va.clone().multiplyScalar(Math.sin((1-u)*an)/s).add(vb.clone().multiplyScalar(Math.sin(u*an)/s)).multiplyScalar(1+h*Math.sin(Math.PI*u)+.004)}
let uC=.5;{let a=0,b=1;const e=u=>{let p=yol(u);return ((Math.atan2(p.x,p.z)/rd)+360)%360};for(let i=0;i<40;i++){uC=(a+b)/2;e(uC)<180?a=uC:b=uC}}
const uc=ucak(); S.add(uc)
function serit(f,kal,renk,n=160){const c=new T.CatmullRomCurve3([...Array(n)].map((_,i)=>f(i/(n-1)))),g=new T.TubeGeometry(c,n*2,kal,8);const m=new T.Mesh(g,new T.MeshBasicMaterial({color:renk,transparent:true,opacity:.95}));m.oran=x=>g.setDrawRange(0,Math.floor(x*n*2)*48);S.add(m);return m}
const iz=serit(u=>yol(u),.0024,new T.Color(3,1.9,.5))
// tarih cizgisi perdesi: 180. boylam
const per=new T.Mesh((()=>{const g=new T.BufferGeometry(),p=[],v=[],x=[];for(let i=0;i<=120;i++){const la=-78+i*1.3;for(const h of[0,1]){const q=P(la,180,1.001+h*(globalThis.C=='cizgi'?.13:.055));p.push(q.x,q.y,q.z);v.push(i/120,h)}if(i<120){const k=i*2;x.push(k,k+1,k+2,k+1,k+3,k+2)}}g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(v,2));g.setIndex(x);return g})(),new T.ShaderMaterial({transparent:true,side:2,depthWrite:false,blending:T.AdditiveBlending,uniforms:{t:{value:0},o:{value:0}},vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 v;uniform float t,o;void main(){float y=pow(1.-v.y,1.8);float s=.25+1.1*pow(.5+.5*sin(v.x*2600.+sin(v.x*600.+t*2.)*2.+t*2.),3.);float p=.8+.2*sin(v.x*60.-t*5.);gl_FragColor=vec4(mix(vec3(1.,.82,.5),vec3(.6,.85,1.),v.y)*(y*s*p*.9+smoothstep(.06,.0,v.y)*2.4)*o,1.);}`})); S.add(per)
function yaz(s,renk,b=1){const c=document.createElement('canvas');c.width=1024;c.height=420;const x=c.getContext('2d');x.textAlign='center';x.fillStyle=renk;s.forEach((q,i)=>{x.font=`700 ${i?250:150}px BS`;x.shadowColor='#000';x.shadowBlur=24;x.fillText(q,512,i?390:140)});const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const m=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false}));m.scale.set(.3*b,.123*b,1);S.add(m);return m}
await new FontFace('BS','url(doku/bs.ttf)').load().then(f=>document.fonts.add(f))
const dun=yaz(['JANUARY 1','2027'],'#ffc83c'),bug=yaz(['DECEMBER 31','2026'],'#8fd0ff')
const sA=yaz(['SAMOA','JAN 1'],'#ffc83c',.6),sB=yaz(['AMERICAN SAMOA','DEC 31'],'#8fd0ff',.6)
const nok=(la,lo,r=.012)=>{const m=new T.Mesh(new T.SphereGeometry(r,20,16),new T.MeshBasicMaterial({color:new T.Color(4,2.6,.8)}));m.position.copy(P(la,lo,1.004));S.add(m);return m},nA=nok(...A,.008),nB=nok(...B,.008),nS=nok(-13.83,-172,.0055),nT=nok(-14.33,-170.71,.0055)
// ayni gece ayni isi yapan ucuslar (kaynaklardaki yolcu rotalari)
const HV={TPE:[25.1,121.2],SFO:[37.6,-122.4],HKG:[22.3,113.9],LAX:[33.9,-118.4],CAN:[23.4,113.3],YVR:[49.2,-123.2],TFU:[30.3,104.4],GUM:[13.5,144.8],HNL:[21.3,-157.9],AKL:[-37,174.8],RAR:[-21.2,-159.8],NOU:[-22,166.2],PPT:[-17.6,-149.6],APW:[-13.8,-172],HND:A,PVG:[31.1,121.8],ANC:[61.2,-150]},RT='TPE-SFO HKG-LAX CAN-YVR HKG-SFO TFU-YVR HKG-YVR GUM-HNL AKL-RAR NOU-PPT APW-HNL PVG-LAX PVG-ANC'.split(' ')
const ARC=RT.map((r,i)=>{const [a,b]=r.split('-').map(k=>P(...HV[k])),w=a.angleTo(b),s=Math.sin(w);const f=u=>a.clone().multiplyScalar(Math.sin((1-u)*w)/s).add(b.clone().multiplyScalar(Math.sin(u*w)/s)).multiplyScalar(1.004+.12*w*Math.sin(Math.PI*u)*.5);const m=serit(f,.0022,new T.Color(...(i%2?[1,2,3.2]:[3,1.9,.5])),90);const h=new T.Mesh(new T.SphereGeometry(.009,12,10),new T.MeshBasicMaterial({color:new T.Color(5,4.4,3.4)}));S.add(h);m.uc=h;m.f=f;return m})
const e=x=>{x=Math.min(1,Math.max(0,x));return x*x*x*(x*(6*x-15)+10)},gns=t=>P(-23.1,-15*(t-12))
function koyU(u,olc,yat=0){const p=yol(u),q=yol(u+.004),yk=p.clone().normalize(),il=q.sub(p).normalize(),sg=new T.Vector3().crossVectors(yk,il).normalize(),y2=new T.Vector3().crossVectors(il,sg);uc.position.copy(p);uc.setRotationFromMatrix(new T.Matrix4().makeBasis(sg,y2,il));uc.rotateZ(yat);uc.scale.setScalar(olc);return{p,yk,il,sg}}
const cmp=new EffectComposer(R,new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4}));cmp.addPass(new RenderPass(S,cam));const blm=new UnrealBloomPass(new T.Vector2(W,H),.42,.5,.82);cmp.addPass(blm);cmp.addPass(new OutputPass())
const SR=globalThis.SURE
window.kare=t=>{const v=t/SR,c=globalThis.C;U.sh.value=t*.0006;per.material.uniforms.t.value=t;[dun,bug,per,sA,sB,nS,nT].forEach(m=>m.visible=false);U.cz.value=0;ARC.forEach(m=>{m.visible=m.uc.visible=false});iz.visible=uc.visible=nA.visible=nB.visible=true
 cam.up.set(0,1,0);const el=.0012*Math.sin(t*5.1)+.0008*Math.sin(t*8.7)
 if(c=='rota'){                                   // Tokyo gecesinden Los Angeles'a: kamera ucagi izler
  const u=.03+.93*e(v),o=koyU(u,.021);U.s.value.copy(gns(16.1+9.3*u));iz.oran(u);const la=36+6*Math.sin(Math.PI*u),k=yol(u,0).normalize();cam.position.copy(k.multiplyScalar(3.5-.5*Math.sin(Math.PI*u))).add(new T.Vector3(0,-.9,0));cam.lookAt(o.p.clone().multiplyScalar(.9).add(new T.Vector3(0,-.16,0)))}
 if(c=='cok'){                                    // ayni gece ayni isi yapan ucuslar
  iz.visible=uc.visible=nA.visible=nB.visible=false;U.s.value.copy(gns(20.5));ARC.forEach((m,i)=>{const q=e((v*1.7-i*.045));m.visible=m.uc.visible=q>0;m.oran(q);m.uc.position.copy(m.f(Math.min(1,q)))});cam.position.copy(P(16,172+18*v,6.1-.5*v));cam.lookAt(0,.02,0)}
 if(c=='samoa'){iz.visible=uc.visible=nA.visible=nB.visible=false;U.s.value.copy(gns(19.6));per.visible=false;U.s.value.copy(gns(21.6));cam.position.copy(P(-27+4*v,-173+2*v,2.35-.45*e(v)));cam.lookAt(P(-13.4,-171.3,1));sA.visible=sB.visible=nS.visible=nT.visible=true;const b1=e((t-.15)/.3),b2=e((t-.6)/.3);sA.position.copy(P(-8.6,-177,1.03));sB.position.copy(P(-8.6,-168.2,1.03));sA.material.opacity=b1;sB.material.opacity=b2}
 if(c=='cizgi'){                                  // cizgi beliriyor: iki yan iki ayri gun
  const a=e(v*2.6);U.s.value.copy(gns(20.3));U.cz.value=a;per.visible=true;per.material.uniforms.o.value=a;iz.oran(.1+.24*v);koyU(.1+.24*v,.026);nB.visible=false;cam.position.copy(P(16+5*v,176+4*v,3.75-.4*v));cam.lookAt(P(24,180,.75));
  dun.visible=bug.visible=true;const b1=e((t-globalThis.T1)/.3),b2=e((t-globalThis.T2)/.3);dun.position.copy(P(20,169.8,1.12));bug.position.copy(P(20,190.6,1.12));dun.material.opacity=b1;bug.material.opacity=b2;dun.scale.set(.42*(1.25-.25*b1),.172*(1.25-.25*b1),1);bug.scale.set(.42*(1.25-.25*b2),.172*(1.25-.25*b2),1)}
 if(c=='ufuk'){                                   // ufka dogru ucus: gorunmeyen cizgi ortaya cikiyor
  const u=uC-.10+.045*v,o=koyU(u,.0125,.08*Math.sin(t*1.1)),a=e((t-1.75)/.7);U.s.value.copy(gns(20.6));U.cz.value=a;per.visible=true;per.material.uniforms.o.value=a;iz.visible=nA.visible=nB.visible=false;cam.up.copy(o.yk);cam.position.copy(o.p).addScaledVector(o.il,-.21).addScaledVector(o.yk,.062-.012*v).addScaledVector(o.sg,-.055+.05*v);cam.lookAt(o.p.clone().addScaledVector(o.il,.16).addScaledVector(o.yk,-.022))}
 if(c=='kalkis'){                                 // Tokyo gecesinden tirmanis: altta sehir isiklari
  const u=.004+.022*v,o=koyU(u,.0125,-.12+.1*v);U.s.value.copy(gns(16.1));iz.visible=nA.visible=nB.visible=false;am.intensity=1.5;cam.up.copy(o.yk);cam.position.copy(o.p).addScaledVector(o.il,-.15+.02*v).addScaledVector(o.yk,.115-.02*v).addScaledVector(o.sg,-.05+.05*v);cam.lookAt(o.p.clone().addScaledVector(o.il,.03).addScaledVector(o.yk,-.008))}
 if(c=='gecis'){                                  // ucagin arkasindan perdeye: kameranin giremeyecegi yer
  const u=uC-.03+.05*v,o=koyU(u,.0125,.1*Math.sin(t*1.3));U.s.value.copy(gns(20.6));U.cz.value=1;per.visible=true;per.material.uniforms.o.value=1;iz.visible=nA.visible=nB.visible=false;cam.up.copy(o.yk);cam.position.copy(o.p).addScaledVector(o.il,-.16+.03*v).addScaledVector(o.yk,.045+.012*v).addScaledVector(o.sg,.085-.06*v);cam.lookAt(o.p.clone().addScaledVector(o.il,.05).addScaledVector(o.yk,-.004))}
 cam.rotateX(el);cam.rotateY(el*.7);gu.position.copy(U.s.value).multiplyScalar(10);cmp.render()}
window.hazir=1
