// tpoly.c - directed polymer in a random medium at four temperatures with common random numbers (one of them normally T=0).
// h_T(x,t+1) = T ln sum_{y nn x} exp(h_T(y,t)/T) + ln U(x,t+1);  T=0: max.  Periodic L^D, L even; sites of parity t+1 are computed from the parity-t sublattice.
// one 512-bit vector per site: lane = 4*temperature + replica. Observables from the sublattice computed last: moments, block averages (side L/q), Fourier powers; one output file per temperature in the format of rsos.c.
// build: python3 -m ziglang cc -O3 -march=cascadelake -DD=3 tpoly.c -o tp_d3 -lm ; usage: tpoly -L 32 -T 0,.05,.1,.15 -tag t00,t05,t10,t15 -K 6 -n2 36 -burn 3000 -every 50 -n 1000 -tmax 60 -seed 1 -o 'dir/d3m%s_L32_b0.bin'
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#include <immintrin.h>
#ifndef D
#define D 3
#endif
typedef __m512i V; typedef __m512 F;
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static uint64_t mix(uint64_t z){z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;return z^(z>>31);}
static V s0,s1,s2,s3;
static inline V rnd(void){V r=_mm512_add_epi64(_mm512_rol_epi64(_mm512_add_epi64(s0,s3),23),s0),t=_mm512_slli_epi64(s1,17);s2=_mm512_xor_si512(s2,s0);s3=_mm512_xor_si512(s3,s1);s1=_mm512_xor_si512(s1,s2);s0=_mm512_xor_si512(s0,s3);s2=_mm512_xor_si512(s2,t);s3=_mm512_rol_epi64(s3,45);return r;}
#define C1(x) _mm512_set1_ps(x)
static inline F vexp(F x){ x=_mm512_max_ps(x,C1(-80.f)); F n=_mm512_roundscale_ps(_mm512_mul_ps(x,C1(1.44269504f)),8); F r=_mm512_fnmadd_ps(n,C1(0.693145752f),x); r=_mm512_fnmadd_ps(n,C1(1.42860677e-6f),r);
  F p=C1(1.f/720); p=_mm512_fmadd_ps(p,r,C1(1.f/120)); p=_mm512_fmadd_ps(p,r,C1(1.f/24)); p=_mm512_fmadd_ps(p,r,C1(1.f/6)); p=_mm512_fmadd_ps(p,r,C1(.5f)); p=_mm512_fmadd_ps(p,r,C1(1.f)); p=_mm512_fmadd_ps(p,r,C1(1.f)); return _mm512_scalef_ps(p,n); }
static inline F vlog(F s){ F m=_mm512_getmant_ps(s,_MM_MANT_NORM_1_2,_MM_MANT_SIGN_src),e=_mm512_getexp_ps(s); __mmask16 b=_mm512_cmp_ps_mask(m,C1(1.41421356f),_CMP_GT_OQ); m=_mm512_mask_mul_ps(m,b,m,C1(.5f)); e=_mm512_mask_add_ps(e,b,e,C1(1.f));
  F t=_mm512_div_ps(_mm512_sub_ps(m,C1(1.f)),_mm512_add_ps(m,C1(1.f))),u=_mm512_mul_ps(t,t),p=C1(2.f/9); p=_mm512_fmadd_ps(p,u,C1(2.f/7)); p=_mm512_fmadd_ps(p,u,C1(.4f)); p=_mm512_fmadd_ps(p,u,C1(2.f/3)); p=_mm512_fmadd_ps(p,u,C1(2.f)); return _mm512_fmadd_ps(e,C1(0.69314718056f),_mm512_mul_ps(p,t)); }
static int L,K=4,n2max=16; static long N; static float*h; static int32_t*nb,*sl[2]; static long ns[2]; static double Hoff[16]; static F vT,vI;
static void step(int p){ // compute parity p from parity 1-p
  for(long u=0;u<ns[p];u+=4){ F e4=vlog(_mm512_mul_ps(_mm512_add_ps(_mm512_cvtepu32_ps(rnd()),C1(.5f)),C1(2.3283064365e-10f)));
    for(int g=0;g<4;g++){ long i=sl[p][u+g]; const int32_t*b=nb+2*D*i; __m128 q=g==0?_mm512_extractf32x4_ps(e4,0):g==1?_mm512_extractf32x4_ps(e4,1):g==2?_mm512_extractf32x4_ps(e4,2):_mm512_extractf32x4_ps(e4,3); F eta=_mm512_broadcast_f32x4(q);
      F a[2*D],m; m=a[0]=_mm512_load_ps(h+16L*b[0]); for(int j=1;j<2*D;j++){a[j]=_mm512_load_ps(h+16L*b[j]); m=_mm512_max_ps(m,a[j]);}
      F s=_mm512_setzero_ps(); for(int j=0;j<2*D;j++)s=_mm512_add_ps(s,vexp(_mm512_mul_ps(_mm512_sub_ps(a[j],m),vI)));
      _mm512_store_ps(h+16*i,_mm512_add_ps(_mm512_fmadd_ps(vT,vlog(s),m),eta)); } } }
