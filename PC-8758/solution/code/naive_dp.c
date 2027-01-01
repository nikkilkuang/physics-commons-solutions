// naive_dp.c - independent plain-integer zero-temperature directed polymer, validation only.  usage: D noise L burn nmeas every seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];static inline uint64_t rotl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
int main(int c,char**v){int D=atoi(v[1]),nt=atoi(v[2]),L=atoi(v[3]);long burn=atol(v[4]),nm=atol(v[5]);int ev=atoi(v[6]);uint64_t sd=strtoull(v[7],0,10);
 for(int i=0;i<4;i++){uint64_t z=(sd+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;s[i]=z^(z>>31);}
 long N=1;for(int j=0;j<D;j++)N*=L;int*E=calloc(N,4);int*nb=malloc(N*2*D*sizeof(int));char*par=malloc(N);
 for(long i=0;i<N;i++){long r=i,st=1;int p=0;for(int j=0;j<D;j++){int x=r%L;r/=L;p+=x;nb[2*D*i+2*j]=i+((x+1)%L-x)*st;nb[2*D*i+2*j+1]=i+((x+L-1)%L-x)*st;st*=L;}par[i]=p&1;}
 double co[64],si[64];for(int x=0;x<L;x++){co[x]=cos(2*M_PI*x/L);si[x]=sin(2*M_PI*x/L);} double a2=0,a3=0,a4=0,ap=0,b2[32]={0},bp[32]={0};long bn[32]={0},k=0;double h0=0,h1=0;
 for(long t=0;t<burn+nm*ev;t++){for(int q=0;q<2;q++)for(long i=0;i<N;i++)if(par[i]==q){int m=1<<30;for(int j=0;j<2*D;j++){int e=E[nb[2*D*i+j]];if(e<m)m=e;}uint64_t r=nx()>>20;int e=nt==0?r%16:nt==1?r%32:nt==2?r%64:(int)(r%16+(r/16)%16);E[i]=m+e;}
  if(t>=burn&&(t-burn)%ev==ev-1){double m1=0,x2=0,x3=0,x4=0,P=0;for(long i=0;i<N;i++)if(par[i])m1+=E[i];m1/=N/2;for(long i=0;i<N;i++)if(par[i]){double y=E[i]-m1;x2+=y*y;x3+=y*y*y;x4+=y*y*y*y;}x2/=N/2;x3/=N/2;x4/=N/2;
   long st=1;for(int j=0;j<D;j++){double re=0,im=0;for(long i=0;i<N;i++)if(par[i]){int x=(i/st)%L;re+=(E[i]-m1)*co[x];im+=(E[i]-m1)*si[x];}P+=4*(re*re+im*im)/((double)N*N);st*=L;}P/=D;if(!k)h0=m1;h1=m1;a2+=x2;a3+=x3;a4+=x4;ap+=P;int b=(int)(k*32/nm);b2[b]+=x2;bp[b]+=P;bn[b]++;k++;}}
 a2/=k;a3/=k;a4/=k;ap/=k;double v2=0,vp=0;for(int b=0;b<32;b++){double y=b2[b]/bn[b]-a2;v2+=y*y;y=bp[b]/bn[b]-ap;vp+=y*y;}
 printf("naiveDP D=%d noise=%d L=%d w2=%.4f(%.4f) w3=%.3f w4=%.2f P1=%.5f(%.5f) v=%.5f\n",D,nt,L,a2,sqrt(v2/992),a3,a4,ap,sqrt(vp/992),(h1-h0)/((k-1.0)*ev));}
