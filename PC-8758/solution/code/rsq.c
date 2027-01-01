// rsq.c - RSOS model (|dh|<=m) with RANDOM SEQUENTIAL updates: one sweep = L^D attempts at randomly chosen sites (plan step D2: does the update scheme change the width?).
// heights modulo 256 in one byte per site (differences of neighbours are small, the range of the surface is far below 128). Written independently of rsos.c.
// usage: rsq D m L burn(sweeps) every(sweeps) seconds seed    output: one line per block: records, w2, w3, w4, P1 (mean of |h_k|^2 over the D axis modes, normalised as in naive.c), growth per sweep
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#ifndef DD
#define DD 4
#endif
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
int main(int c,char**v){
  int D=atoi(v[1]),m=atoi(v[2]),L=atoi(v[3]);long burn=atol(v[4]),ev=atol(v[5]);double tm=atof(v[6]);uint64_t sd=strtoull(v[7],0,10);
  for(int i=0;i<4;i++){uint64_t z=(sd+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;s[i]=z^(z>>31);}
  long st[8],N=1;for(int j=0;j<D;j++){st[j]=N;N*=L;} uint8_t*h=aligned_alloc(64,(N+63)/64*64);memset(h,0,N);
  static long up[DD][512],dn[DD][512];if(D!=DD){fprintf(stderr,"FATAL compiled for D=%d\n",DD);return 1;}for(int j=0;j<DD;j++)for(int x=0;x<L;x++){up[j][x]=x==L-1?-(L-1)*st[j]:st[j];dn[j][x]=x==0?(L-1)*st[j]:-st[j];}
  double co[512],si[512];for(int x=0;x<L;x++){co[x]=cos(2*M_PI*x/L);si[x]=sin(2*M_PI*x/L);}
  double T0=now();long acc=0,t=0,a0=0;double a[4]={0};long k=0,tb=0;double tp=now();
  for(;;){
    for(long u=0;u<N;u++){ // site from one 64-bit number by successive multiplications; no branches in the test of the 2 D neighbours
      uint64_t r=nx();long i=0;int x[DD];for(int j=0;j<DD;j++){unsigned __int128 q=(unsigned __int128)r*L;x[j]=(int)(q>>64);r=(uint64_t)q;i+=x[j]*st[j];}
      uint8_t y=h[i];unsigned bad=0;for(int j=0;j<DD;j++){bad|=(int8_t)(uint8_t)(y+1-h[i+up[j][x[j]]])>m;bad|=(int8_t)(uint8_t)(y+1-h[i+dn[j][x[j]]])>m;}
      h[i]=(uint8_t)(y+1-bad);acc+=1-bad;
    }
    t++; if(t==burn){a0=acc;tb=t;k=0;memset(a,0,sizeof a);tp=now();}
    if(t>burn&&(t-burn)%ev==0){
      long H[256]={0};static double sl[8][512];memset(sl,0,sizeof sl);uint8_t r0=h[0];int x[8]={0};
      for(long i=0;i<N;i++){int y=(int8_t)(uint8_t)(h[i]-r0);H[y+128]++;for(int j=0;j<D;j++)sl[j][x[j]]+=y; for(int j=0;j<D;j++){if(++x[j]<L)break;x[j]=0;}}
      double m1=0,b2=0,b3=0,b4=0;for(int b=0;b<256;b++)m1+=(double)H[b]*(b-128);m1/=N;for(int b=0;b<256;b++)if(H[b]){double y=b-128-m1;b2+=H[b]*y*y;b3+=H[b]*y*y*y;b4+=H[b]*y*y*y*y;}
      if(H[0]||H[255]){fprintf(stderr,"FATAL range\n");return 1;}
      double P=0;for(int j=0;j<D;j++){double re=0,im=0;for(int q=0;q<L;q++){re+=sl[j][q]*co[q];im+=sl[j][q]*si[q];}P+=(re*re+im*im)/((double)N*N);}
      a[0]+=b2/N;a[1]+=b3/N;a[2]+=b4/N;a[3]+=P/D;k++;
      if(now()-tp>tm/40){printf("%ld %.8f %.8f %.8f %.8f %.8f\n",k,a[0]/k,a[1]/k,a[2]/k,a[3]/k,(double)(acc-a0)/N/(t-tb));fflush(stdout);k=0;memset(a,0,sizeof a);a0=acc;tb=t;tp=now();}
    }
    if(t>burn&&now()-T0>tm)break;
  }
  fprintf(stderr,"rsq D=%d m=%d L=%d sweeps %ld, %.2f ns per attempt\n",D,m,L,t,(now()-T0)*1e9/((double)N*t));return 0;}
