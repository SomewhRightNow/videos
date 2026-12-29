// su.c: savrulan su cizici (derinlik testli). gcc -O3 -march=native -shared -fPIC su.c -ffast-math -fopenmp -o /dev/shm/door/su2.so -lm
#include <math.h>
#include <string.h>
// uzaktan yakina siralanmis cizgiler: a,b (x,y piksel), d derinlik, r yaricap px, al saydamlik, c renk(3). im HxWx3 (0..255, BGR), Z HxW derinlik
void cizgi(const float*a,const float*b,const float*d,const float*r,const float*al,const float*c,int N,float*im,const float*Z,int H,int W){
  for(int i=0;i<N;i++){ float x0=a[2*i],y0=a[2*i+1],x1=b[2*i],y1=b[2*i+1],R=r[i],A=al[i]; if(R<.5f){A*=R/.5f;R=.5f;} if(A<.004f)continue; float e=R+1; int X0=(int)floorf(fminf(x0,x1)-e),X1=(int)ceilf(fmaxf(x0,x1)+e),Y0=(int)floorf(fminf(y0,y1)-e),Y1=(int)ceilf(fmaxf(y0,y1)+e); if(X1<0||Y1<0||X0>=W||Y0>=H||X1-X0>400||Y1-Y0>400)continue; if(X0<0)X0=0; if(Y0<0)Y0=0; if(X1>=W)X1=W-1; if(Y1>=H)Y1=H-1; float dx=x1-x0,dy=y1-y0,L=dx*dx+dy*dy+1e-6f,D=d[i],Lf=L>9?1:L/9; /* uclari incelen, kenari yumusak iz */
    for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){ if(Z[y*W+x]<D)continue; float px=x-x0,py=y-y0,t=(px*dx+py*dy)/L; t=t<0?0:t>1?1:t; float qx=px-t*dx,qy=py-t*dy,q=sqrtf(qx*qx+qy*qy); float G=(R+.75f)*(1-.72f*powf(fabsf(2*t-1),2.4f)*Lf); if(q>=G)continue; float g_=q/G,k=1-g_*g_; k*=k*(1.25f-.25f*k); if(k>1)k=1; k*=A; float*p=im+3*(y*W+x); for(int j=0;j<3;j++)p[j]+=(c[3*i+j]-p[j])*k; } } }
// yumusak sis topaklari: kucuk cozunurluk, K derinlik dilimi. out K*h*w*4 (on carpimli renk + alfa), uzaktan yakina
void sis(const float*a,const float*r,const float*al,const float*c,const int*dl,int N,float*out,int h,int w){
  for(int i=0;i<N;i++){ float X=a[2*i],Y=a[2*i+1],R=r[i]*1.9f; int x0=(int)fmaxf(0,floorf(X-R)),x1=(int)fminf(w-1,ceilf(X+R)),y0=(int)fmaxf(0,floorf(Y-R)),y1=(int)fminf(h-1,ceilf(Y+R)); if(x1<x0||y1<y0)continue; float s=1/(r[i]*r[i]); float*o=out+(long)dl[i]*h*w*4;
    for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){ float q=((x-X)*(x-X)+(y-Y)*(y-Y))*s; if(q>3.6f)continue; float k=al[i]*expf(-q*1.3f)*(1-q/3.6f); float*p=o+4*(y*w+x); for(int j=0;j<3;j++)p[j]=p[j]*(1-k)+c[3*i+j]*k; p[3]=p[3]*(1-k)+k; } } }
// yarim cozunurluk sis katmanlari (K*h2*w2*4, on carpimli) -> tam kareye, derinlige gore yumusak; uzaktan yakina
#include <stdlib.h>
void sisbin(const float*o,const float*md,const float*ge,int K,int h,int w,float*im,const float*Z,int H,int W){
  #pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++){ float fy=(y+.5f)*h/H-.5f; int j=(int)floorf(fy); float v=fy-j; int j0=j<0?0:j,j1=j+1>=h?h-1:j+1; if(j0>=h)j0=h-1; const float*z=Z+(long)y*W; float*p=im+3L*y*W; float*T=malloc(w*16);
    for(int k=K-1;k>=0;k--){ const float*a=o+((long)k*h+j0)*w*4,*b=o+((long)k*h+j1)*w*4; float mx=0; for(int i=0;i<w*4;i++){T[i]=a[i]*(1-v)+b[i]*v;} for(int i=0;i<w;i++)if(T[4*i+3]>mx)mx=T[4*i+3]; if(mx<1e-4f)continue; float M=md[k],G=ge[k];
      for(int x=0;x<W;x++){ float m=(z[x]-M)*G+.5f; if(m<=0)continue; if(m>1)m=1; float fx=(x+.5f)*w/W-.5f; int i=(int)(fx+1)-1; float u=fx-i; int i0=i<0?0:i,i1=i+1>=w?w-1:i+1; const float*A=T+4*i0,*B=T+4*i1; float q=1-(A[3]*(1-u)+B[3]*u)*m; for(int c=0;c<3;c++)p[3*x+c]=p[3*x+c]*q+(A[c]*(1-u)+B[c]*u)*m; } }
    free(T); } }
// kaynak pikselin (derinlik z, odak f0) baska kameradaki yer degistirmesi: M 3x3 (hedef<-kaynak), o oteleme, f1 odak ; ek: nesne hareketi (NULL olabilir) * u
void izdus(const float*z,float f0,float f1,const float*M,const float*t,const float*ek,float u,int H,int W,float*out){
  #pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++){ float Y=-(y+.5f-H*.5f); const float*zz=z+(long)y*W; float*q=out+2L*y*W; const float*e=ek?ek+2L*y*W:0;
    for(int x=0;x<W;x++){ float X=x+.5f-W*.5f,d=zz[x]>1e5f?1e5f:zz[x],a=X*d/f0,b=Y*d/f0,c=-d; float px=M[0]*a+M[1]*b+M[2]*c+t[0],py=M[3]*a+M[4]*b+M[5]*c+t[1],pz=M[6]*a+M[7]*b+M[8]*c+t[2]; if(pz>-1e-3f)pz=-1e-3f; float r=f1/-pz; q[2*x]=px*r-X+(e?e[2*x]*u:0); q[2*x+1]=-(py*r-Y)+(e?e[2*x+1]*u:0); } } }
