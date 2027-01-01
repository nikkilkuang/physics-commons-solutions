// dp.c - zero-temperature directed polymer E(x,t+1) = min_{y nn x} E(y,t) + eps(x,t+1) on a periodic L^D transverse lattice.
// Sites of parity t live at time t: one time step updates one sublattice from the other; one "sweep" = 2 time steps.
// 8-bit energies relative to a running global offset (range checked every step); 64 byte lanes = virtual nodes x replicas.
// Generated from rsos.c by mkdp.py (geometry, DFT and output code are shared).
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#include <pthread.h>
#include <sched.h>
#include <sys/mman.h>
#include <immintrin.h>
#ifndef D
#define D 5
#endif
#define NP 1
#define MM 0
#define LN 64
#define NB (2*(D-1))
typedef __m512i V;
#define INL static inline __attribute__((always_inline))
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}
static void die(const char*m){fprintf(stderr,"FATAL %s\n",m);exit(1);}
// ---------- geometry ----------
static int L,s[D],l[D],q[D],R=1,T=1,n1,tile[D];
static long nrow,str[D];           // str[j]: stride in rows for dims j>=1
static V *A[2];
// ---------- lane permutations ----------
static int ptype[D]; static int sh1[D],sh2[D]; static V mkP[D],mkM[D],ixP[D],ixM[D];
INL V lperm(V v,int j,int dir){ // dir=+1: lane receives data of node n_j+1 ; dir=-1: of node n_j-1
  if(ptype[j]==0) return v;
  if(ptype[j]==1) return _mm512_shuffle_epi8(v,dir>0?ixP[j]:ixM[j]);
  return _mm512_permutexvar_epi64(dir>0?ixP[j]:ixM[j],v);
}
static int node(int lane,int j){return (lane>>q[j])&(s[j]-1);}
static int lg(int x){int k=0;while((1<<k)<x)k++; if((1<<k)!=x)die("split not a power of 2");return k;}
static void setup_lanes(void){
  int e[D],tot=0; for(int j=0;j<D;j++){e[j]=lg(s[j]);tot+=e[j];} if(tot>6)die("too many lanes"); R=1<<(6-tot);
  // assign bit fields: no field of a split dimension may straddle bit 6 ; replica bits go on top
  int eR=6-tot, topfree=6-eR;
  int capA=topfree<4?topfree:4, capB=topfree-capA;
  int best=-1; for(int m=0;m<(1<<D);m++){int a=0,b=0;for(int j=0;j<D;j++){if((m>>j)&1)b+=e[j];else a+=e[j];} if(a==capA&&b==capB){best=m;break;}}
  if(best<0)die("no lane assignment for these splits"); int pa=0,pb=4;
  for(int j=0;j<D;j++){ if((best>>j)&1){q[j]=pb;pb+=e[j];} else {q[j]=pa;pa+=e[j];} }
  for(int j=0;j<D;j++){ if(s[j]==1){ptype[j]=0;continue;}
    if(q[j]<4){ptype[j]=1; int8_t P[64],Mi[64]; for(int b=0;b<64;b++){int bb=b&15,n=(bb>>q[j])&(s[j]-1),base=bb&~((s[j]-1)<<q[j]); P[b]=base|(((n+1)&(s[j]-1))<<q[j]); Mi[b]=base|(((n+s[j]-1)&(s[j]-1))<<q[j]);} ixP[j]=_mm512_loadu_si512(P);ixM[j]=_mm512_loadu_si512(Mi);}
    else {ptype[j]=2; int64_t P[8],Mi[8]; int qq=q[j]-3; for(int w=0;w<8;w++){int n=(w>>qq)&(s[j]-1); int base=w&~((s[j]-1)<<qq); P[w]=base|(((n+1)&(s[j]-1))<<qq); Mi[w]=base|(((n+s[j]-1)&(s[j]-1))<<qq);} ixP[j]=_mm512_loadu_si512(P);ixM[j]=_mm512_loadu_si512(Mi);} }
}
// ---------- rng: 8 x xoshiro256++ ----------
typedef struct{V s0,s1,s2,s3;} RNG;
static uint64_t smx; static uint64_t splitmix(void){uint64_t z=(smx+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;return z^(z>>31);}
static void rng_init(RNG*r){uint64_t a[4][8];for(int k=0;k<8;k++)for(int i=0;i<4;i++)a[i][k]=splitmix();r->s0=_mm512_loadu_si512(a[0]);r->s1=_mm512_loadu_si512(a[1]);r->s2=_mm512_loadu_si512(a[2]);r->s3=_mm512_loadu_si512(a[3]);}
#define RND(r,x) do{V _r=_mm512_add_epi64(_mm512_rol_epi64(_mm512_add_epi64((r).s0,(r).s3),23),(r).s0);V _t=_mm512_slli_epi64((r).s1,17);(r).s2=_mm512_xor_si512((r).s2,(r).s0);(r).s3=_mm512_xor_si512((r).s3,(r).s1);(r).s1=_mm512_xor_si512((r).s1,(r).s2);(r).s0=_mm512_xor_si512((r).s0,(r).s3);(r).s2=_mm512_xor_si512((r).s2,_t);(r).s3=_mm512_rol_epi64((r).s3,45);x=_r;}while(0)
// ---------- update kernel ----------
static V nT1,nT2,subv; static int nmaxe; // noise eps = T1[low nibble]+T2[high nibble]; cshift: global offset subtracted this step
typedef struct{V mn,mx;} EX;
INL void vsite(V*own,const V*opp,const V*const*nb,long i,V x0,RNG*r,V sub,EX*ex){
  V m=_mm512_min_epu8(x0,opp[i]);
#pragma unroll
  for(int j=0;j<NB;j++)m=_mm512_min_epu8(m,nb[j][i]);
  V rn;RND(*r,rn); const V f=_mm512_set1_epi8(15);
  V e=_mm512_add_epi8(_mm512_shuffle_epi8(nT1,_mm512_and_si512(rn,f)),_mm512_shuffle_epi8(nT2,_mm512_and_si512(_mm512_srli_epi16(rn,4),f)));
  m=_mm512_adds_epu8(m,e); m=_mm512_subs_epu8(m,sub); ex->mn=_mm512_min_epu8(ex->mn,m); ex->mx=_mm512_max_epu8(ex->mx,m); own[i]=m;
}
typedef struct{RNG r; EX ex; V*tmp; int id; long x4a,x4b; double *dummy; } TH;
static TH *th;
INL void do_row(TH*t,RNG*r,int c,long row,const int*x,int o,V sub,EX*ex){ // o: offset of the active sites in this row
  V*own=A[c]+row*n1*NP; const V*opp=A[1-c]+row*n1*NP; const V*nb[NB]; V*tp=t->tmp;
  for(int j=1;j<D;j++){
    if(x[j]+1<l[j]) nb[2*(j-1)]=A[1-c]+(row+str[j])*n1*NP; else {const V*sr=A[1-c]+(row-(l[j]-1)*str[j])*n1*NP; if(ptype[j]==0)nb[2*(j-1)]=sr; else{for(int i=0;i<n1*NP;i++)tp[i]=lperm(sr[i],j,1);nb[2*(j-1)]=tp;tp+=n1*NP;}}
    if(x[j]>0) nb[2*(j-1)+1]=A[1-c]+(row-str[j])*n1*NP; else {const V*sr=A[1-c]+(row+(l[j]-1)*str[j])*n1*NP; if(ptype[j]==0)nb[2*(j-1)+1]=sr; else{for(int i=0;i<n1*NP;i++)tp[i]=lperm(sr[i],j,-1);nb[2*(j-1)+1]=tp;tp+=n1*NP;}}
  }
#define XV(k) opp[k]
#define XW(k,dr) lperm(opp[k],0,dr)
  if(o==0){ vsite(own,opp,nb,0,XW(n1-1,-1),r,sub,ex); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),r,sub,ex);}
  else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),r,sub,ex); vsite(own,opp,nb,n1-1,XW(0,1),r,sub,ex);}
}
// one half sweep of sublattice c for the part of the lattice owned by thread t.
// threads own ranges of dimension jp (=D-2); rows are visited tile by tile, the last dimension slowest inside a tile
static int jp;
static void half(TH*t,int c){
  RNG r=t->r; EX ex={_mm512_set1_epi8((char)255),_mm512_setzero_si512()}; V sub=subv; int lo[D],hi[D],a[D],x[D];
  for(int j=1;j<D;j++){lo[j]=0;hi[j]=l[j];} lo[jp]=t->x4a;hi[jp]=t->x4b; if(lo[jp]>=hi[jp])return;
  for(int j=1;j<D;j++)a[j]=lo[j];
  for(;;){
    int e[D]; for(int j=1;j<D;j++){e[j]=a[j]+tile[j];if(e[j]>hi[j])e[j]=hi[j];x[j]=a[j];}
    for(;;){ long row=0;int par=0; for(int j=1;j<D;j++){row+=x[j]*str[j];par+=x[j];} par&=1;
      for(x[1]=a[1];x[1]<e[1];x[1]++,row+=str[1],par^=1){ do_row(t,&r,c,row,x,(c+par)&1,sub,&ex);} x[1]=a[1];
      int j=2;for(;j<D;j++){if(++x[j]<e[j])break;x[j]=a[j];} if(j==D)break; }
    int j=1;for(;j<D;j++){a[j]+=tile[j];if(a[j]<hi[j])break;a[j]=lo[j];} if(j==D)break;
  }
  t->r=r; t->ex=ex;
}
// ---------- reference heights (absolute) ----------
static long long Eoff[64]; static int*rl; static void ref_update(void){} static int gmin,gmax; static int cs[64];
static void step_end(void){ // serial: check the 8-bit range of every replica, choose its offset for the next step
  V a=th[0].ex.mn,b=th[0].ex.mx; for(int k=1;k<T;k++){a=_mm512_min_epu8(a,th[k].ex.mn);b=_mm512_max_epu8(b,th[k].ex.mx);} uint8_t x[64],y[64],sb[64];_mm512_storeu_si512(x,a);_mm512_storeu_si512(y,b); int g=64/R; gmin=255;gmax=0;
  for(int k=0;k<R;k++){ int mn=255,mx=0;for(int i=k*g;i<(k+1)*g;i++){if(x[i]<mn)mn=x[i];if(y[i]>mx)mx=y[i];}
    if(mn<=0||mx>=255)die("8-bit range exceeded"); Eoff[k]+=cs[k]; if(mn<gmin)gmin=mn; if(mx>gmax)gmax=mx; int c=(mn+mx)/2-120; int nmx=mx+nmaxe; if(c<0)c=0; if(c>mn-1)c=mn-1; if(nmx-c>=255)die("8-bit range too small"); cs[k]=c; for(int i=k*g;i<(k+1)*g;i++)sb[i]=c; }
  subv=_mm512_loadu_si512(sb); }
