// dpq.c - zero-temperature directed polymer with elastic step energy: F(x) = min_{e in {-1,0,1}^D} [ E(x+e,t) + kap*|e|^2 ], E(x,t+1) = F(x) + eta(x,t).
// The minimum is separable (one pass per dimension), so all 3^D steps carry an exactly isotropic quadratic cost. Exploration code: one thread, 16-bit heights, synchronous update.
// Observable: F (heights before the last noise is added) and exact Fourier powers; build with -DD=5. usage: dpq L kap noise N burn nmeas every seed out [K n2max]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <immintrin.h>
#ifndef D
#define D 5
#endif
typedef struct{__m512i s0,s1,s2,s3;} RNG; static uint64_t smx; static uint64_t sm(void){uint64_t z=(smx+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;return z^(z>>31);}
static RNG R; static void ri(uint64_t s){smx=s*0x9e3779b97f4a7c15ull+12345;uint64_t a[4][8];for(int k=0;k<8;k++)for(int i=0;i<4;i++)a[i][k]=sm();R.s0=_mm512_loadu_si512(a[0]);R.s1=_mm512_loadu_si512(a[1]);R.s2=_mm512_loadu_si512(a[2]);R.s3=_mm512_loadu_si512(a[3]);}
static inline __m512i rnd(void){__m512i r=_mm512_add_epi64(_mm512_rol_epi64(_mm512_add_epi64(R.s0,R.s3),23),R.s0),t=_mm512_slli_epi64(R.s1,17);R.s2=_mm512_xor_si512(R.s2,R.s0);R.s3=_mm512_xor_si512(R.s3,R.s1);R.s1=_mm512_xor_si512(R.s1,R.s2);R.s0=_mm512_xor_si512(R.s0,R.s3);R.s2=_mm512_xor_si512(R.s2,t);R.s3=_mm512_rol_epi64(R.s3,45);return r;}
static int L,norb,orbn[2048][D]; static long N; static int16_t *E,*F,*G; static int NT,NN; // noise type, scale
static inline __m512i mulhi(__m512i r,int n){return _mm512_mulhi_epu16(r,_mm512_set1_epi16((short)n));} // uniform 0..n-1 from 16 random bits
static void noise_add(const int16_t*f,int16_t*e){ for(long i=0;i<N;i+=32){__m512i n; 
  if(NT==0)n=mulhi(rnd(),NN); else if(NT==1){__m512i a=rnd();a=_mm512_and_si512(a,_mm512_set1_epi16((short)((1u<<NN)-1)));n=_mm512_setzero_si512();for(int b=0;b<NN;b++)n=_mm512_add_epi16(n,_mm512_and_si512(_mm512_srli_epi16(a,b),_mm512_set1_epi16(1)));}
  else if(NT==2)n=_mm512_add_epi16(mulhi(rnd(),NN),mulhi(rnd(),NN)); else n=_mm512_add_epi16(_mm512_add_epi16(mulhi(rnd(),NN),mulhi(rnd(),NN)),_mm512_add_epi16(mulhi(rnd(),NN),mulhi(rnd(),NN)));
  _mm512_store_si512(e+i,_mm512_add_epi16(_mm512_load_si512(f+i),n)); } }
static int SM=0; static int16_t*H1,*H2;
static void smooth(void){ // H1 <- prod_j (1+T_j) H1
  for(long o=0;o<N;o+=L){int16_t*r=H1+o,f=r[0];for(int i=0;i<L-1;i++)r[i]=(int16_t)(r[i]+r[i+1]);r[L-1]=(int16_t)(r[L-1]+f);}
  long st=L;for(int j=1;j<D;j++){long blk=st*L;for(long o=0;o<N;o+=blk){memcpy(H2,H1+o,st*2);for(int x=0;x<L;x++){int16_t*restrict r=H1+o+x*st;const int16_t*restrict p=(x<L-1)?r+st:H2;for(long i=0;i<st;i++)r[i]=(int16_t)(r[i]+p[i]);}}st*=L;} }
static void pass(const int16_t*restrict a,int16_t*restrict b,long st,int kap){ // b = min(a, a(+-st)+kap) along the dimension with stride st
  long blk=st*L; for(long o=0;o<N;o+=blk)for(int x=0;x<L;x++){const int16_t*restrict c=a+o+x*st,*restrict p=a+o+((x+1)%L)*st,*restrict m=a+o+((x+L-1)%L)*st;int16_t*restrict r=b+o+x*st; for(long i=0;i<st;i++){int16_t u=p[i]<m[i]?p[i]:m[i];u=(int16_t)(u+kap);r[i]=u<c[i]?u:c[i];}} }
static void minplus(const int16_t*in,int16_t*out,int kap){ // out=F ; uses G as scratch ; first dimension handled with a padded row
  int16_t row[1026]; int16_t *a=out,*b=G; if((D-1)&1){a=G;b=out;} // after D-1 further passes the result must be in out
  for(long o=0;o<N;o+=L){const int16_t*c=in+o;memcpy(row+1,c,L*2);row[0]=c[L-1];row[L+1]=c[0];int16_t*restrict r=a+o;for(int i=0;i<L;i++){int16_t u=row[i]<row[i+2]?row[i]:row[i+2];u=(int16_t)(u+kap);r[i]=u<row[i+1]?u:row[i+1];}}
  long st=L; for(int j=1;j<D;j++){pass(a,b,st,kap);int16_t*t=a;a=b;b=t;st*=L;} if(a!=out){fprintf(stderr,"order\n");exit(1);} }
static double *ct,*sn; static int K,n2max,*om; static double *ow; static long nm;
static void orb(void){int W=2*K+1;nm=K+1;for(int j=1;j<D;j++)nm*=W;om=malloc(nm*4);ow=calloc(2048,8);norb=0;for(long i=0;i<nm;i++){long r=i;int k[D];for(int j=0;j<D-1;j++){k[j]=r%W-K;r/=W;}k[D-1]=r;int n2=0,a[D];for(int j=0;j<D;j++){n2+=k[j]*k[j];a[j]=abs(k[j]);}if(!n2||n2>n2max){om[i]=-1;continue;}for(int j=1;j<D;j++)for(int m=j;m>0&&a[m]>a[m-1];m--){int t=a[m];a[m]=a[m-1];a[m-1]=t;}int o=0;for(;o<norb;o++)if(!memcmp(orbn[o],a,sizeof(a)))break;if(o==norb)memcpy(orbn[norb++],a,sizeof(a));om[i]=o;ow[o]+=k[D-1]>0?2:1;}
  ct=malloc(W*L*8);sn=malloc(W*L*8);for(int k=0;k<W;k++)for(int x=0;x<L;x++){double p=2*M_PI*(k-K)*x/L;ct[k*L+x]=cos(p);sn[k*L+x]=-sin(p);} }
static void dft(const float*B,double*P){int W=2*K+1;long bt=N/L,nk=K+1;float*re=calloc(nk*bt,4),*im=calloc(nk*bt,4);for(int x=0;x<L;x++)for(int k=0;k<=K;k++){float c=ct[(k+K)*L+x],s=sn[(k+K)*L+x];const float*restrict b=B+x*bt;float*restrict r=re+k*bt,*restrict i=im+k*bt;for(long y=0;y<bt;y++){r[y]+=c*b[y];i[y]+=s*b[y];}}
  for(int j=D-2;j>=0;j--){long nb=bt/L;float*r2=calloc(nk*W*nb,4),*i2=calloc(nk*W*nb,4);for(long a=0;a<nk;a++)for(int k=0;k<W;k++){float*restrict r=r2+(a*W+k)*nb,*restrict i=i2+(a*W+k)*nb;for(int x=0;x<L;x++){float c=ct[k*L+x],s=sn[k*L+x];const float*restrict p=re+a*bt+x*nb,*restrict q=im+a*bt+x*nb;for(long y=0;y<nb;y++){r[y]+=c*p[y]-s*q[y];i[y]+=c*q[y]+s*p[y];}}}free(re);free(im);re=r2;im=i2;nk*=W;bt=nb;}
  for(int o=0;o<norb;o++)P[o]=0;for(long i=0;i<nk;i++)if(om[i]>=0)P[om[i]]+=((i/(nk/(K+1)))>0?2.0:1.0)*((double)re[i]*re[i]+(double)im[i]*im[i]);for(int o=0;o<norb;o++)P[o]/=ow[o]*(double)N*N;free(re);free(im);}
int main(int c,char**v){ L=atoi(v[1]);int kap=atoi(v[2]);NT=atoi(v[3]);NN=atoi(v[4]);long burn=atol(v[5]),nme=atol(v[6]);int ev=atoi(v[7]);ri(strtoull(v[8],0,10));const char*out=v[9];K=c>10?atoi(v[10]):2;n2max=c>11?atoi(v[11]):8;SM=c>12?atoi(v[12]):0;
  N=1;for(int j=0;j<D;j++)N*=L;if(N%32){fprintf(stderr,"L^D must be a multiple of 32\n");return 1;} E=aligned_alloc(64,N*2+64);F=aligned_alloc(64,N*2+64);G=aligned_alloc(64,N*2+64);memset(E,0,N*2);memset(F,0,N*2);H1=aligned_alloc(64,N*2+64);H2=aligned_alloc(64,N*2+64);orb();float*B=malloc(N*4);double P[2048];double base=0;
  FILE*f=fopen(out,"wb");if(!f)return 1;fprintf(f,"dpq D=%d MM=q%d_%d_%d_%d L=%d R=1 M=%d every=%d nav=1 burn=%ld seed=%s ncol=%d cols=t,h,w2,w3,w4",D,kap,NT,NN,SM,L,L,ev,burn,v[8],5+norb);for(int o=0;o<norb;o++){fprintf(f,",P");for(int j=0;j<D;j++)fprintf(f,"%s%d",j?".":"",orbn[o][j]);}fprintf(f,"\n");
  for(long t=1;t<=burn+nme*ev;t++){ minplus(E,F,kap); if(!SM)noise_add(F,E); else {memset(H1,0,N*2);noise_add(H1,H1);for(int q=0;q<SM;q++)smooth();for(long i=0;i<N;i++)E[i]=(int16_t)(F[i]+H1[i]);}
    if(t%16==0){int m=E[0];for(long i=0;i<N;i++)E[i]=(int16_t)(E[i]-m);base+=m;for(long i=0;i<N;i++)F[i]=(int16_t)(F[i]-m);}
    if(t>burn&&(t-burn)%ev==0){double m1=0;for(long i=0;i<N;i++)m1+=F[i];m1/=N;double a2=0,a3=0,a4=0;for(long i=0;i<N;i++){double y=F[i]-m1;B[i]=y;a2+=y*y;a3+=y*y*y;a4+=y*y*y*y;}double o[5]={t,base+m1,a2/N,a3/N,a4/N};fwrite(o,8,5,f);dft(B,P);fwrite(P,8,norb,f);} }
  fclose(f);return 0;}
