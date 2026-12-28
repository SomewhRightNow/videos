// Paper Shaders: hareketli isik huzmesi / duman arka plani (Apache-2.0)
import {ShaderMount,godRaysFragmentShader,getShaderColorFromString as c,defaultObjectSizing} from '@paper-design/shaders'
const d=document.createElement('div'); d.style.cssText='width:100vw;height:100vh'; document.body.appendChild(d)
const m=new ShaderMount(d,godRaysFragmentShader,{u_colorBack:c('#05080c'),u_colors:[c('#ffb35c'),c('#ff7a2f'),c('#7fb2ff')],u_colorsCount:3,u_colorBloom:c('#ffdcae'),u_bloom:.4,u_intensity:.75,u_density:.32,u_spotty:.3,u_midSize:.2,u_midIntensity:.5,u_noiseTexture:undefined,u_fit:0,u_scale:1,u_rotation:0,u_originX:.5,u_originY:.5,u_offsetX:0,u_offsetY:-.55,u_worldWidth:0,u_worldHeight:0},{preserveDrawingBuffer:true},0)
window.kare=async t=>{m.setFrame(t*1000); await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}; window.hazir=1
