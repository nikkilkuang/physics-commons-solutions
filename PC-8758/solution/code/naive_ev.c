// naive_ev.c - plain-integer reference WITH EVAPORATION (scheme 0 only; last argument k: removal attempt with probability 2^-k, growth attempt 1/2, exclusive)
// based on naive.c - independent plain-integer RSOS reference (no bit tricks, different RNG usage), for validation only.
// usage: naive D m L scheme(0=sublattice p=1/2, 1=random sequential with acceptance p=1/2, 2=random sequential p=1) burn nmeas every seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;} // xoshiro256**
int main(int c,char**v){int D=atoi(v[1]),m=atoi(v[2]),L=atoi(v[3]),sc=atoi(v[4]);long burn=atol(v[5]),nm=atol(v[6]);int ev=atoi(v[7]);uint64_t sd=strtoull(v[8],0,10);int pe=c>9?atoi(v[9]):4;
 for(int i=0;i<4;i++){uint64_t z=(sd+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;s[i]=z^(z>>31);}
 long N=1;for(int j=0;j<D;j++)N*=L; int*h=calloc(N,4);int*nb=malloc(N*2*D*sizeof(int));char*par=malloc(N);
 for(long i=0;i<N;i++){long r=i,st=1;int p=0;for(int j=0;j<D;j++){int x=r%L;r/=L;p+=x;nb[2*D*i+2*j]=i+((x+1)%L-x)*st;nb[2*D*i+2*j+1]=i+((x+L-1)%L-x)*st;st*=L;}par[i]=p&1;}
 if(m==0)for(long i=0;i<N;i++)h[i]=par[i];
 double a2=0,a3=0,a4=0,v2=0,ap=0,vp=0;long k=0;double co[64],si[64];for(int x=0;x<L;x++){co[x]=cos(2*M_PI*x/L);si[x]=sin(2*M_PI*x/L);} double h0=0,t0=0,h1=0;
 int nbin=32;double b2[32]={0},bp[32]={0};long bn[32]={0};
 for(long t=0;t<burn+nm*ev;t++){
  if(sc==0){for(int q=0;q<2;q++){uint64_t r=0;int left=0;for(long i=0;i<N;i++)if(par[i]==q){if(!left){r=nx();left=16;}int b=(int)(r&15);r>>=4;left--;int ok=1;if(b<8){for(int j=0;j<2*D;j++)if(m?(h[i]+1-h[nb[2*D*i+j]]>m):(h[nb[2*D*i+j]]!=h[i]+1)){ok=0;break;}if(ok)h[i]+=m?1:2;}else if(b<8+(16>>pe)){for(int j=0;j<2*D;j++)if(m?(h[nb[2*D*i+j]]-(h[i]-1)>m):(h[nb[2*D*i+j]]!=h[i]-1)){ok=0;break;}if(ok)h[i]-=m?1:2;}}}}
  else for(long u=0;u<N;u++){uint64_t r=nx();if(sc==1&&(r&1))continue;long i=(long)(((unsigned __int128)(r>>1<<1)*N)>>64);int ok=1;for(int j=0;j<2*D;j++)if(m?(h[i]+1-h[nb[2*D*i+j]]>m):(h[nb[2*D*i+j]]!=h[i]+1)){ok=0;break;}if(ok)h[i]+=m?1:2;}
  if(t>=burn&&(t-burn)%ev==ev-1){double m1=0;for(long i=0;i<N;i++)m1+=h[i];m1/=N;if(!k){h0=m1;t0=t;}h1=m1;double x2=0,x3=0,x4=0;for(long i=0;i<N;i++){double y=h[i]-m1;x2+=y*y;x3+=y*y*y;x4+=y*y*y*y;}x2/=N;x3/=N;x4/=N;
   double P=0;long st=1;for(int j=0;j<D;j++){double re=0,im=0;for(long i=0;i<N;i++){int x=(i/st)%L;re+=h[i]*co[x];im+=h[i]*si[x];}P+=(re*re+im*im)/((double)N*N);st*=L;}P/=D;
   a2+=x2;a3+=x3;a4+=x4;ap+=P;int b=(int)((k*nbin)/nm);b2[b]+=x2;bp[b]+=P;bn[b]++;k++;}}
 a2/=k;a3/=k;a4/=k;ap/=k;for(int b=0;b<nbin;b++){double y=b2[b]/bn[b]-a2;v2+=y*y;y=bp[b]/bn[b]-ap;vp+=y*y;}
 printf("naive_ev k=%d D=%d m=%d L=%d scheme=%d n=%ld w2=%.5f(%.5f) w3=%.5f w4=%.5f P1=%.6f(%.6f) v=%.6f\n",pe,D,m,L,sc,k,a2,sqrt(v2/nbin/(nbin-1)),a3,a4,ap,sqrt(vp/nbin/(nbin-1)),(h1-h0)/((k-1.0)*ev));}
