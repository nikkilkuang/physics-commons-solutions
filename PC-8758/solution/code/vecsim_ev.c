// vecsim_ev.c = vecsim.c + evaporation (option -ev k: removal attempt with probability 2^-k, exclusive with the growth attempt; m=0: a local maximum goes down by 2)
// vecsim.c - second, independent simulator (no bit slicing, no lattice splitting): 64 replicas in the 64 bytes of a vector, one vector per site, any D (compile time), any m (run time).
// same dynamics as rsos.c: even sublattice, then odd; every active site attempted with probability 1/2; m>=1: grow by 1 if h_j-h_i>=1-m for all neighbours; m=0: grow by 2 if h_j-h_i=1 for all neighbours.
// heights mod 256 (differences to site 0 must stay below 128). Powers from the full field (one site per block), written in the format of rsos.c.
// Build: python3 -m ziglang cc -O3 -march=cascadelake -DD=2 vecsim.c -o vecsim_d2 -lm
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#include <immintrin.h>
#ifndef D
#define D 2
#endif
#define R 64
typedef __m512i V; typedef __m512 F;
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static uint64_t mix(uint64_t z){z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;return z^(z>>31);}
static V s0,s1,s2,s3;
static inline V rnd(void){V r=_mm512_add_epi64(_mm512_rol_epi64(_mm512_add_epi64(s0,s3),23),s0),t=_mm512_slli_epi64(s1,17);s2=_mm512_xor_si512(s2,s0);s3=_mm512_xor_si512(s3,s1);s1=_mm512_xor_si512(s1,s2);s0=_mm512_xor_si512(s0,s3);s2=_mm512_xor_si512(s2,t);s3=_mm512_rol_epi64(s3,45);return r;}
static int L,m=1,K=4,n2max=16; static long N; static int8_t*h; static int32_t*nb,*sl[2]; static long ns[2]; static long long Habs[R];
static uint64_t rb[8]; static int rl=0; static int EVK=0;
static inline uint64_t rw(void){ if(!rl){_mm512_storeu_si512(rb,rnd());rl=8;} return rb[--rl]; }
static void sweep(void){ const V one=_mm512_set1_epi8(1),lim=_mm512_set1_epi8((char)(1-m)),inc=_mm512_set1_epi8(m?1:2);
  for(int q=0;q<2;q++)for(long u=0;u<ns[q];u++){ long i=sl[q][u]; uint64_t gw=rw(); __mmask64 ok=gw, dn=0; if(EVK){uint64_t x=~gw;for(int e=1;e<EVK;e++)x&=rw();dn=x;} V a=_mm512_load_si512(h+64*i); const int32_t*b=nb+2*D*i;
    if(m)for(int j=0;j<2*D;j++)ok=_mm512_mask_cmpge_epi8_mask(ok,_mm512_sub_epi8(_mm512_load_si512(h+64L*b[j]),a),lim);
    else for(int j=0;j<2*D;j++)ok=_mm512_mask_cmpeq_epi8_mask(ok,_mm512_sub_epi8(_mm512_load_si512(h+64L*b[j]),a),one);
    V a2=_mm512_mask_add_epi8(a,ok,a,inc); if(i==0)for(int r=0;r<R;r++)if((ok>>r)&1)Habs[r]+=m?1:2;
    if(EVK&&dn){ if(m)for(int j=0;j<2*D;j++)dn=_mm512_mask_cmple_epi8_mask(dn,_mm512_sub_epi8(_mm512_load_si512(h+64L*b[j]),a),_mm512_set1_epi8((char)(m-1)));
      else for(int j=0;j<2*D;j++)dn=_mm512_mask_cmpeq_epi8_mask(dn,_mm512_sub_epi8(_mm512_load_si512(h+64L*b[j]),a),_mm512_set1_epi8(-1));
      a2=_mm512_mask_sub_epi8(a2,dn,a2,inc); if(i==0)for(int r=0;r<R;r++)if((dn>>r)&1)Habs[r]-=m?1:2; }
    _mm512_store_si512(h+64*i,a2); } }
