import * as T from 'three'; import {SplatMesh,SparkRenderer} from '@sparkjsdev/spark'
const r=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true}); r.setSize(innerWidth,innerHeight); document.body.appendChild(r.domElement); const s=new T.Scene(); s.background=new T.Color(0x0a0f14); const c=new T.PerspectiveCamera(45,innerWidth/innerHeight,.1,100); const k=new SparkRenderer({renderer:r}); s.add(k)
const m=new SplatMesh({url:'/tarama.spz'}); m.quaternion.set(1,0,0,0); s.add(m); await m.initialized; window.n=m.packedSplats?.numSplats
window.kare=async t=>{c.position.set(Math.sin(t)*3,.5,Math.cos(t)*3); c.lookAt(0,0,0); for(let i=0;i<4;i++){r.render(s,c); await new Promise(q=>setTimeout(q,60))}}; window.hazir=1