static void recentre(void){ F m=_mm512_load_ps(h+16L*sl[0][0]); for(long i=0;i<N;i++)_mm512_store_ps(h+16*i,_mm512_sub_ps(_mm512_load_ps(h+16*i),m)); float q[16];_mm512_storeu_ps(q,m);for(int r=0;r<16;r++)Hoff[r]+=q[r]; }
static int orb[4096][D],norb=0; static int*om; static double*ow; static long nk; static float*C,*S;
static void setup(void){ int W=2*K+1; nk=K+1;for(int j=1;j<D;j++)nk*=W; om=malloc(nk*sizeof(int));ow=calloc(nk,sizeof(double)); double*cn=calloc(4096,sizeof(double));
  for(long i=0;i<nk;i++){ long r=i; int k[D],a[D],n2=0; for(int j=0;j<D-1;j++){k[j]=(int)(r%W)-K;r/=W;} k[D-1]=(int)r; for(int j=0;j<D;j++){a[j]=abs(k[j]);n2+=a[j]*a[j];} if(!n2||n2>n2max){om[i]=-1;continue;}
    for(int j=1;j<D;j++)for(int q=j;q>0&&a[q]>a[q-1];q--){int t=a[q];a[q]=a[q-1];a[q-1]=t;} int o=0;for(;o<norb;o++)if(!memcmp(orb[o],a,sizeof(a)))break; if(o==norb){if(norb==4096)exit(3);memcpy(orb[norb++],a,sizeof(a));} om[i]=o; ow[i]=k[D-1]>0?2:1; cn[o]+=ow[i]; }
  for(long i=0;i<nk;i++)if(om[i]>=0)ow[i]/=cn[om[i]]; C=malloc(W*L*4);S=malloc(W*L*4);for(int k=-K;k<=K;k++)for(int x=0;x<L;x++){C[(k+K)*L+x]=cos(2*M_PI*k*x/L);S[(k+K)*L+x]=-sin(2*M_PI*k*x/L);} free(cn); }
static int QB[]={2,3,4,6,8,12,16,24},nq=0,Qs[8]; static int32_t*bi[8]; static long nb_[8]; static float*bc[8]; // block tables
static void blocks_setup(void){ for(int a=0;a<8;a++){int q=QB[a]; if(L%q||L/q<2)continue; int c=nq++; Qs[c]=q; long nbk=1;for(int j=0;j<D;j++)nbk*=q; nb_[c]=nbk; bi[c]=malloc(N*4); bc[c]=calloc(2*nbk,4);
    for(long i=0;i<N;i++){long r=i,t=0,m=1;int p=0;for(int j=0;j<D;j++){int x=r%L;r/=L;p+=x;t+=(x/(L/q))*m;m*=q;} bi[c][i]=t; bc[c][(p&1)*nbk+t]+=1;} } }