static int orb[4096][D],norb=0; static int*om; static double*ow; static long nk; static float*C,*S;
static void setup(void){ int W=2*K+1; nk=K+1;for(int j=1;j<D;j++)nk*=W; om=malloc(nk*sizeof(int));ow=calloc(nk,sizeof(double)); double*cn=calloc(4096,sizeof(double));
  for(long i=0;i<nk;i++){ long r=i; int k[D],a[D],n2=0; for(int j=0;j<D-1;j++){k[j]=(int)(r%W)-K;r/=W;} k[D-1]=(int)r; for(int j=0;j<D;j++){a[j]=abs(k[j]);n2+=a[j]*a[j];} if(!n2||n2>n2max){om[i]=-1;continue;}
    for(int j=1;j<D;j++)for(int q=j;q>0&&a[q]>a[q-1];q--){int t=a[q];a[q]=a[q-1];a[q-1]=t;} int o=0;for(;o<norb;o++)if(!memcmp(orb[o],a,sizeof(a)))break; if(o==norb){if(norb==4096)exit(3);memcpy(orb[norb++],a,sizeof(a));} om[i]=o; ow[i]=k[D-1]>0?2:1; cn[o]+=ow[i]; }
  for(long i=0;i<nk;i++)if(om[i]>=0)ow[i]/=cn[om[i]]; C=malloc(W*L*4);S=malloc(W*L*4);for(int k=-K;k<=K;k++)for(int x=0;x<L;x++){C[(k+K)*L+x]=cos(2*M_PI*k*x/L);S[(k+K)*L+x]=-sin(2*M_PI*k*x/L);} free(cn); }
static void measure(long t,FILE*fo){ int nc=5+norb; double*o=calloc((size_t)R*nc,8); F*f=aligned_alloc(64,N*64);
  for(int g=0;g<R;g+=16){ __m512i ref=_mm512_cvtepi8_epi32(_mm_loadu_si128((void*)(h+g))); double a1[16]={0},a2[16]={0},a3[16]={0},a4[16]={0}; __m128i r8=_mm_loadu_si128((void*)(h+g)); (void)ref;
    for(long i=0;i<N;i++)f[i]=_mm512_cvtepi32_ps(_mm512_cvtepi8_epi32(_mm_sub_epi8(_mm_load_si128((void*)(h+64*i+g)),r8)));
    for(long i=0;i<N;i+=256){F s=_mm512_setzero_ps();for(long j=i;j<i+256&&j<N;j++)s=_mm512_add_ps(s,f[j]);float b[16];_mm512_storeu_ps(b,s);for(int r=0;r<16;r++)a1[r]+=b[r];}
    float mf[16];for(int r=0;r<16;r++){a1[r]/=N;mf[r]=a1[r];} F mv=_mm512_loadu_ps(mf);
    for(long i=0;i<N;i+=256){F p2=_mm512_setzero_ps(),p3=p2,p4=p2;for(long j=i;j<i+256&&j<N;j++){F y=_mm512_sub_ps(f[j],mv),y2=_mm512_mul_ps(y,y);f[j]=y;p2=_mm512_add_ps(p2,y2);p3=_mm512_fmadd_ps(y2,y,p3);p4=_mm512_fmadd_ps(y2,y2,p4);}float b[16];_mm512_storeu_ps(b,p2);for(int r=0;r<16;r++)a2[r]+=b[r];_mm512_storeu_ps(b,p3);for(int r=0;r<16;r++)a3[r]+=b[r];_mm512_storeu_ps(b,p4);for(int r=0;r<16;r++)a4[r]+=b[r];}
    for(int r=0;r<16;r++){double*q=o+(size_t)(g+r)*nc;q[0]=t;q[1]=Habs[g+r]+a1[r];q[2]=a2[r]/N;q[3]=a3[r]/N;q[4]=a4[r]/N;}
    // partial Fourier transform, slowest dimension first
    int W=2*K+1; long ba=N/L,nn=K+1; F*re=aligned_alloc(64,nn*ba*64),*im=aligned_alloc(64,nn*ba*64);
    for(int k=0;k<=K;k++)for(long y=0;y<ba;y++){F a=_mm512_setzero_ps(),b=a;for(int x=0;x<L;x++){F v=f[x*ba+y];a=_mm512_fmadd_ps(v,_mm512_set1_ps(C[(k+K)*L+x]),a);b=_mm512_fmadd_ps(v,_mm512_set1_ps(S[(k+K)*L+x]),b);}re[k*ba+y]=a;im[k*ba+y]=b;}
    for(int j=D-2;j>=0;j--){ long b2=ba/L; F*r2=aligned_alloc(64,nn*W*b2*64),*i2=aligned_alloc(64,nn*W*b2*64);
      for(long a=0;a<nn;a++)for(int k=0;k<W;k++)for(long y=0;y<b2;y++){F p=_mm512_setzero_ps(),q=p;for(int x=0;x<L;x++){F u=re[a*ba+x*b2+y],v=im[a*ba+x*b2+y],c=_mm512_set1_ps(C[k*L+x]),s=_mm512_set1_ps(S[k*L+x]);p=_mm512_fmadd_ps(u,c,p);p=_mm512_fnmadd_ps(v,s,p);q=_mm512_fmadd_ps(v,c,q);q=_mm512_fmadd_ps(u,s,q);}r2[(a*W+k)*b2+y]=p;i2[(a*W+k)*b2+y]=q;}
      free(re);free(im);re=r2;im=i2;nn*=W;ba=b2; }
    double nrm=1.0/((double)N*N); for(long i=0;i<nk;i++)if(om[i]>=0){float b[16];_mm512_storeu_ps(b,_mm512_fmadd_ps(re[i],re[i],_mm512_mul_ps(im[i],im[i])));for(int r=0;r<16;r++)o[(size_t)(g+r)*nc+5+om[i]]+=ow[i]*nrm*b[r];}
    free(re);free(im); }
  if(fo){fwrite(o,8,(size_t)R*nc,fo);fflush(fo);} free(o);free(f); }
