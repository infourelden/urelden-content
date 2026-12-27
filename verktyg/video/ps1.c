// Liten mjukvarurenderare i PS1-stil. gcc -O3 -march=native -ffast-math -shared -fPIC ps1.c -o ps1.so -lm
#include <math.h>
#include <stdint.h>
typedef float F;
static void tri(F*fb,F*zb,int W,int H,F p[3][6],int add){ F ax=p[0][0],ay=p[0][1],bx=p[1][0],by=p[1][1],cx=p[2][0],cy=p[2][1]; F ar=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax); if(fabsf(ar)<.5f) return; F ia=1/ar;
 int x0=floorf(fminf(ax,fminf(bx,cx))),x1=ceilf(fmaxf(ax,fmaxf(bx,cx))),y0=floorf(fminf(ay,fminf(by,cy))),y1=ceilf(fmaxf(ay,fmaxf(by,cy))); if(x0<0)x0=0; if(y0<0)y0=0; if(x1>W)x1=W; if(y1>H)y1=H;
 for(int y=y0;y<y1;y++){ F py=y+.5f; for(int x=x0;x<x1;x++){ F px=x+.5f; F u=((cx-bx)*(py-by)-(cy-by)*(px-bx))*ia,v=((ax-cx)*(py-cy)-(ay-cy)*(px-cx))*ia,w=1-u-v; if(u<0||v<0||w<0) continue;
  F z=u*p[0][2]+v*p[1][2]+w*p[2][2]; int k=y*W+x; if(z<=zb[k]) continue; F*o=fb+3*k; for(int i=0;i<3;i++){ F q=u*p[0][3+i]+v*p[1][3+i]+w*p[2][3+i]; if(add) o[i]+=q; else o[i]=q; } if(!add) zb[k]=z; } } }
void rast(F*fb,F*zb,int W,int H,F*v,F*c,int n,F*m,F*g,F*l,int mode){ F f=m[12]*W*.5f;
 for(int t=0;t<n;t++,v+=9,c+=9){ F q[4][6],s[3][6]; F L[3]={1,1,1}; if(mode==0){ F e[3],h[3]; for(int i=0;i<3;i++){e[i]=v[3+i]-v[i];h[i]=v[6+i]-v[i];} F N[3]={e[1]*h[2]-e[2]*h[1],e[2]*h[0]-e[0]*h[2],e[0]*h[1]-e[1]*h[0]}; F d=1/sqrtf(N[0]*N[0]+N[1]*N[1]+N[2]*N[2]+1e-12f); F to=0; for(int i=0;i<3;i++) to+=N[i]*(m[i]-v[i]); if(to<0) d=-d; F li=0; for(int i=0;i<3;i++) li+=N[i]*d*l[i]; F up=N[1]*d*.5f+.5f; li=li>0?li:0; for(int i=0;i<3;i++) L[i]=l[6+i]*(.55f+.6f*up)+l[3+i]*li; }
  int nin=0; for(int i=0;i<3;i++){ F a[3]; for(int j=0;j<3;j++) a[j]=v[3*i+j]-m[j]; for(int j=0;j<3;j++) s[i][j]=a[0]*m[3+3*j]+a[1]*m[4+3*j]+a[2]*m[5+3*j]; F z=s[i][2]; F k=g[3]>0?1-expf(-fmaxf(0,z-g[4])*g[3]):0; for(int j=0;j<3;j++){ F co=c[3*i+j]*L[j]; s[i][3+j]=mode==2?co*(1-k):co+(g[j]-co)*k; } nin+=z>.12f; }
  if(!nin) continue; int cnt=0; for(int i=0;i<3;i++){ F*a=s[i],*b=s[(i+1)%3]; int A=a[2]>.12f,B=b[2]>.12f; if(A){ for(int j=0;j<6;j++) q[cnt][j]=a[j]; cnt++; } if(A!=B){ F k=(.12f-a[2])/(b[2]-a[2]); for(int j=0;j<6;j++) q[cnt][j]=a[j]+(b[j]-a[j])*k; cnt++; } }
  for(int i=0;i<cnt;i++){ F z=q[i][2]; q[i][0]=roundf(W*.5f+q[i][0]*f/z); q[i][1]=roundf(H*.5f-q[i][1]*f/z); q[i][2]=1/z; }
  for(int i=2;i<cnt;i++){ F p[3][6]; for(int j=0;j<6;j++){p[0][j]=q[0][j];p[1][j]=q[i-1][j];p[2][j]=q[i][j];} tri(fb,zb,W,H,p,mode==2); } } }
void ut8(F*fb,uint8_t*o,int W,int H,F niv){ static const F B[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5}; for(int y=0;y<H;y++)for(int x=0;x<W;x++){ F d=(B[(y&3)*4+(x&3)]+.5f)/16; for(int i=0;i<3;i++){ F q=fb[3*(y*W+x)+i]; q=q<0?0:q; q=q>.8f?.8f+.2f*(1-expf(-(q-.8f)*5)):q; q=floorf(q*niv+d)/niv; q=q>1?1:q; o[3*(y*W+x)+2-i]=q*255; } } }