// ---------- measurement ----------
static int M=16,Kmax=4,n2max=16,norb,nq; static int *orbmap; static double *orbw,*orbF; static int orbn[4096][D]; static long nmodes;
static int mb[D],bs; static long mbtot; static int32_t *BA; // BA[(blk)*512+lane]
INL const V* sitep(long row,int x1,int par){return A[(x1+par)&1]+(row*n1+(x1>>1));}
typedef struct{int za,zb; int64_t hist[64][256]; } MJ; static int check_closure=0; static long closure_errors=0; static int shiftv[64];
static void meas_slices(MJ*m){ // sublattice 1 is the active one after a full sweep
  memset(m->hist,0,sizeof(m->hist)); int nb1=mb[0]; int16_t*r16=aligned_alloc(64,(size_t)nb1*128); const V c128=_mm512_set1_epi16(128); int g=64/R; static __thread uint32_t H[4][256];
  for(int z=m->za;z<m->zb;z++){ int x[D]; memset(x,0,sizeof(x)); x[D-1]=z;
    for(;;){ long row=0;int par=0;for(int j=1;j<D;j++){row+=x[j]*str[j];par+=x[j];} par&=1; long bb=0,bm=nb1; for(int j=1;j<D;j++){bb+=bm*(x[j]/bs);bm*=mb[j];} memset(r16,0,(size_t)nb1*128);
      for(int x2=0;x2<l[1];x2++,row+=str[1],par^=1){ const V*w=A[1]+row*n1; int o=(1+par)&1;
        for(int i=0;i<n1;i++){ V v=w[i]; int x1=2*i+o; V*acc=(V*)(r16+(long)(x1/bs)*64); acc[0]=_mm512_add_epi16(acc[0],_mm512_sub_epi16(_mm512_cvtepu8_epi16(_mm512_castsi512_si256(v)),c128)); acc[1]=_mm512_add_epi16(acc[1],_mm512_sub_epi16(_mm512_cvtepu8_epi16(_mm512_extracti64x4_epi64(v,1)),c128)); }
        const uint8_t*p=(const uint8_t*)w; long nn=(long)n1*64;
        if(R==1){ memset(H,0,sizeof(H)); for(long i=0;i<nn;i+=4){H[0][p[i]]++;H[1][p[i+1]]++;H[2][p[i+2]]++;H[3][p[i+3]]++;} for(int e=0;e<256;e++)m->hist[0][e]+=(int64_t)H[0][e]+H[1][e]+H[2][e]+H[3][e]; }
        else for(long i=0;i<nn;i++)m->hist[(i&63)/g][p[i]]++;
        if((x2+1)%bs==0){ long b0=bb+nb1*(long)(x2/bs); for(int b=0;b<nb1;b++){int32_t*dst=BA+(b0+b)*64;const int16_t*sr=r16+(long)b*64; for(int i=0;i<64;i++)dst[i]+=sr[i];} memset(r16,0,(size_t)nb1*128);} }
      int j=2; for(;j<D-1;j++){ if(x[j]+1<l[j])break; x[j]=0; } if(j>=D-1)break; x[j]++; } }
  free(r16);
}
static MJ*mj; static void meas_prepare(void){memset(BA,0,(size_t)mbtot*64*4);}
// ---------- partial DFT of the block field and output ----------
static long *goff,*gbase; static double *cosT,*sinT; static float *Bf; static int ncol; static double *accum; static long nacc=0;
static void setup_orbits(void){ int W=2*Kmax+1; nmodes=Kmax+1; for(int j=1;j<D;j++)nmodes*=W; orbmap=malloc(nmodes*sizeof(int)); norb=0; double *cn=calloc(4096,sizeof(double)); orbF=calloc(4096,sizeof(double));
  for(long i=0;i<nmodes;i++){ long r=i; int k[D]; for(int j=0;j<D-1;j++){k[j]=(int)(r%W)-Kmax;r/=W;} k[D-1]=(int)r; int n2=0,a[D];for(int j=0;j<D;j++){n2+=k[j]*k[j];a[j]=abs(k[j]);} if(n2==0||n2>n2max){orbmap[i]=-1;continue;}
    for(int j=1;j<D;j++)for(int m=j;m>0&&a[m]>a[m-1];m--){int t=a[m];a[m]=a[m-1];a[m-1]=t;}
    int o=0;for(;o<norb;o++)if(!memcmp(orbn[o],a,sizeof(a)))break; if(o==norb){if(norb>=4096)die("norb");memcpy(orbn[norb++],a,sizeof(a)); double F=1;for(int j=0;j<D;j++)if(a[j])F*=sin(M_PI*a[j]/M)/(bs*sin(M_PI*a[j]/(double)(M*bs)));orbF[o]=F*F;}
    orbmap[i]=o;cn[o]+=(k[D-1]>0)?2:1; }
  orbw=malloc(nmodes*sizeof(double)); for(long i=0;i<nmodes;i++)if(orbmap[i]>=0){long r=i;for(int j=0;j<D-1;j++)r/=W;orbw[i]=((r>0)?2.0:1.0)/cn[orbmap[i]]/orbF[orbmap[i]];} else orbw[i]=0; free(cn);
  cosT=malloc(W*M*sizeof(double));sinT=malloc(W*M*sizeof(double)); for(int k=0;k<W;k++)for(int x=0;x<M;x++){double ph=2*M_PI*(k-Kmax)*x/M;cosT[k*M+x]=cos(ph);sinT[k*M+x]=-sin(ph);}
}
static void dft_power(const float*B,double*P){ // B[M^D], x1 fastest ; transforms the slowest dimension first
  int W=2*Kmax+1; long batch=1;for(int j=0;j<D-1;j++)batch*=M; long nk=Kmax+1; float*re=calloc(nk*batch,4),*im=calloc(nk*batch,4);
  for(int k=0;k<=Kmax;k++)for(int x=0;x<M;x++){float c=cosT[(k+Kmax)*M+x],ss=sinT[(k+Kmax)*M+x];const float*b=B+x*batch;float*r=re+k*batch,*i=im+k*batch;for(long y=0;y<batch;y++){r[y]+=c*b[y];i[y]+=ss*b[y];}}
  for(int j=D-2;j>=0;j--){ long nb=batch/M; float*r2=calloc(nk*W*nb,4),*i2=calloc(nk*W*nb,4);
    for(long a=0;a<nk;a++)for(int k=0;k<W;k++){float*r=r2+(a*W+k)*nb,*i=i2+(a*W+k)*nb;for(int x=0;x<M;x++){float c=cosT[k*M+x],ss=sinT[k*M+x];const float*br=re+a*batch+x*nb,*bi=im+a*batch+x*nb;for(long y=0;y<nb;y++){r[y]+=c*br[y]-ss*bi[y];i[y]+=c*bi[y]+ss*br[y];}}}
    free(re);free(im);re=r2;im=i2;nk*=W;batch=nb; }
  for(int o=0;o<norb;o++)P[o]=0; double nrm=pow(M,-2.0*D);
  // array index: slowest k_D, then k_{D-1},...,k_1 fastest ; orbmap uses k_1 fastest too
  for(long i=0;i<nk;i++)if(orbmap[i]>=0)P[orbmap[i]]+=orbw[i]*nrm*((double)re[i]*re[i]+(double)im[i]*im[i]);
  free(re);free(im);
}
static void block_moments(const float*B,int mm,double*o){ long n=1;for(int j=0;j<D;j++)n*=mm; double a=0;for(long i=0;i<n;i++)a+=B[i];a/=n;double x2=0,x3=0,x4=0;for(long i=0;i<n;i++){double y=B[i]-a,y2=y*y;x2+=y2;x3+=y2*y;x4+=y2*y2;}o[0]=x2/n;o[1]=x3/n;o[2]=x4/n;}
static void coarsen(const float*B,int mm,float*C){ // average 2^D cells: halve one dimension at a time (x1 fastest)
  int h=mm/2; long N=1;for(int j=0;j<D;j++)N*=mm; float*a=malloc(N*4/2+4); const float*src=B; long in=1; long out_=N; float*w=0;
  for(int j=0;j<D;j++){ out_/=mm; float*dst=(j==D-1)?C:(j==0?a:(w=malloc(in*h*out_*4+4))); // layout: [outer out_][mm][inner in] -> [outer][h][inner]
    for(long o=0;o<out_;o++)for(int x=0;x<h;x++){const float*p=src+(o*mm+2*x)*in,*g=p+in;float*r=dst+(o*h+x)*in;for(long i=0;i<in;i++)r[i]=0.5f*(p[i]+g[i]);}
    if(j>0)free((void*)src); src=dst; in*=h; } }