int main(int c,char**v){ long burn=100,nm=100;int ev=1;uint64_t seed=1;const char*out=0;double tm=1e30;
  for(int i=1;i+1<c;i+=2){ if(!strcmp(v[i],"-L"))L=atoi(v[i+1]);else if(!strcmp(v[i],"-m"))m=atoi(v[i+1]);else if(!strcmp(v[i],"-K"))K=atoi(v[i+1]);else if(!strcmp(v[i],"-n2"))n2max=atoi(v[i+1]);else if(!strcmp(v[i],"-burn"))burn=atol(v[i+1]);else if(!strcmp(v[i],"-n"))nm=atol(v[i+1]);else if(!strcmp(v[i],"-every"))ev=atoi(v[i+1]);else if(!strcmp(v[i],"-seed"))seed=strtoull(v[i+1],0,10);else if(!strcmp(v[i],"-ev"))EVK=atoi(v[i+1]);else if(!strcmp(v[i],"-tmax"))tm=atof(v[i+1]);else if(!strcmp(v[i],"-o"))out=v[i+1];else{fprintf(stderr,"bad option %s\n",v[i]);return 2;} }
  if(L<4||(L&1)){fprintf(stderr,"L\n");return 2;} N=1;for(int j=0;j<D;j++)N*=L; h=aligned_alloc(64,N*64);memset(h,0,N*64);nb=malloc(N*2*D*4);sl[0]=malloc(N*4);sl[1]=malloc(N*4);
  for(long i=0;i<N;i++){long r=i,st=1;int p=0;for(int j=0;j<D;j++){int x=r%L;r/=L;p+=x;nb[2*D*i+2*j]=i+((x+1)%L-x)*st;nb[2*D*i+2*j+1]=i+((x+L-1)%L-x)*st;st*=L;}p&=1;sl[p][ns[p]++]=i;if(!m)memset(h+64*i,p,64);}
  uint64_t base=mix(seed+0x1234567ull)^mix(mix((uint64_t)D*1000+m)+L); uint64_t w[4][8];for(int a=0;a<4;a++)for(int b=0;b<8;b++)w[a][b]=mix(base+=0x9e3779b97f4a7c15ull); s0=_mm512_loadu_si512(w[0]);s1=_mm512_loadu_si512(w[1]);s2=_mm512_loadu_si512(w[2]);s3=_mm512_loadu_si512(w[3]);
  setup(); FILE*fo=0; if(out){fo=fopen(out,"wb");if(!fo)return 4;fprintf(fo,"rsos Q=0 D=%d MM=%d PM=2 L=%d R=%d M=%d every=%d nav=1 burn=%ld seed=%llu ncol=%d cols=t,h,w2,w3,w4",D,m,L,R,L,ev,burn,(unsigned long long)(seed*4099),5+norb);for(int o=0;o<norb;o++){fprintf(fo,",P");for(int j=0;j<D;j++)fprintf(fo,"%s%d",j?".":"",orb[o][j]);}fprintf(fo,"\n");}
  double t0=now(),ts=0; long t=0,k=0; for(;t<burn;t++)sweep(); for(;k<nm&&now()-t0<tm;k++){double a=now();for(int e=0;e<ev;e++)sweep();ts+=now()-a;t+=ev;measure(t,fo);} if(fo)fclose(fo);
  fprintf(stderr,"vecsim D=%d m=%d L=%d records %ld sweep %.3g s (%.3g ns per site update) wall %.1f s\n",D,m,L,k,ts/(k*ev),1e9*ts/(k*ev)/N/R,now()-t0); return 0; }
