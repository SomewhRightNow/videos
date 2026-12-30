// hizli.c : gercek_su.py'nin agir piksel isleri (OpenMP). gcc -Ofast -march=native -fopenmp -shared -fPIC -o /dev/shm/door/hizli.so hizli.c -lm
#include <math.h>
#include <stdint.h>
static inline float ss(float x,float a,float b){ x=(x-a)/(b-a); x=x<0?0:x>1?1:x; return x*x*(3-2*x); }
void goz(int W,int H,float F,const float*R,float*el,float*az,float*td){           // bakis isini -> yukseklik (sin), yon, tan(yukseklik)
#pragma omp parallel for
 for(int j=0;j<H;j++) for(int i=0;i<W;i++){ float X=(i+.5f-W*.5f)/F,Y=-(j+.5f-H*.5f)/F,d0=X*R[0]+Y*R[1]-R[2],d1=X*R[3]+Y*R[4]-R[5],d2=X*R[6]+Y*R[7]-R[8]; long q=(long)j*W+i; float h=d0*d0+d1*d1; el[q]=d2/sqrtf(h+d2*d2); az[q]=atan2f(d0,d1); td[q]=d2/sqrtf(h+1e-9f);} }
void renk(const float*g,float*o,long n,float ex,float sat,float gam,float tb,float tg,float tr,float tav){
#pragma omp parallel for
 for(long i=0;i<n;i++){ float b=g[3*i],G=g[3*i+1],r=g[3*i+2],y=.11f*b+.59f*G+.30f*r; float v[3]={(y+(b-y)*sat)*tb,(y+(G-y)*sat)*tg,(y+(r-y)*sat)*tr}; for(int c=0;c<3;c++){ float x=v[c]*ex; x=x<0?0:x>4?4:x; x=powf(x,gam); o[3*i+c]=tav*(1-expf(-x/tav*1.15f)); } } }
void suz(int W,int H,float F,const float*R,const float*L,float s,float t,const float*Z,float*C,float*A){          // su kesimi
#pragma omp parallel for
 for(int j=0;j<H;j++) for(int i=0;i<W;i++){ long q=(long)j*W+i; if(A[q]<=0) continue; float X=(i+.5f-W*.5f)/F,Y=-(j+.5f-H*.5f)/F,z=Z[q]>900?900:Z[q]; float wx=(X*R[0]+Y*R[1]-R[2])*z+L[0],wy=(X*R[3]+Y*R[4]-R[5])*z+L[1],wz=(X*R[6]+Y*R[7]-R[8])*z+L[2]; if(wz>s+2) continue; float w=s+.55f*sinf(wx*.7f+t*1.7f)*sinf(wy*.6f-t*1.1f)+.25f*sinf(wx*2.1f-t*2.3f+wy*1.7f),a=ss(wz-w,-.25f,.35f); C[3*q]*=a;C[3*q+1]*=a;C[3*q+2]*=a;A[q]*=a; } }
// b,sar,Fq,Ft tam boya buyutulmus; T=kule. cikti o (0..~1), doygunluk+poz uygulanmis
void bindir(long n,const float*b,const float*sar,const float*Fq,const float*Ft,const float*C,const float*A,const float*Z,const float*PR,float f0,float f1,float kex,float doy,float poz,float*o){
#pragma omp parallel for
 for(long i=0;i<n;i++){ float a=A[i],z=Z[i]>400?400:Z[i],d=z-f1; float pk=(1-expf(-(d>0?d:0)*f0))*a,T[3],yk=0; for(int c=0;c<3;c++){ T[c]=C[3*i+c]/255.f*kex; if(T[c]>yk) yk=T[c]; }
  float s=yk>.42f?(.42f+.60f*(1-expf(-(yk-.42f)/.60f*.95f)))/yk:1.f,v[3]; for(int c=0;c<3;c++){ float x=T[c]*s*(1-pk)+PR[c]*pk+sar[3*i+c]*a+b[3*i+c]*(1-a); float f=Fq[3*i+c]; v[c]=x*Ft[i]+(f>0?f:0); }
  float y=.11f*v[0]+.59f*v[1]+.30f*v[2]; for(int c=0;c<3;c++){ float x=(y+(v[c]-y)*doy)*poz; float q=x<0?0:x>1?1:x; o[3*i+c]=x+.38f*(q*q*(3-2*q)-q)+.05f*q*(1-q); } } }      // hafif S egrisi: sis icinde bile derin siyah + parlak kopuk
void son(int W,int H,const float*b,const float*bl,const float*g,uint8_t*o){      // parlama + kose karartma + tane
#pragma omp parallel for
 for(int j=0;j<H;j++) for(int i=0;i<W;i++){ long q=(long)j*W+i; float X=-1+2.f*i/(W-1),Y=-1+2.f*j/(H-1),r=(X*X+Y*Y)*.5f; r=r>1?1:r; float v=1-.22f*powf(r,1.3f),n=g[q]*.012f; for(int c=0;c<3;c++){ float x=(b[3*q+c]+bl[3*q+c]*.35f)*v; float k=x<0?0:x>1?1:x; x+=n*(.4f+.6f*sqrtf(k)); x=x<0?0:x>1?1:x; o[3*q+c]=(uint8_t)(x*255+.5f); } } }