static void measure(long t,int p,FILE**fo){ int nc=5+3*nq+norb; double*o=calloc((size_t)16*nc,8); F*f=aligned_alloc(64,N*64); long M=ns[p]; double a1[16]={0},a2[16]={0},a3[16]={0},a4[16]={0};
  for(long u=0;u<M;u+=256){F s=_mm512_setzero_ps();for(long v=u;v<u+256&&v<M;v++)s=_mm512_add_ps(s,_mm512_load_ps(h+16L*sl[p][v]));float b[16];_mm512_storeu_ps(b,s);for(int r=0;r<16;r++)a1[r]+=b[r];}
  float mf[16];for(int r=0;r<16;r++){a1[r]/=M;mf[r]=(float)a1[r];} F mv=_mm512_loadu_ps(mf); memset(f,0,N*64);
  for(long u=0;u<M;u+=64){F x2=_mm512_setzero_ps(),x3=x2,x4=x2;for(long v=u;v<u+64&&v<M;v++){long i=sl[p][v];F x=_mm512_sub_ps(_mm512_load_ps(h+16*i),mv);f[i]=x;F y=_mm512_mul_ps(x,x);x2=_mm512_add_ps(x2,y);x3=_mm512_fmadd_ps(y,x,x3);x4=_mm512_fmadd_ps(y,y,x4);} float b[16];_mm512_storeu_ps(b,x2);for(int r=0;r<16;r++)a2[r]+=b[r];_mm512_storeu_ps(b,x3);for(int r=0;r<16;r++)a3[r]+=b[r];_mm512_storeu_ps(b,x4);for(int r=0;r<16;r++)a4[r]+=b[r];}
  for(int r=0;r<16;r++){double*q=o+(size_t)r*nc;q[0]=t;q[1]=Hoff[r]+a1[r];q[2]=a2[r]/M;q[3]=a3[r]/M;q[4]=a4[r]/M;}
  for(int c=0;c<nq;c++){ long B=nb_[c]; F*z=aligned_alloc(64,B*64);memset(z,0,B*64); for(long v=0;v<M;v++){long i=sl[p][v];int k=bi[c][i];z[k]=_mm512_add_ps(z[k],f[i]);} double m2[16]={0},m3[16]={0},m4[16]={0};
    for(long k=0;k<B;k++){float b[16];_mm512_storeu_ps(b,z[k]);double w=1.0/bc[c][p*B+k];for(int r=0;r<16;r++){double y=b[r]*w;m2[r]+=y*y;m3[r]+=y*y*y;m4[r]+=y*y*y*y;}} for(int r=0;r<16;r++){double*q=o+(size_t)r*nc+5+3*c;q[0]=m2[r]/B;q[1]=m3[r]/B;q[2]=m4[r]/B;} free(z); }
  int W=2*K+1; long ba=N/L,nn=K+1; F*re=aligned_alloc(64,nn*ba*64),*im=aligned_alloc(64,nn*ba*64);
  for(int k=0;k<=K;k++)for(long y=0;y<ba;y++){F a=_mm512_setzero_ps(),b=a;for(int x=0;x<L;x++){F v=f[x*ba+y];a=_mm512_fmadd_ps(v,C1(C[(k+K)*L+x]),a);b=_mm512_fmadd_ps(v,C1(S[(k+K)*L+x]),b);}re[k*ba+y]=a;im[k*ba+y]=b;}
  for(int j=D-2;j>=0;j--){ long b2=ba/L; F*r2=aligned_alloc(64,nn*W*b2*64),*i2=aligned_alloc(64,nn*W*b2*64);
    for(long a=0;a<nn;a++)for(int k=0;k<W;k++)for(long y=0;y<b2;y++){F pp=_mm512_setzero_ps(),q=pp;for(int x=0;x<L;x++){F u=re[a*ba+x*b2+y],v=im[a*ba+x*b2+y],c=C1(C[k*L+x]),s=C1(S[k*L+x]);pp=_mm512_fmadd_ps(u,c,pp);pp=_mm512_fnmadd_ps(v,s,pp);q=_mm512_fmadd_ps(v,c,q);q=_mm512_fmadd_ps(u,s,q);}r2[(a*W+k)*b2+y]=pp;i2[(a*W+k)*b2+y]=q;}
    free(re);free(im);re=r2;im=i2;nn*=W;ba=b2; }
  double nrm=1.0/((double)M*M); for(long i=0;i<nk;i++)if(om[i]>=0){float b[16];_mm512_storeu_ps(b,_mm512_fmadd_ps(re[i],re[i],_mm512_mul_ps(im[i],im[i])));for(int r=0;r<16;r++)o[(size_t)r*nc+5+3*nq+om[i]]+=ow[i]*nrm*b[r];}
  free(re);free(im); for(int k=0;k<4;k++)if(fo[k])fwrite(o+(size_t)4*k*nc,8,(size_t)4*nc,fo[k]); free(o);free(f); }
