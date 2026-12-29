// su.c: savrulan su cizici (derinlik testli). gcc -O3 -march=native -shared -fPIC su.c -o /dev/shm/door/su.so -lm
#include <math.h>
#include <string.h>
// uzaktan yakina siralanmis cizgiler: a,b (x,y piksel), d derinlik, r yaricap px, al saydamlik, c renk(3). im HxWx3 (0..255, BGR), Z HxW derinlik
void cizgi(const float*a,const float*b,const float*d,const float*r,const float*al,const float*c,int N,float*im,const float*Z,int H,int W){
  for(int i=0;i<N;i++){ float x0=a[2*i],y0=a[2*i+1],x1=b[2*i],y1=b[2*i+1],R=r[i],A=al[i]; if(R<.5f){A*=R/.5f;R=.5f;} if(A<.004f)continue; float e=R+1; int X0=(int)floorf(fminf(x0,x1)-e),X1=(int)ceilf(fmaxf(x0,x1)+e),Y0=(int)floorf(fminf(y0,y1)-e),Y1=(int)ceilf(fmaxf(y0,y1)+e); if(X1<0||Y1<0||X0>=W||Y0>=H||X1-X0>400||Y1-Y0>400)continue; if(X0<0)X0=0; if(Y0<0)Y0=0; if(X1>=W)X1=W-1; if(Y1>=H)Y1=H-1; float dx=x1-x0,dy=y1-y0,L=dx*dx+dy*dy+1e-6f,D=d[i];
    for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){ if(Z[y*W+x]<D)continue; float px=x-x0,py=y-y0,t=(px*dx+py*dy)/L; t=t<0?0:t>1?1:t; float qx=px-t*dx,qy=py-t*dy,q=sqrtf(qx*qx+qy*qy); float k=R+.5f-q; if(k<=0)continue; if(k>1)k=1; if(R>3){float s=1-(q/(R+.5f));k*=.55f+.45f*fminf(1,s*3);} k*=A; float*p=im+3*(y*W+x); for(int j=0;j<3;j++)p[j]+=(c[3*i+j]-p[j])*k; } } }
// yumusak sis topaklari: kucuk cozunurluk, K derinlik dilimi. out K*h*w*4 (on carpimli renk + alfa), uzaktan yakina
void sis(const float*a,const float*r,const float*al,const float*c,const int*dl,int N,float*out,int h,int w){
  for(int i=0;i<N;i++){ float X=a[2*i],Y=a[2*i+1],R=r[i]*1.9f; int x0=(int)fmaxf(0,floorf(X-R)),x1=(int)fminf(w-1,ceilf(X+R)),y0=(int)fmaxf(0,floorf(Y-R)),y1=(int)fminf(h-1,ceilf(Y+R)); if(x1<x0||y1<y0)continue; float s=1/(r[i]*r[i]); float*o=out+(long)dl[i]*h*w*4;
    for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){ float q=((x-X)*(x-X)+(y-Y)*(y-Y))*s; if(q>3.6f)continue; float k=al[i]*expf(-q*1.3f)*(1-q/3.6f); float*p=o+4*(y*w+x); for(int j=0;j<3;j++)p[j]=p[j]*(1-k)+c[3*i+j]*k; p[3]=p[3]*(1-k)+k; } } }