static void meas_finish(long t,FILE*fo,int nav){
  int nn=64/R; double Vd=pow(L,D)/2; long nbl=1;for(int j=0;j<D;j++)nbl*=M; double ibv=2*pow(bs,-D); double*o=malloc(ncol*sizeof(double)); float*C1=malloc(nbl*4),*C2=malloc(nbl*4);
  for(int k=0;k<R;k++){ double s1=0,e2=0,e3=0,e4=0; double hh[256]; for(int e=0;e<256;e++){hh[e]=0;for(int q_=0;q_<T;q_++)if(mj[q_].zb>mj[q_].za)hh[e]+=mj[q_].hist[k][e]; double u=e-128.0; s1+=hh[e]*u;e2+=hh[e]*u*u;e3+=hh[e]*u*u*u;e4+=hh[e]*u*u*u*u;} double cn=0;for(int e=0;e<256;e++)cn+=hh[e]; if(cn!=Vd)die("count"); double m1=s1/Vd; e2/=Vd;e3/=Vd;e4/=Vd;
    if(bs>1){ for(long b=0;b<mbtot;b++){const int32_t*w=BA+b*64;float*dst=Bf+goff[b];for(int c=0;c<nn;c++){int lane=c|rl[k];dst[gbase[lane]]=(float)(w[lane]*ibv-m1);}} }
    else { for(long b=0;b<mbtot;b++){long r=b;int p=0;for(int j=0;j<D;j++){p+=r%mb[j];r/=mb[j];} const int32_t*w=BA+b*64;float*dst=Bf+goff[b];for(int c=0;c<nn;c++){int lane=c|rl[k];dst[gbase[lane]]=(p&1)?(float)(2*(w[lane]-m1)):0.f;}} }
    int c=0; o[c++]=t; o[c++]=(double)Eoff[k]+m1+128; o[c++]=e2-m1*m1; o[c++]=e3-3*m1*e2+2*m1*m1*m1; o[c++]=e4-4*m1*e3+6*m1*m1*e2-3*m1*m1*m1*m1;
    int mm=M; float*cur=Bf; for(int iq=0;iq<nq;iq++){block_moments(cur,mm,o+c);c+=3; if(iq+1<nq){float*nx=(iq&1)?C2:C1;coarsen(cur,mm,nx);cur=nx;mm/=2;}}
    dft_power(Bf,o+c);c+=norb; if(c!=ncol)die("ncol");
    for(int i=0;i<ncol;i++)accum[k*ncol+i]+=o[i]; }
  if(++nacc==nav){for(long i=0;i<(long)R*ncol;i++)accum[i]/=nav; if(fo){fwrite(accum,8,(size_t)R*ncol,fo);fflush(fo);} memset(accum,0,(size_t)R*ncol*8);nacc=0;}
  free(o);free(C1);free(C2);
}
// ---------- threads ----------
static pthread_barrier_t bar; static volatile int cmd; static volatile long nsw;
static void sweeps(TH*t,long n){ for(long i=0;i<n;i++){ for(int c=0;c<2;c++){ half(t,c); if(T>1)pthread_barrier_wait(&bar); if(t->id==0)step_end(); if(T>1)pthread_barrier_wait(&bar);} } if(T>1)pthread_barrier_wait(&bar);}
static void*worker(void*a){TH*t=a; for(;;){pthread_barrier_wait(&bar); if(cmd==0)return 0; if(cmd==1)sweeps(t,nsw); else if(cmd==2){meas_slices(&mj[t->id]);pthread_barrier_wait(&bar);} else if(cmd==3){ // first touch
   for(int c=0;c<2;c++)for(long z=0;z<l[D-1];z++)for(long y=t->x4a;y<t->x4b;y++){long r0=z*str[D-1]+y*str[jp];memset((void*)(A[c]+r0*n1*NP),0,(size_t)str[jp]*n1*NP*64);} pthread_barrier_wait(&bar);} }}