int main(int c,char**v){ long burn=100,nm=100;int ev=2;uint64_t seed=1;const char*out=0;double tm=1e30,TT[4]={0,.05,.1,.15};char tag[4][16]={"t00","t05","t10","t15"};
  for(int i=1;i+1<c;i+=2){ if(!strcmp(v[i],"-L"))L=atoi(v[i+1]);else if(!strcmp(v[i],"-K"))K=atoi(v[i+1]);else if(!strcmp(v[i],"-n2"))n2max=atoi(v[i+1]);else if(!strcmp(v[i],"-burn"))burn=atol(v[i+1]);else if(!strcmp(v[i],"-n"))nm=atol(v[i+1]);else if(!strcmp(v[i],"-every"))ev=atoi(v[i+1]);else if(!strcmp(v[i],"-seed"))seed=strtoull(v[i+1],0,10);else if(!strcmp(v[i],"-tmax"))tm=atof(v[i+1]);else if(!strcmp(v[i],"-o"))out=v[i+1];
    else if(!strcmp(v[i],"-T")){if(sscanf(v[i+1],"%lf,%lf,%lf,%lf",TT,TT+1,TT+2,TT+3)!=4)return 2;} else if(!strcmp(v[i],"-tag")){if(sscanf(v[i+1],"%15[^,],%15[^,],%15[^,],%15[^,]",tag[0],tag[1],tag[2],tag[3])!=4)return 2;} else{fprintf(stderr,"bad option %s\n",v[i]);return 2;} }
  if(L<4||(L&1)||L>=1024||K>L/2-1){fprintf(stderr,"L or K\n");return 2;} N=1;for(int j=0;j<D;j++)N*=L; if((N/2)%4)return 2; h=aligned_alloc(64,N*64);memset(h,0,N*64);nb=malloc(N*2*D*4);sl[0]=malloc(N*4);sl[1]=malloc(N*4);
  for(long i=0;i<N;i++){long r=i,st=1;int p=0;for(int j=0;j<D;j++){int x=r%L;r/=L;p+=x;nb[2*D*i+2*j]=i+((x+1)%L-x)*st;nb[2*D*i+2*j+1]=i+((x+L-1)%L-x)*st;st*=L;}p&=1;sl[p][ns[p]++]=i;}
  float a[16],b[16];for(int k=0;k<16;k++){double t=TT[k/4];a[k]=t;b[k]=t>0?1/t:1e6;} vT=_mm512_loadu_ps(a);vI=_mm512_loadu_ps(b);
  uint64_t base=mix(seed+0x7654321ull)^mix(mix((uint64_t)D*1000+77)+L); uint64_t w[4][8];for(int x=0;x<4;x++)for(int y=0;y<8;y++)w[x][y]=mix(base+=0x9e3779b97f4a7c15ull); s0=_mm512_loadu_si512(w[0]);s1=_mm512_loadu_si512(w[1]);s2=_mm512_loadu_si512(w[2]);s3=_mm512_loadu_si512(w[3]);
  setup();blocks_setup(); FILE*fo[4]={0}; if(out)for(int k=0;k<4;k++){char fn[1024];snprintf(fn,1024,out,tag[k]);fo[k]=fopen(fn,"wb");if(!fo[k])return 4;fprintf(fo[k],"tpoly Q=0 D=%d MM=%s PM=2 L=%d R=4 M=%d every=%d nav=1 burn=%ld seed=%llu T=%g ncol=%d cols=t,h,w2,w3,w4",D,tag[k],L,L,ev,burn,(unsigned long long)(seed*4099),TT[k],5+3*nq+norb);for(int q=0;q<nq;q++)fprintf(fo[k],",b%d_2,b%d_3,b%d_4",Qs[q],Qs[q],Qs[q]);for(int o=0;o<norb;o++){fprintf(fo[k],",P");for(int j=0;j<D;j++)fprintf(fo[k],"%s%d",j?".":"",orb[o][j]);}fprintf(fo[k],"\n");}
  double t0=now(),ts=0; long t=0,k=0; for(;t<burn;t++){step((t+1)&1);if(t%64==0)recentre();} for(;k<nm&&now()-t0<tm;k++){double x=now();for(int e=0;e<ev;e++,t++){step((t+1)&1);if(t%64==0)recentre();}ts+=now()-x;measure(t,t&1,fo);} for(int q=0;q<4;q++)if(fo[q])fclose(fo[q]);
  fprintf(stderr,"tpoly D=%d L=%d T=%g,%g,%g,%g records %ld step %.3g s (%.3g ns per site update and lane) wall %.1f s\n",D,L,TT[0],TT[1],TT[2],TT[3],k,ts/(k*ev),1e9*ts/(k*ev)/(N/2)/16,now()-t0); return 0; }
