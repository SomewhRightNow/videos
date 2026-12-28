// ileri sacilim (derinlik testli): gcc -O3 -march=native -fopenmp -shared -fPIC splat.c -o /dev/shm/ball/splat.so -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
// im HxWx3, p onceki, n sonraki vektor (piksel, x sag y asagi), z derinlik; u: zaman (+ileri / -geri). out HxWx3, wt HxW (toplam agirlik), dz HxW en yakin derinlik
void splat(const float*im,const float*p,const float*n,const float*z,int H,int W,float u,float*out,float*wt,float*zb,float*eb){
  int N=H*W; float*tx=malloc(N*4),*ty=malloc(N*4); for(int i=0;i<N;i++)zb[i]=1e9f; memset(out,0,N*12); memset(wt,0,N*4); memset(eb,0,N*4); float R=.09f*W; /* eb: kaynak karenin kenarina uzaklik 0..1 (kenarda iki kare yumusak devredilir) */
  unsigned char*ke=calloc(N,1); /* on nesnenin kenarina degen arka plan pikseli: karisik renk, tasinmaz */
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x; float t=z[i]*.965f-.01f; for(int b=-1;b<=1&&!ke[i];b++)for(int a=-1;a<=1;a++){int X=x+a,Y=y+b; if(X>=0&&Y>=0&&X<W&&Y<H&&z[Y*W+X]<t){ke[i]=1;break;}}}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x; float vx=(n[2*i]-p[2*i])*.5f*u+(n[2*i]+p[2*i])*.5f*u*u, vy=(n[2*i+1]-p[2*i+1])*.5f*u+(n[2*i+1]+p[2*i+1])*.5f*u*u; tx[i]=x+vx; ty[i]=y+vy; int a=(int)floorf(tx[i]),b=(int)floorf(ty[i]);
    if(ke[i])continue;
    for(int d=0;d<4;d++){int X=a+(d&1),Y=b+(d>>1); if(X<0||Y<0||X>=W||Y>=H)continue; float fx=1-fabsf(tx[i]-X),fy=1-fabsf(ty[i]-Y); if(fx*fy<.18f)continue; int j=Y*W+X; if(z[i]<zb[j])zb[j]=z[i];}}
  for(int i=0;i<N;i++){if(ke[i])continue; int sx=i%W,sy=i/W,m=sx<W-1-sx?sx:W-1-sx; if(sy<m)m=sy; if(H-1-sy<m)m=H-1-sy; float e=m/R; if(e>1)e=1; e=e*e*(3-2*e); int a=(int)floorf(tx[i]),b=(int)floorf(ty[i]); for(int d=0;d<4;d++){int X=a+(d&1),Y=b+(d>>1); if(X<0||Y<0||X>=W||Y>=H)continue; int j=Y*W+X; if(z[i]>zb[j]*1.025f+.004f)continue; float w=(1-fabsf(tx[i]-X))*(1-fabsf(ty[i]-Y)); wt[j]+=w; eb[j]+=w*e; out[3*j]+=w*im[3*i]; out[3*j+1]+=w*im[3*i+1]; out[3*j+2]+=w*im[3*i+2];}}
  for(int i=0;i<N;i++)if(wt[i]>1e-4f){out[3*i]/=wt[i];out[3*i+1]/=wt[i];out[3*i+2]/=wt[i]; eb[i]/=wt[i];}
  free(tx);free(ty);free(ke);}
// iki yonu birlestir: agirlik + derinlik (yakin olan kazanir); bosluk = maske
void birles(const float*a,const float*wa,const float*za,const float*b,const float*wb,const float*zb,const float*ea,const float*eb,int N,float u,float*out,unsigned char*bos){
  for(int i=0;i<N;i++){float A=fminf(1,wa[i]*1.6f)*(1-u),B=fminf(1,wb[i]*1.6f)*u; if(wa[i]<.12f)A=0; if(wb[i]<.12f)B=0; if(A>0&&B>0){ A*=.004f+ea[i]; B*=.004f+eb[i]; if(za[i]<zb[i]*.95f)B*=.02f; else if(zb[i]<za[i]*.95f)A*=.02f; } float s=A+B; bos[i]=s<=1e-6f; if(!bos[i]){A/=s;B/=s; for(int c=0;c<3;c++)out[3*i+c]=A*a[3*i+c]+B*b[3*i+c];} else for(int c=0;c<3;c++)out[3*i+c]=0;}}
