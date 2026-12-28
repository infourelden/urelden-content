// lägger skuggor och ljus som korn: färgbilden + en skuggbild (128 = inget) + brus
typedef unsigned char u8;
static inline int kl(int x){return x<0?0:x>255?255:x;}
void korn(const u8*c,const u8*s,const u8*n,u8*ut,int N){
 for(int i=0;i<N;i++){int d=(int)s[4*i]-128,q=n[i],b=c[4*i],g=c[4*i+1],r=c[4*i+2];
  if(d<-1){int m=kl((-d*2-q)*5);r-=r*m*118/65025;g-=g*m*158/65025;b-=b*m*92/65025;}
  else if(d>1){int m=kl((d*2-q)*5);r+=(255-r)*m*128/65025;g+=(246-g)*m*112/65025;b+=(214-b)*m*70/65025;}
  ut[3*i]=kl(b);ut[3*i+1]=kl(g);ut[3*i+2]=kl(r);}
}