static void run(int c,long n){ cmd=c;nsw=n; if(T>1)pthread_barrier_wait(&bar); if(c==1)sweeps(th,n); else if(c==2){meas_slices(&mj[0]);if(T>1)pthread_barrier_wait(&bar);} else if(c==3){
   for(int cc=0;cc<2;cc++)for(long z=0;z<l[D-1];z++)for(long y=th->x4a;y<th->x4b;y++){long r0=z*str[D-1]+y*str[jp];memset((void*)(A[cc]+r0*n1*NP),0,(size_t)str[jp]*n1*NP*64);} if(T>1)pthread_barrier_wait(&bar);} }
int main(int argc,char**argv){
  long nburn=100,nmeas=100;int every=1,nav=1;uint64_t seed=1;const char*out=0;double tmax=1e30; for(int j=0;j<D;j++){s[j]=1;tile[j]=1<<30;} int node_=-1,noise=1; 
  for(int i=1;i<argc;i++){ char*a=argv[i]; char*v=(i+1<argc)?argv[i+1]:0;
    if(!strcmp(a,"-L"))L=atoi(v),i++; else if(!strcmp(a,"-s")){int j=0;for(char*p=strtok(v,",");p&&j<D;p=strtok(0,","))s[j++]=atoi(p);i++;} else if(!strcmp(a,"-tile")){int j=0;for(char*p=strtok(v,",");p&&j<D;p=strtok(0,",")){int q_=atoi(p);tile[j++]=q_>0?q_:(1<<30);}i++;}
    else if(!strcmp(a,"-T"))T=atoi(v),i++; else if(!strcmp(a,"-burn"))nburn=atol(v),i++; else if(!strcmp(a,"-n"))nmeas=atol(v),i++; else if(!strcmp(a,"-every"))every=atoi(v),i++; else if(!strcmp(a,"-nav"))nav=atoi(v),i++;
    else if(!strcmp(a,"-seed"))seed=strtoull(v,0,10),i++; else if(!strcmp(a,"-o"))out=v,i++; else if(!strcmp(a,"-M"))M=atoi(v),i++; else if(!strcmp(a,"-K"))Kmax=atoi(v),i++; else if(!strcmp(a,"-n2"))n2max=atoi(v),i++; else if(!strcmp(a,"-tmax"))tmax=atof(v),i++; else if(!strcmp(a,"-noise"))noise=atoi(v),i++; else if(!strcmp(a,"-check"))check_closure=1; else if(!strcmp(a,"-numa"))node_=atoi(v),i++; else die(a); }
  if(node_>=0){cpu_set_t cs;CPU_ZERO(&cs);for(int c=0;c<96;c++)if(((c/24)&1)==node_)CPU_SET(c,&cs);sched_setaffinity(0,sizeof(cs),&cs);}
  {int8_t a[64],b[64];int m1_=0,m2_=0; for(int i=0;i<16;i++){int x=0,y=0; switch(noise){case 0:x=i;break;case 1:x=i;y=(i&1)*16;break;case 2:x=i;y=(i&3)*16;break;case 3:x=i;y=i;break;case 4:x=i&7;y=0;break;case 5:x=(i>0);y=0;break;case 6:{static const int e1[16]={0,0,0,0,0,0,0,0,1,1,1,1,2,2,3,4};x=e1[i];y=0;break;} default:die("noise");} if(x>m1_)m1_=x;if(y>m2_)m2_=y; for(int k=0;k<4;k++){a[16*k+i]=x;b[16*k+i]=y;}} nT1=_mm512_loadu_si512(a);nT2=_mm512_loadu_si512(b);nmaxe=m1_+m2_;}
  nrow=1;for(int j=0;j<D;j++){if(L%s[j])die("L%s");l[j]=L/s[j];if(l[j]&1)die("odd local size");if(j){str[j]=nrow;nrow*=l[j];}} n1=l[0]/2; setup_lanes(); jp=D-2; if(jp<1)jp=1;
  if(T>l[jp])die("too many threads"); if(L%M)die("L%M"); bs=L/M; mbtot=1;for(int j=0;j<D;j++){if(M%s[j])die("M%s");mb[j]=M/s[j];mbtot*=mb[j];} if(Kmax>=M/2)Kmax=M/2-1; nq=0;for(int m=M;m>=2;m/=2){nq++;if(m&1)break;} // coarsen while even
  {int m=M;nq=1;while(m%2==0&&m/2>=2){m/=2;nq++;}}
  size_t bytes=(size_t)nrow*n1*NP*64; for(int c=0;c<2;c++){A[c]=aligned_alloc(2<<20,(bytes+(2<<20)-1)/(2<<20)*(2<<20));if(!A[c])die("alloc"); madvise(A[c],(bytes+(2<<20)-1)/(2<<20)*(2<<20),MADV_HUGEPAGE);}
  BA=aligned_alloc(64,(size_t)mbtot*64*4); {long n=1;for(int j=0;j<D;j++)n*=M;Bf=malloc(n*4);} rl=malloc(R*sizeof(int)); for(int k=0;k<R;k++)rl[k]=k*(64/R);
  goff=malloc(mbtot*sizeof(long));gbase=malloc(64*sizeof(long)); {long gs[D],st=1;for(int j=0;j<D;j++){gs[j]=st;st*=M;} for(long b=0;b<mbtot;b++){long r=b,g=0;for(int j=0;j<D;j++){g+=gs[j]*(r%mb[j]);r/=mb[j];}goff[b]=g;} for(int a=0;a<64;a++){long g=0;for(int j=0;j<D;j++)g+=gs[j]*node(a,j)*mb[j];gbase[a]=g;}}
  setup_orbits(); ncol=5+3*nq+norb; accum=calloc((size_t)R*ncol,8); smx=seed*0x9e3779b97f4a7c15ull+D*1000003ull+L*7919ull+MM*104729ull; th=aligned_alloc(64,sizeof(TH)*T); mj=aligned_alloc(64,sizeof(MJ)*T);
  for(int k=0;k<T;k++){th[k].id=k;rng_init(&th[k].r);th[k].tmp=aligned_alloc(64,(size_t)(NB+2)*n1*NP*64+64);th[k].x4a=(long)l[jp]*k/T;th[k].x4b=(long)l[jp]*(k+1)/T; mj[k].za=(long)l[D-1]*k/T;mj[k].zb=(long)l[D-1]*(k+1)/T;}
  pthread_t*h=malloc(sizeof(pthread_t)*T); if(T>1){pthread_barrier_init(&bar,0,T);for(int k=1;k<T;k++)pthread_create(h+k,0,worker,th+k);}
  run(3,0); for(int k=0;k<64;k++){Eoff[k]=0;cs[k]=0;}subv=_mm512_setzero_si512();for(int c=0;c<2;c++)for(long i=0;i<(long)(nrow*n1);i++)A[c][i]=_mm512_set1_epi8(60); FILE*fo=0; if(out){fo=fopen(out,"wb");if(!fo)die("open out"); char hd[65536];int p=sprintf(hd,"dp D=%d noise=%d L=%d R=%d M=%d every=%d nav=%d burn=%ld seed=%llu ncol=%d cols=t,h,w2,w3,w4",D,noise,L,R,M,every,nav,nburn,(unsigned long long)seed,ncol); {int m=M;for(int i=0;i<nq;i++){p+=sprintf(hd+p,",b%d_2,b%d_3,b%d_4",m,m,m);m/=2;}} for(int o=0;o<norb;o++){p+=sprintf(hd+p,",P");for(int j=0;j<D;j++)p+=sprintf(hd+p,"%s%d",j?".":"",orbn[o][j]);} p+=sprintf(hd+p,"\n");fwrite(hd,1,p,fo);}
  double t0=now(); long t=0; if(nburn>0){run(1,nburn);t+=nburn;} double t1=now(),tm=0,ts=0; long done=0;
  for(long m=0;m<nmeas;m++){ double a=now(); run(1,every);t+=every; double b=now(); meas_prepare();run(2,0);meas_finish(t,fo,nav); double c=now(); ts+=b-a;tm+=c-b; done++; if(c-t0>tmax)break; }
  double Vv=pow(L,D)*R; fprintf(stderr,"DP D=%d noise=%d L=%d R=%d T=%d s=%d,%d,.. mem=%.2fGB burn %.2fs; %ld meas; sweep %.4g s (%.4g ns/site), meas %.4g s; range=[%d,%d]\n",D,noise,L,R,T,s[0],s[1],2*bytes/1e9,t1-t0,done,ts/(done*every),1e9*ts/(done*every)/Vv,tm/done,gmin,gmax);
  if(T>1){cmd=0;pthread_barrier_wait(&bar);for(int k=1;k<T;k++)pthread_join(h[k],0);} if(fo)fclose(fo); return closure_errors?2:0; }
