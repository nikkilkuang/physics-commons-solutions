// rsos_ev.c = rsos.c + evaporation (option -DEV=k): a site that is attempted for removal (probability 2^-k) goes down by one unit (m=0: by 2 at a local maximum) if the restriction allows it. Growth attempts keep probability 1/2; for m=1 the two attempts exclude each other.
// Mean height and velocity are NOT valid with evaporation (heights are stored modulo 4). EV=0: pure growth.
// rsos_evdyn.c (generated from rsos_ev.c: time correlations of the low modes)
// rsos.c - bit-packed restricted solid-on-solid growth in D dimensions, |dh|<=MM, periodic L^D.
// Dynamics: even sublattice then odd sublattice (one sweep); every site of the active sublattice is attempted with
// probability 1/2 and grows by one unit if the restriction |h_i-h_j|<=MM stays satisfied for all 2D neighbours.
// Data layout: the 512 bit lanes of a vector are "virtual nodes": sub-boxes of size l[j]=L/s[j], times R independent replicas.
// MM=0 selects the single-step model: |h_i-h_j|=1 for all neighbours, a local minimum grows by 2 (1 bit per site, h=2a+parity mod 4).
// Heights are stored modulo 4 (MM=1, Gray code, 2 planes) or modulo 8 (MM=2,3, binary, 3 planes).
// SEEDS: generator lanes are filled with consecutive splitmix64 outputs starting at 'seed', so seeds of independent runs must differ by more than 32*T (spacing 4099 is used); seed and seed+4 give correlated runs.
// Build: zig cc -O3 -march=cascadelake -DD=5 -DMM=1 rsos.c -o rsos_d5m1 -lm -lpthread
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
#ifndef MM
#define MM 1
#endif
#if MM==0
#define NH 1
#elif MM==1
#define NH 2
#else
#define NH 3
#endif
#ifdef FLG
#define NP (NH+1) // height planes + flag plane
#else
#define NP NH
#endif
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
  if(ptype[j]==1){
    if(dir>0) return _mm512_ternarylogic_epi64(mkP[j],_mm512_srl_epi64(v,_mm_cvtsi32_si128(sh1[j])),_mm512_sll_epi64(v,_mm_cvtsi32_si128(sh2[j])),0xCA);
    return _mm512_ternarylogic_epi64(mkM[j],_mm512_sll_epi64(v,_mm_cvtsi32_si128(sh1[j])),_mm512_srl_epi64(v,_mm_cvtsi32_si128(sh2[j])),0xCA);
  }
  return _mm512_permutexvar_epi64(dir>0?ixP[j]:ixM[j],v);
}
static int node(int lane,int j){return (lane>>q[j])&(s[j]-1);}
static int lg(int x){int k=0;while((1<<k)<x)k++; if((1<<k)!=x)die("split not a power of 2");return k;}
static void setup_lanes(void){
  int e[D],tot=0; for(int j=0;j<D;j++){e[j]=lg(s[j]);tot+=e[j];} if(tot>9)die("too many lanes"); R=1<<(9-tot);
  // assign bit fields: no field of a split dimension may straddle bit 6 ; replica bits go on top
  int eR=9-tot, topfree=9-eR; // usable lane bits 0..topfree-1
  int capA=topfree<6?topfree:6, capB=topfree-capA; // group A bits [0,capA), group B bits [6,6+capB)
  int best=-1; for(int m=0;m<(1<<D);m++){int a=0,b=0;for(int j=0;j<D;j++){if((m>>j)&1)b+=e[j];else a+=e[j];} if(a==capA&&b==capB){best=m;break;}}
  if(best<0)die("no lane assignment for these splits"); int pa=0,pb=6;
  for(int j=0;j<D;j++){ if((best>>j)&1){q[j]=pb;pb+=e[j];} else {q[j]=pa;pa+=e[j];} }
  for(int j=0;j<D;j++){ if(s[j]==1){ptype[j]=0;continue;}
    if(q[j]<6){ptype[j]=1;sh1[j]=1<<q[j];sh2[j]=(s[j]-1)<<q[j]; uint64_t p=0,m=0; for(int b=0;b<64;b++){int n=(b>>q[j])&(s[j]-1); if(n<=s[j]-2)p|=1ull<<b; if(n>=1)m|=1ull<<b;} mkP[j]=_mm512_set1_epi64(p);mkM[j]=_mm512_set1_epi64(m);}
    else {ptype[j]=2; int64_t P[8],M[8]; int qq=q[j]-6; for(int w=0;w<8;w++){int n=(w>>qq)&(s[j]-1); int base=w&~((s[j]-1)<<qq); P[w]=base|(((n+1)&(s[j]-1))<<qq); M[w]=base|(((n+s[j]-1)&(s[j]-1))<<qq);} ixP[j]=_mm512_loadu_si512(P);ixM[j]=_mm512_loadu_si512(M);} }
}
// ---------- rng: 8 x xoshiro256++ ----------
typedef struct{V s0,s1,s2,s3;} RNG;
static uint64_t smx; static uint64_t splitmix(void){uint64_t z=(smx+=0x9e3779b97f4a7c15ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;return z^(z>>31);}
static void rng_init(RNG*r){uint64_t a[4][8];for(int k=0;k<8;k++)for(int i=0;i<4;i++)a[i][k]=splitmix();r->s0=_mm512_loadu_si512(a[0]);r->s1=_mm512_loadu_si512(a[1]);r->s2=_mm512_loadu_si512(a[2]);r->s3=_mm512_loadu_si512(a[3]);}
#define RND(r,x) do{V _r=_mm512_add_epi64(_mm512_rol_epi64(_mm512_add_epi64((r).s0,(r).s3),23),(r).s0);V _t=_mm512_slli_epi64((r).s1,17);(r).s2=_mm512_xor_si512((r).s2,(r).s0);(r).s3=_mm512_xor_si512((r).s3,(r).s1);(r).s1=_mm512_xor_si512((r).s1,(r).s2);(r).s0=_mm512_xor_si512((r).s0,(r).s3);(r).s2=_mm512_xor_si512((r).s2,_t);(r).s3=_mm512_rol_epi64((r).s3,45);x=_r;}while(0)
#ifdef HASHRNG // debug: random bits are a hash of (site vector, half-step, lane word); any valid update order must give identical configurations
static __thread uint64_t hk_step; static __thread long hk_row;
#undef RND
#define RND(r,x) do{V _k=_mm512_add_epi64(_mm512_set1_epi64((long long)(((uint64_t)__COUNTER__<<57)^(hk_step<<36)^((uint64_t)(hk_row*n1+i)<<3))),_mm512_set_epi64(7,6,5,4,3,2,1,0));_k=_mm512_mullo_epi64(_k,_mm512_set1_epi64(0x9e3779b97f4a7c15ull));_k=_mm512_mullo_epi64(_mm512_xor_si512(_k,_mm512_srli_epi64(_k,30)),_mm512_set1_epi64(0xbf58476d1ce4e5b9ull));_k=_mm512_mullo_epi64(_mm512_xor_si512(_k,_mm512_srli_epi64(_k,27)),_mm512_set1_epi64(0x94d049bb133111ebull));x=_mm512_xor_si512(_k,_mm512_srli_epi64(_k,31));}while(0)
#endif
#ifndef PM
#define PM 2
#endif
#if PM==2
#define RNDP(r,x) RND(r,x)
#elif PM==1
#define RNDP(r,x) do{V _y;RND(r,x);RND(r,_y);x=_mm512_and_si512(x,_y);}while(0)
#elif PM==3
#define RNDP(r,x) do{V _y;RND(r,x);RND(r,_y);x=_mm512_or_si512(x,_y);}while(0)
#elif PM==7
#define RNDP(r,x) do{V _y,_z;RND(r,x);RND(r,_y);RND(r,_z);x=_mm512_ternarylogic_epi64(x,_y,_z,0xFE);}while(0)
#endif
#ifdef FLG
#define EPAR ,V en
#define FGATE(rn,f) rn=_mm512_ternarylogic_epi64(rn,f,en,0xB0) // rn & (~f | en)
#if FLG==1
#define FDRAW(x) RND(*r,x)
#elif FLG==2
#define FDRAW(x) do{V _u;RND(*r,x);RND(*r,_u);x=_mm512_and_si512(x,_u);}while(0)
#else
#define FDRAW(x) do{V _u,_w;RND(*r,x);RND(*r,_u);RND(*r,_w);x=_mm512_ternarylogic_epi64(x,_u,_w,0x80);}while(0)
#endif
#define FNEW(gr,f) do{V _f;FDRAW(_f);f=_mm512_ternarylogic_epi64(gr,_f,f,0xCA);}while(0) // gr ? new : old
#else
#define EPAR
#define FGATE(rn,f)
#define FNEW(gr,f)
#endif
// ---------- update kernel ----------
#ifndef EV
#define EV 0
#endif
#if EV>0
#if EV==1
#define RDN1(r,x) x=_mm512_set1_epi64(-1)
#elif EV==2
#define RDN1(r,x) RND(r,x)
#elif EV==3
#define RDN1(r,x) do{V _y;RND(r,x);RND(r,_y);x=_mm512_and_si512(x,_y);}while(0)
#elif EV==4
#define RDN1(r,x) do{V _y,_z;RND(r,x);RND(r,_y);RND(r,_z);x=_mm512_ternarylogic_epi64(x,_y,_z,0x80);}while(0)
#elif EV==5
#define RDN1(r,x) do{V _y,_z,_u;RND(r,x);RND(r,_y);RND(r,_z);RND(r,_u);x=_mm512_and_si512(_u,_mm512_ternarylogic_epi64(x,_y,_z,0x80));}while(0)
#elif EV==6
#define RDN1(r,x) do{V _y,_z,_u,_v;RND(r,x);RND(r,_y);RND(r,_z);RND(r,_u);RND(r,_v);x=_mm512_ternarylogic_epi64(_v,_u,_mm512_ternarylogic_epi64(x,_y,_z,0x80),0x80);}while(0)
#elif EV==7
#define RDN1(r,x) do{V _y,_z,_u,_v,_w;RND(r,x);RND(r,_y);RND(r,_z);RND(r,_u);RND(r,_v);RND(r,_w);x=_mm512_and_si512(_mm512_ternarylogic_epi64(_v,_u,_w,0x80),_mm512_ternarylogic_epi64(x,_y,_z,0x80));}while(0)
#elif EV==8
#define RDN1(r,x) do{V _y,_z,_u,_v,_w,_q;RND(r,x);RND(r,_y);RND(r,_z);RND(r,_u);RND(r,_v);RND(r,_w);RND(r,_q);x=_mm512_ternarylogic_epi64(_q,_mm512_ternarylogic_epi64(_v,_u,_w,0x80),_mm512_ternarylogic_epi64(x,_y,_z,0x80),0x80);}while(0)
#endif
#endif
#if MM==0
INL void vsite(V*own,const V*opp,const V*const*nb,long i,V x0,RNG*r,V flip EPAR){ // ok = AND_j (b_j ^ a ^ flip), flip=~0 on the even sublattice
  V a=own[NP*i],t=_mm512_xor_si512(a,flip); V ok=_mm512_xor_si512(x0,t); ok=_mm512_ternarylogic_epi64(ok,opp[NP*i],t,0x60);
#pragma unroll
  for(int j=0;j<NB;j++)ok=_mm512_ternarylogic_epi64(ok,nb[j][NP*i],t,0x60); // ok & (b^t)
  V rn;RNDP(*r,rn); FGATE(rn,own[NP*i+1]); V gr=_mm512_and_si512(ok,rn);
#if EV>0
  V any=_mm512_xor_si512(x0,t); any=_mm512_ternarylogic_epi64(any,opp[NP*i],t,0xF6); // any | (b^t): some neighbour is higher
#pragma unroll
  for(int j=0;j<NB;j++)any=_mm512_ternarylogic_epi64(any,nb[j][NP*i],t,0xF6);
  V rd;RDN1(*r,rd); gr=_mm512_or_si512(gr,_mm512_andnot_si512(any,_mm512_andnot_si512(rn,rd))); // local maximum goes down by 2 = the same flip modulo 4
#endif
 own[NP*i]=_mm512_xor_si512(a,gr); FNEW(gr,own[NP*i+1]);
}
#elif MM==1
#define NBR(P0,P1) do{d0=_mm512_ternarylogic_epi64(d0,P0,g0,0xF6);d1=_mm512_ternarylogic_epi64(d1,P1,g1,0xF6);}while(0) // d |= p^g
INL void vsite(V*own,const V*opp,const V*const*nb,long i,V x0,V x1,RNG*r EPAR){
  V g0=own[NP*i],g1=own[NP*i+1]; V d0=_mm512_xor_si512(x0,g0),d1=_mm512_xor_si512(x1,g1);
  NBR(opp[NP*i],opp[NP*i+1]);
#pragma unroll
  for(int j=0;j<NB;j++)NBR(nb[j][NP*i],nb[j][NP*i+1]);
  V ne=_mm512_xor_si512(g0,g1);                    // ne=0 -> a neighbour one below differs in plane 1, else in plane 0
  V bl=_mm512_ternarylogic_epi64(ne,d0,d1,0xCA);   // ne?d0:d1
  V rn;RNDP(*r,rn); FGATE(rn,own[NP*i+2]); V gr=_mm512_andnot_si512(bl,rn); FNEW(gr,own[NP*i+2]);
#if EV>0
  V bd=_mm512_ternarylogic_epi64(ne,d1,d0,0xCA); // ne?d1:d0 : a neighbour one above blocks the removal
  V rd;RDN1(*r,rd); V gd=_mm512_andnot_si512(bd,_mm512_andnot_si512(rn,rd));
  V f0=_mm512_ternarylogic_epi64(ne,gd,gr,0xCA),f1=_mm512_ternarylogic_epi64(ne,gr,gd,0xCA); // up: ne=0 flips plane 0, ne=1 plane 1; down: the opposite
  own[NP*i]=_mm512_xor_si512(g0,f0); own[NP*i+1]=_mm512_xor_si512(g1,f1);
#else
  own[NP*i]=_mm512_ternarylogic_epi64(g0,gr,ne,0xB4);  // g0 ^ (gr & ~ne)
  own[NP*i+1]=_mm512_ternarylogic_epi64(g1,gr,ne,0x78);// g1 ^ (gr & ne)
#endif
}
#else
#define NBR3(P0,P1,P2) do{V u=_mm512_xor_si512(P0,c0);u=_mm512_ternarylogic_epi64(u,P1,c1,0xF6);u=_mm512_ternarylogic_epi64(u,P2,c2,0xF6);ok=_mm512_and_si512(ok,u);}while(0)
INL void vsite(V*own,const V*opp,const V*const*nb,long i,V x0,V x1,V x2,RNG*r EPAR){
  V a0=own[NP*i],a1=own[NP*i+1],a2=own[NP*i+2],one=_mm512_set1_epi64(-1),c0,c1,c2;
#if MM==3   // c=a-3 mod 8
  c0=_mm512_xor_si512(a0,one);c1=_mm512_xor_si512(a1,a0);c2=_mm512_ternarylogic_epi64(a2,a1,a0,0x87); // ~(a2^(a1&a0))
#elif MM==2 // c=a-2 mod 8
  c0=a0;c1=_mm512_xor_si512(a1,one);c2=_mm512_ternarylogic_epi64(a2,a1,a1,0xC3); // ~(a2^a1)
#endif
  V ok=one; NBR3(x0,x1,x2); NBR3(opp[NP*i],opp[NP*i+1],opp[NP*i+2]);
#pragma unroll
  for(int j=0;j<NB;j++)NBR3(nb[j][NP*i],nb[j][NP*i+1],nb[j][NP*i+2]);
  V rn;RNDP(*r,rn); FGATE(rn,own[NP*i+3]); V g=_mm512_and_si512(ok,rn); FNEW(g,own[NP*i+3]);
  own[NP*i]=_mm512_xor_si512(a0,g); own[NP*i+1]=_mm512_ternarylogic_epi64(a1,g,a0,0x78); own[NP*i+2]=_mm512_xor_si512(a2,_mm512_ternarylogic_epi64(g,a0,a1,0x80));
}
#endif
typedef struct{RNG r; V*tmp; int id; long x4a,x4b; int en; double *dummy; } TH;
static TH *th;
INL void do_row(TH*t,RNG*r,int c,long row,const int*x,int o){ // o: offset of the active sites in this row
#ifdef HASHRNG
  hk_row=row;
#endif
  V*own=A[c]+row*n1*NP; const V*opp=A[1-c]+row*n1*NP; const V*nb[NB]; V*tp=t->tmp;
  for(int j=1;j<D;j++){
    if(x[j]+1<l[j]) nb[2*(j-1)]=A[1-c]+(row+str[j])*n1*NP; else {const V*sr=A[1-c]+(row-(l[j]-1)*str[j])*n1*NP; if(ptype[j]==0)nb[2*(j-1)]=sr; else{for(int i=0;i<n1*NP;i++)tp[i]=lperm(sr[i],j,1);nb[2*(j-1)]=tp;tp+=n1*NP;}}
    if(x[j]>0) nb[2*(j-1)+1]=A[1-c]+(row-str[j])*n1*NP; else {const V*sr=A[1-c]+(row+(l[j]-1)*str[j])*n1*NP; if(ptype[j]==0)nb[2*(j-1)+1]=sr; else{for(int i=0;i<n1*NP;i++)tp[i]=lperm(sr[i],j,-1);nb[2*(j-1)+1]=tp;tp+=n1*NP;}}
  }
#ifdef FLG
  const V en=_mm512_set1_epi64(t->en?-1:0);
#define EARG ,en
#else
#define EARG
#endif
#if NH==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#define XV(k) opp[NP*(k)]
#define XW(k,dr) lperm(opp[NP*(k)],0,dr)
#define RA r,flip EARG
#elif NH==2
#define XV(k) opp[NP*(k)],opp[NP*(k)+1]
#define XW(k,dr) lperm(opp[NP*(k)],0,dr),lperm(opp[NP*(k)+1],0,dr)
#else
#define XV(k) opp[NP*(k)],opp[NP*(k)+1],opp[NP*(k)+2]
#define XW(k,dr) lperm(opp[NP*(k)],0,dr),lperm(opp[NP*(k)+1],0,dr),lperm(opp[NP*(k)+2],0,dr)
#endif
#ifndef RA
#define RA r EARG
#endif
  if(o==0){ vsite(own,opp,nb,0,XW(n1-1,-1),RA); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),RA);}
  else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),RA); vsite(own,opp,nb,n1-1,XW(0,1),RA);}
}

// ---------- run of rows along x_2 with precomputed neighbour pointers, and skewed 2D tiles in (x_{D-1},x_D) ----------
static int TW=0,THK=1;
INL void do_run(TH*t,RNG*r,int c,long row0,const int*x,int xa,int xb,int o0){
  const long w=(long)n1*NP; const long q0=row0+xa,m=(long)(xb-xa)*w; V*own=A[c]+q0*w; const V*opp=A[1-c]+q0*w; const V*nb[NB]; V*tp=t->tmp+2*w;
  for(int j=2;j<D;j++){
    if(x[j]+1<l[j]) nb[2*(j-1)]=A[1-c]+(q0+str[j])*w; else {const V*sr=A[1-c]+(q0-(l[j]-1)*str[j])*w; if(ptype[j]==0)nb[2*(j-1)]=sr; else{for(long i=0;i<m;i++)tp[i]=lperm(sr[i],j,1);nb[2*(j-1)]=tp;tp+=m;}}
    if(x[j]>0) nb[2*(j-1)+1]=A[1-c]+(q0-str[j])*w; else {const V*sr=A[1-c]+(q0+(l[j]-1)*str[j])*w; if(ptype[j]==0)nb[2*(j-1)+1]=sr; else{for(long i=0;i<m;i++)tp[i]=lperm(sr[i],j,-1);nb[2*(j-1)+1]=tp;tp+=m;}}
  }
#ifdef FLG
  const V en=_mm512_set1_epi64(t->en?-1:0);
#endif
#if NH==1
  V flip=_mm512_set1_epi64(c==0?-1:0);
#endif
  for(int y=xa;y<xb;y++){
#ifdef HASHRNG
    hk_row=row0+y;
#endif
    if(y+1<l[1])nb[0]=opp+w; else {const V*sr=opp-(l[1]-1)*w; if(ptype[1]==0)nb[0]=sr; else{V*b=t->tmp;for(long i=0;i<w;i++)b[i]=lperm(sr[i],1,1);nb[0]=b;}}
    if(y>0)nb[1]=opp-w; else {const V*sr=opp+(l[1]-1)*w; if(ptype[1]==0)nb[1]=sr; else{V*b=t->tmp+w;for(long i=0;i<w;i++)b[i]=lperm(sr[i],1,-1);nb[1]=b;}}
    if(((o0+y)&1)==0){ vsite(own,opp,nb,0,XW(n1-1,-1),RA); for(long i=1;i<n1;i++)vsite(own,opp,nb,i,XV(i-1),RA);}
    else { for(long i=0;i<n1-1;i++)vsite(own,opp,nb,i,XV(i+1),RA); vsite(own,opp,nb,n1-1,XW(0,1),RA);}
    own+=w;opp+=w; for(int j=2;j<NB;j++)nb[j]+=w;
  }
}
static void ref_update(void);
static void rect(TH*t,int c,int y0,int y1,int z0,int z1){ // all sites of sublattice c with y0<=x_{D-1}<=y1, z0<=x_D<=z1 (periodic, inclusive); rows shared evenly by the threads
  if(y1<y0||z1<z0)return; const int ny=y1-y0+1,nz=z1-z0+1; long nin=1; for(int j=2;j<D-2;j++)nin*=l[j];
  const long n=nin*ny*nz*l[1]; long k=n*t->id/T; const long e=n*(t->id+1)/T; if(k>=e)return; RNG r=t->r; int x[D]; x[0]=x[1]=0;
  long run=k/l[1]; int xa=(int)(k%l[1]); long in=run%nin,cell=run/nin; int iy=(int)(cell%ny),iz=(int)(cell/ny); {long q_=in;for(int j=2;j<D-2;j++){x[j]=(int)(q_%l[j]);q_/=l[j];}}
  for(;;){
    int y=(y0+iy)%l[D-2],z=(z0+iz)%l[D-1]; if(y<0)y+=l[D-2]; if(z<0)z+=l[D-1]; x[D-2]=y;x[D-1]=z; const long base=y*str[D-2]+z*str[D-1];
    for(;;){ long row=base;int par=y+z; for(int j=2;j<D-2;j++){row+=x[j]*str[j];par+=x[j];}
      int xb=l[1]; if(xb-xa>e-k)xb=xa+(int)(e-k); do_run(t,&r,c,row,x,xa,xb,(c+par)&1); if(row==0&&c==0&&xa==0)ref_update();
      k+=xb-xa; xa=0; if(k>=e){t->r=r;return;}
      int j=2;for(;j<D-2;j++){if(++x[j]<l[j])break;x[j]=0;} if(j==D-2)break; }
    if(++iy==ny){iy=0;iz++;}
  }
}
// one half sweep of sublattice c for the part of the lattice owned by thread t.
// threads own ranges of dimension jp (=D-2); rows are visited tile by tile, the last dimension slowest inside a tile
static int jp;
static void half(TH*t,int c,int za,int zb){ // restricted to za<=x_D<zb
  RNG r=t->r; int lo[D],hi[D],a[D],x[D];
  for(int j=1;j<D;j++){lo[j]=0;hi[j]=l[j];} lo[D-1]=za;hi[D-1]=zb; lo[jp]=t->x4a;hi[jp]=t->x4b; if(lo[jp]>=hi[jp])return;
  for(int j=1;j<D;j++)a[j]=lo[j];
  for(;;){
    int e[D]; for(int j=1;j<D;j++){e[j]=a[j]+tile[j];if(e[j]>hi[j])e[j]=hi[j];x[j]=a[j];}
    for(;;){ long row=0;int par=0; for(int j=1;j<D;j++){row+=x[j]*str[j];par+=x[j];} par&=1;
      for(x[1]=a[1];x[1]<e[1];x[1]++,row+=str[1],par^=1){ do_row(t,&r,c,row,x,(c+par)&1);} x[1]=a[1];
      int j=2;for(;j<D;j++){if(++x[j]<e[j])break;x[j]=a[j];} if(j==D)break; }
    int j=1;for(;j<D;j++){a[j]+=tile[j];if(a[j]<hi[j])break;a[j]=lo[j];} if(j==D)break;
  }
  t->r=r;
}
// ---------- reference heights (absolute) ----------
static uint64_t pv[NP][8]; static long long Habs[512]; static int *rl; // rl[rho]: lane of node 0 of replica rho
static void ref_update(void){ uint64_t cur[NP][8]; for(int p=0;p<NP;p++)_mm512_storeu_si512(cur[p],A[0][p]);
  for(int w=0;w<8;w++){uint64_t d=0;for(int p=0;p<NH;p++)d|=cur[p][w]^pv[p][w]; if(d)for(int k=0;k<R;k++)if((rl[k]>>6)==w&&((d>>(rl[k]&63))&1))Habs[k]+=(MM==0)?2:1;}
  memcpy(pv,cur,sizeof(cur)); }
// ---------- measurement ----------
static int M=16,Kmax=4,n2max=16,norb,nq; static int *orbmap; static double *orbw,*orbF; static int orbn[4096][D]; static long nmodes;
static int mb[D],bs,Mi=0,bsi; static long mbtot; static int32_t *BA; // BA[(blk)*512+lane]
typedef struct{V v[8];} U8;
INL void decode_step(U8*u,const V*from,const V*to,int pf){ // u += h(to)-h(from); pf = parity of the from site
#if NH==1
  uint64_t up[8]; _mm512_storeu_si512(up,_mm512_ternarylogic_epi64(from[0],to[0],_mm512_set1_epi64(pf?0:-1),0x96)); const V m1=_mm512_set1_epi8(-1),two=_mm512_set1_epi8(2);
  for(int k=0;k<8;k++){V w=_mm512_add_epi8(u->v[k],m1);u->v[k]=_mm512_mask_add_epi8(w,_cvtu64_mask64(up[k]),w,two);} // +1 if up else -1
#elif NH==2
  V df0=_mm512_xor_si512(from[0],to[0]),df1=_mm512_xor_si512(from[1],to[1]),ne=_mm512_xor_si512(from[0],from[1]);
  uint64_t up[8],dn[8]; _mm512_storeu_si512(up,_mm512_ternarylogic_epi64(ne,df1,df0,0xCA)); _mm512_storeu_si512(dn,_mm512_ternarylogic_epi64(ne,df0,df1,0xCA));
  const V one=_mm512_set1_epi8(1);
  for(int k=0;k<8;k++){u->v[k]=_mm512_mask_add_epi8(u->v[k],_cvtu64_mask64(up[k]),u->v[k],one);u->v[k]=_mm512_mask_sub_epi8(u->v[k],_cvtu64_mask64(dn[k]),u->v[k],one);}
#else
  V a0=to[0],a1=to[1],a2=to[2],b0=from[0],b1=from[1],b2=from[2];
  V d0=_mm512_xor_si512(a0,b0),bo=_mm512_andnot_si512(a0,b0); V d1=_mm512_ternarylogic_epi64(a1,b1,bo,0x96); V bo2=_mm512_ternarylogic_epi64(a1,b1,bo,0x8E); /*borrow: ~a1&b1 | ~(a1^b1)&bo*/
  V d2=_mm512_ternarylogic_epi64(a2,b2,bo2,0x96); uint64_t e0[8],e1[8],e2[8]; _mm512_storeu_si512(e0,d0);_mm512_storeu_si512(e1,d1);_mm512_storeu_si512(e2,d2);
  const V o1=_mm512_set1_epi8(1),o2=_mm512_set1_epi8(2),o4=_mm512_set1_epi8(4);
  for(int k=0;k<8;k++){V w=u->v[k];w=_mm512_mask_add_epi8(w,_cvtu64_mask64(e0[k]),w,o1);w=_mm512_mask_add_epi8(w,_cvtu64_mask64(e1[k]),w,o2);w=_mm512_mask_sub_epi8(w,_cvtu64_mask64(e2[k]),w,o4);u->v[k]=w;}
#endif
}
INL const V* sitep(long row,int x1,int par){return A[(x1+par)&1]+(row*n1+(x1>>1))*NP;}
typedef struct{int za,zb; int64_t S2[256],S3[256],S4[256]; int bad; int64_t chk;} MJ; // S per pair of lanes
static U8 *zstart; static int check_closure=0; static long closure_errors=0;
static void meas_slices(MJ*m){
  memset(m->S2,0,sizeof(m->S2));memset(m->S3,0,sizeof(m->S3));memset(m->S4,0,sizeof(m->S4));m->bad=0;m->chk=0;
  V a2[16],a3[16],a4[16]; for(int k=0;k<16;k++)a2[k]=a3[k]=a4[k]=_mm512_setzero_si512(); int cnt=0; const V one=_mm512_set1_epi16(1);
  int nb1=mb[0]; int16_t *r16=aligned_alloc(64,(size_t)nb1*1024); V ovf=_mm512_setzero_si512(); const V o32=_mm512_set1_epi8(32);
  for(int z=m->za;z<m->zb;z++){ int x[D]; memset(x,0,sizeof(x)); x[D-1]=z; U8 st[D]; for(int j=1;j<D;j++)st[j]=zstart[z];
    for(;;){ // run over x2 (index 1)
      long row=0;int par=0;for(int j=1;j<D;j++){row+=x[j]*str[j];par+=x[j];} par&=1;
      long bb=0,bm=nb1; for(int j=1;j<D;j++){bb+=bm*(x[j]/bsi);bm*=mb[j];} // bb with x2=0
      U8 rs=st[1]; if(D==2)rs=zstart[z];
      memset(r16,0,(size_t)nb1*1024);
      for(int x2=0;x2<l[1];x2++,row+=str[1],par^=1){
        if(x2)decode_step(&rs,sitep(row-str[1],0,par^1),sitep(row,0,par),par^1);
        U8 u=rs;
        for(int x1=0;x1<l[0];x1++){
          if(x1)decode_step(&u,sitep(row,x1-1,par),sitep(row,x1,par),(x1-1+par)&1);
          V*acc=(V*)(r16+(long)(x1/bsi)*512);
          for(int k=0;k<8;k++){ V w=u.v[k]; ovf=_mm512_or_si512(ovf,_mm512_add_epi8(w,o32));
            V p=_mm512_cvtepi8_epi16(_mm512_castsi512_si256(w)),g=_mm512_cvtepi8_epi16(_mm512_extracti64x4_epi64(w,1));
            acc[2*k]=_mm512_add_epi16(acc[2*k],p);acc[2*k+1]=_mm512_add_epi16(acc[2*k+1],g);
            V p2=_mm512_mullo_epi16(p,p),g2=_mm512_mullo_epi16(g,g);
            a2[2*k]=_mm512_add_epi32(a2[2*k],_mm512_madd_epi16(p,p));a2[2*k+1]=_mm512_add_epi32(a2[2*k+1],_mm512_madd_epi16(g,g));
            a3[2*k]=_mm512_add_epi32(a3[2*k],_mm512_madd_epi16(_mm512_mullo_epi16(p2,p),one));a3[2*k+1]=_mm512_add_epi32(a3[2*k+1],_mm512_madd_epi16(_mm512_mullo_epi16(g2,g),one));
            a4[2*k]=_mm512_add_epi32(a4[2*k],_mm512_madd_epi16(p2,p2));a4[2*k+1]=_mm512_add_epi32(a4[2*k+1],_mm512_madd_epi16(g2,g2)); }
        }
        cnt+=l[0];
        if(cnt+l[0]>1000){ for(int k=0;k<16;k++){int32_t b[16];_mm512_storeu_si512(b,a2[k]);for(int i=0;i<16;i++)m->S2[16*k+i]+=b[i];_mm512_storeu_si512(b,a3[k]);for(int i=0;i<16;i++)m->S3[16*k+i]+=b[i];_mm512_storeu_si512(b,a4[k]);for(int i=0;i<16;i++)m->S4[16*k+i]+=(uint32_t)b[i];a2[k]=a3[k]=a4[k]=_mm512_setzero_si512();} cnt=0; }
        if(check_closure&&s[0]==1){U8 c=u;decode_step(&c,sitep(row,l[0]-1,par),sitep(row,0,par),(l[0]-1+par)&1);for(int k=0;k<8;k++)if(_mm512_cmpneq_epi8_mask(c.v[k],rs.v[k]))m->chk++;}
        if((x2+1)%bsi==0){ long b0=bb+nb1*(long)(x2/bsi); for(int b=0;b<nb1;b++){int32_t*dst=BA+(b0+b)*512;const int16_t*sr=r16+(long)b*512; for(int i=0;i<512;i+=16)_mm512_store_si512((V*)(dst+i),_mm512_add_epi32(_mm512_load_si512((V*)(dst+i)),_mm512_cvtepi16_epi32(_mm256_load_si256((__m256i*)(sr+i)))));} memset(r16,0,(size_t)nb1*1024);}
      }
      // advance x3..x_{D-1} (index 2..D-2); st[j] holds the height at the origin of the current run of level j
      int j=2; for(;j<D-1;j++){ if(x[j]+1<l[j])break; x[j]=0; }
      if(j>=D-1)break;
      { // step along dimension j from (0,0,x_j,...) to (0,0,x_j+1,...)
        long rw=0;int pr=0;for(int k=j;k<D;k++){rw+=x[k]*str[k];pr+=x[k];} pr&=1;
        U8 h=st[j]; decode_step(&h,sitep(rw,0,pr),sitep(rw+str[j],0,pr^1),pr); x[j]++; for(int k=1;k<=j;k++)st[k]=h; }
    }
  }
  for(int k=0;k<16;k++){int32_t b[16];_mm512_storeu_si512(b,a2[k]);for(int i=0;i<16;i++)m->S2[16*k+i]+=b[i];_mm512_storeu_si512(b,a3[k]);for(int i=0;i<16;i++)m->S3[16*k+i]+=b[i];_mm512_storeu_si512(b,a4[k]);for(int i=0;i<16;i++)m->S4[16*k+i]+=(uint32_t)b[i];}
  if(_mm512_test_epi8_mask(ovf,_mm512_set1_epi8((char)0xC0)))m->bad=1; free(r16);
}
static MJ *mj; static int shiftv[512]; // per replica integer shift subtracted from heights
static void meas_prepare(void){ // lane offsets, start heights along the last dimension
  U8 zero; for(int k=0;k<8;k++)zero.v[k]=_mm512_setzero_si512(); int8_t link[D][512];
  for(int j=0;j<D;j++){ U8 u=zero; if(j==0){for(int x=1;x<l[0];x++)decode_step(&u,sitep(0,x-1,0),sitep(0,x,0),(x-1)&1); V to[NP];const V*w=sitep(0,0,0);for(int p=0;p<NP;p++)to[p]=lperm(w[p],0,1);decode_step(&u,sitep(0,l[0]-1,0),to,(l[0]-1)&1);}
    else {for(int x=1;x<l[j];x++)decode_step(&u,sitep((x-1)*str[j],0,(x-1)&1),sitep(x*str[j],0,x&1),(x-1)&1); V to[NP];const V*w=sitep(0,0,0);for(int p=0;p<NP;p++)to[p]=lperm(w[p],j,1);decode_step(&u,sitep((l[j]-1)*str[j],0,(l[j]-1)&1),to,(l[j]-1)&1);}
    _mm512_storeu_si512(link[j],u.v[0]);for(int k=1;k<8;k++)_mm512_storeu_si512(link[j]+64*k,u.v[k]); }
  int off[512]; double av[512]={0};
  int nn=512/R;
  for(int k=0;k<R;k++){ for(int c=0;c<nn;c++){ int lane=c|(rl[k]); int o=0; int cur=rl[k]; for(int j=0;j<D;j++){int n=node(lane,j);for(int i=0;i<n;i++){o+=link[j][cur];cur+=1<<q[j];}} if(cur!=lane)die("lane walk"); off[lane]=o;av[k]+=o;} shiftv[k]=(int)lrint(av[k]/nn); for(int c=0;c<nn;c++)off[c|rl[k]]-=shiftv[k]; 
    if(check_closure)for(int c=0;c<nn;c++){int lane=c|rl[k];for(int j=0;j<D;j++){int n=node(lane,j);int nx=lane-(n<<q[j])+(((n+1)%s[j])<<q[j]);if(off[nx]-off[lane]!=link[j][lane])closure_errors++;}} }
  int8_t o8[512];for(int i=0;i<512;i++){if(off[i]>100||off[i]<-100)die("offset range");o8[i]=off[i];} U8 u;for(int k=0;k<8;k++)u.v[k]=_mm512_loadu_si512(o8+64*k);
  zstart[0]=u; for(int z=1;z<l[D-1];z++){decode_step(&u,sitep((z-1)*str[D-1],0,(z-1)&1),sitep(z*str[D-1],0,z&1),(z-1)&1);zstart[z]=u;}
  memset(BA,0,(size_t)mbtot*512*4);
}
// ---------- partial DFT of the block field and output ----------
static long *goff,*gbase; static double *cosT,*sinT; static float *Bf,*Bc; static int ncol; static double *accum; static long nacc=0;
static void setup_orbits(void){ int W=2*Kmax+1; nmodes=Kmax+1; for(int j=1;j<D;j++)nmodes*=W; orbmap=malloc(nmodes*sizeof(int)); norb=0; double *cn=calloc(4096,sizeof(double)); orbF=calloc(4096,sizeof(double));
  for(long i=0;i<nmodes;i++){ long r=i; int k[D]; for(int j=0;j<D-1;j++){k[j]=(int)(r%W)-Kmax;r/=W;} k[D-1]=(int)r; int n2=0,a[D];for(int j=0;j<D;j++){n2+=k[j]*k[j];a[j]=abs(k[j]);} if(n2==0||n2>n2max){orbmap[i]=-1;continue;}
    for(int j=1;j<D;j++)for(int m=j;m>0&&a[m]>a[m-1];m--){int t=a[m];a[m]=a[m-1];a[m-1]=t;}
    int o=0;for(;o<norb;o++)if(!memcmp(orbn[o],a,sizeof(a)))break; if(o==norb){if(norb>=4096)die("norb");memcpy(orbn[norb++],a,sizeof(a)); double F=1;for(int j=0;j<D;j++)if(a[j])F*=sin(M_PI*a[j]/M)/(bs*sin(M_PI*a[j]/(double)(M*bs)));orbF[o]=F*F;}
    orbmap[i]=o;cn[o]+=(k[D-1]>0)?2:1; }
  orbw=malloc(nmodes*sizeof(double)); for(long i=0;i<nmodes;i++)if(orbmap[i]>=0){long r=i;for(int j=0;j<D-1;j++)r/=W;orbw[i]=((r>0)?2.0:1.0)/cn[orbmap[i]]/orbF[orbmap[i]];} else orbw[i]=0; free(cn);
  cosT=malloc(W*M*sizeof(double));sinT=malloc(W*M*sizeof(double)); for(int k=0;k<W;k++)for(int x=0;x<M;x++){double ph=2*M_PI*(k-Kmax)*x/M;cosT[k*M+x]=cos(ph);sinT[k*M+x]=-sin(ph);}
}
// ---- time correlation of the low modes ----
#ifndef RB
#define RB 128
#endif
static int na=6,nsel=0,nol=0,nlag=0,lagv[80]; static long *selidx; static int *oof,*olist; static float *ring; static long tcount=0,nblk=1000,blkc=0; static double *cacc,*ccnt; static const char*dynout=0; static FILE*fd=0; static int currep=0;
static void dyn_setup(void){ // selected modes sorted by orbit; olist: orbits with |n|^2<=na
  for(int j=0;j<=16;j++)lagv[nlag++]=j; for(int j=18;j<=32;j+=2)lagv[nlag++]=j; for(int j=36;j<=64;j+=4)lagv[nlag++]=j; for(int j=72;j<=128;j+=8)lagv[nlag++]=j; for(int j=144;j<=240;j+=16)lagv[nlag++]=j;
  {int j=0;for(int i=0;i<nlag;i++)if(lagv[i]<RB)lagv[j++]=lagv[i];nlag=j;}
  selidx=malloc(nmodes*sizeof(long)); olist=malloc(norb*sizeof(int)); oof=malloc((norb+1)*sizeof(int)); oof[0]=0;
  for(int o=0;o<norb;o++){int n2=0;for(int j=0;j<D;j++)n2+=orbn[o][j]*orbn[o][j]; if(n2>na)continue; for(long i=0;i<nmodes;i++)if(orbmap[i]==o)selidx[nsel++]=i; olist[nol++]=o; oof[nol]=nsel;}
  ring=aligned_alloc(64,((size_t)R*RB*2*nsel*4+63)/64*64); cacc=calloc((size_t)nol*nlag,8); ccnt=calloc(nlag,8);
}
static void dyn_update(const float*re,const float*im){ int pos=(int)(tcount%RB); float*w=ring+((size_t)currep*RB+pos)*2*nsel; double nrm=pow(M,-2.0*D);
  for(int a=0;a<nsel;a++){float f=(float)sqrt(orbw[selidx[a]]*nrm); w[2*a]=f*re[selidx[a]];w[2*a+1]=f*im[selidx[a]];}
  if(tcount>=RB-1)for(int l=0;l<nlag;l++){ const float*u=ring+((size_t)currep*RB+(pos-lagv[l]+RB)%RB)*2*nsel; for(int q=0;q<nol;q++){float c=0; { 
#pragma clang fp reassociate(on)
      for(int a=2*oof[q];a<2*oof[q+1];a++)c+=w[a]*u[a]; } cacc[q*nlag+l]+=c;} if(currep==0)ccnt[l]+=R; }
}
static void dyn_step(long t){ // after all replicas of one time have been processed
  if(tcount>=RB-1&&++blkc==nblk){ double h=t; fwrite(&h,8,1,fd); for(int q=0;q<nol;q++)for(int l=0;l<nlag;l++)cacc[q*nlag+l]/=ccnt[l]; fwrite(cacc,8,(size_t)nol*nlag,fd); fflush(fd); memset(cacc,0,(size_t)nol*nlag*8);memset(ccnt,0,nlag*8);blkc=0; }
  tcount++;
}
static void dft_power(const float*B,double*P){ // B[M^D], x1 fastest ; transforms the slowest dimension first; cache-blocked, M must be a multiple of 4
  int W=2*Kmax+1; long batch=1;for(int j=0;j<D-1;j++)batch*=M; long nk=Kmax+1; const long BL=1024; float*re=aligned_alloc(64,(nk*batch*4+63)/64*64),*im=aligned_alloc(64,(nk*batch*4+63)/64*64); memset(re,0,nk*batch*4);memset(im,0,nk*batch*4);
  for(long y0=0;y0<batch;y0+=BL){ long n=batch-y0<BL?batch-y0:BL; for(int x=0;x<M;x+=4){const float*restrict b0=B+x*batch+y0,*restrict b1=b0+batch,*restrict b2=b1+batch,*restrict b3=b2+batch;
    for(int k=0;k<=Kmax;k++){const double*C=cosT+(k+Kmax)*M+x,*S=sinT+(k+Kmax)*M+x; float c0=C[0],c1=C[1],c2=C[2],c3=C[3],s0=S[0],s1=S[1],s2=S[2],s3=S[3]; float*restrict r=re+k*batch+y0,*restrict i=im+k*batch+y0;
      for(long y=0;y<n;y++){r[y]+=c0*b0[y]+c1*b1[y]+c2*b2[y]+c3*b3[y];i[y]+=s0*b0[y]+s1*b1[y]+s2*b2[y]+s3*b3[y];}}}}
  for(int j=D-2;j>=0;j--){ long nb=batch/M; size_t sz=(size_t)(nk*W*nb*4+63)/64*64; float*r2=aligned_alloc(64,sz),*i2=aligned_alloc(64,sz); memset(r2,0,sz);memset(i2,0,sz);
    for(long a=0;a<nk;a++)for(long y0=0;y0<nb;y0+=BL){ long n=nb-y0<BL?nb-y0:BL; for(int x=0;x<M;x+=4){ const float*restrict p0=re+a*batch+x*nb+y0,*restrict p1=p0+nb,*restrict p2=p1+nb,*restrict p3=p2+nb,*restrict q0=im+a*batch+x*nb+y0,*restrict q1=q0+nb,*restrict q2=q1+nb,*restrict q3=q2+nb;
      for(int k=0;k<W;k++){const double*C=cosT+k*M+x,*S=sinT+k*M+x; float c0=C[0],c1=C[1],c2=C[2],c3=C[3],s0=S[0],s1=S[1],s2=S[2],s3=S[3]; float*restrict r=r2+(a*W+k)*nb+y0,*restrict i=i2+(a*W+k)*nb+y0;
        for(long y=0;y<n;y++){r[y]+=c0*p0[y]+c1*p1[y]+c2*p2[y]+c3*p3[y]-(s0*q0[y]+s1*q1[y]+s2*q2[y]+s3*q3[y]);i[y]+=c0*q0[y]+c1*q1[y]+c2*q2[y]+c3*q3[y]+(s0*p0[y]+s1*p1[y]+s2*p2[y]+s3*p3[y]);}}}}
    free(re);free(im);re=r2;im=i2;nk*=W;batch=nb; }
  for(int o=0;o<norb;o++)P[o]=0; double nrm=pow(M,-2.0*D);
  // array index: slowest k_D, then k_{D-1},...,k_1 fastest ; orbmap uses k_1 fastest too
  for(long i=0;i<nk;i++)if(orbmap[i]>=0)P[orbmap[i]]+=orbw[i]*nrm*((double)re[i]*re[i]+(double)im[i]*im[i]);
  if(fd)dyn_update(re,im);
  free(re);free(im);
}
static void block_moments(const float*restrict B,int mm,double*o){
#pragma clang fp reassociate(on)
  long n=1;for(int j=0;j<D;j++)n*=mm; double a=0;for(long i=0;i<n;i++)a+=B[i];a/=n;double x2=0,x3=0,x4=0;for(long i=0;i<n;i++){double y=B[i]-a,y2=y*y;x2+=y2;x3+=y2*y;x4+=y2*y2;}o[0]=x2/n;o[1]=x3/n;o[2]=x4/n;}
static void coarsen(const float*restrict B,int mm,float*restrict C){ // average 2^D cells: sum 2^(D-1) fine rows, then neighbouring pairs along x1
  int h=mm/2; long st[D],n=1; {long a=1;for(int j=0;j<D;j++){st[j]=a;a*=mm;}} for(int j=1;j<D;j++)n*=h; long off[1<<(D-1)]; for(int b=0;b<(1<<(D-1));b++){off[b]=0;for(int j=1;j<D;j++)if((b>>(j-1))&1)off[b]+=st[j];}
  const float f=1.0f/(1<<D); float t[256]; int x[D]; memset(x,0,sizeof(x));
  for(long r=0;r<n;r++){ long base=0;for(int j=1;j<D;j++)base+=2L*x[j]*st[j]; const float*restrict p=B+base; for(int k=0;k<mm;k++)t[k]=p[k]; for(int b=1;b<(1<<(D-1));b++){const float*restrict q=p+off[b];for(int k=0;k<mm;k++)t[k]+=q[k];}
    float*restrict c=C+r*h; for(int k=0;k<h;k++)c[k]=f*(t[2*k]+t[2*k+1]); for(int j=1;j<D;j++){if(++x[j]<h)break;x[j]=0;} } }
static float*BfA=0; static double sumA[512];
static void assemble_all(double ibv){ // one pass over BA: runs of mb[0] blocks along x1 for all 512 lanes
  long nbl=1;for(int j=0;j<D;j++)nbl*=Mi; if(!BfA)BfA=aligned_alloc(64,((size_t)R*nbl*4+63)/64*64); int nn=512/R,m0=mb[0]; for(int k=0;k<R;k++)sumA[k]=0;
  for(long b=0;b<mbtot;b+=m0)for(int k=0;k<R;k++){ float*dst=BfA+k*nbl+goff[b]; int64_t a=0; for(int c=0;c<nn;c++){int lane=c|rl[k]; const int32_t*w=BA+b*512+lane; float*q=dst+gbase[lane]; for(int i=0;i<m0;i++){int32_t v=w[(long)i*512];a+=v;q[i]=(float)(v*ibv);}} sumA[k]+=a; }
}
static void meas_finish(long t,FILE*fo,int nav){ // reduce, compute observables for each replica, average over nav calls, write
  int64_t S2[256]={0},S3[256]={0},S4[256]={0}; for(int k=0;k<T;k++){if(mj[k].zb<=mj[k].za)continue;if(mj[k].bad)die("height range exceeded in measurement");closure_errors+=mj[k].chk;for(int i=0;i<256;i++){S2[i]+=mj[k].S2[i];S3[i]+=mj[k].S3[i];S4[i]+=mj[k].S4[i];}}
  int nn=512/R; double Vd=pow(L,D); long nbl=1;for(int j=0;j<D;j++)nbl*=Mi; double ibv=pow(bsi,-D); double*o=malloc(ncol*sizeof(double)); float*C1=malloc(nbl*4),*C2=malloc(nbl*4); float*const Bf0=Bf; if(fd)assemble_all(ibv);
  for(int k=0;k<R;k++){ int pa=rl[k]/2; double s2=0,s3=0,s4=0; for(int i=pa;i<pa+nn/2;i++){s2+=S2[i];s3+=S3[i];s4+=S4[i];}
    double s1=0; // assemble the global block field (tables: goff[b] = offset of block b inside a lane, gbase[lane] = lane origin)
    if(fd){Bf=BfA+k*nbl;s1=sumA[k];} else for(long b=0;b<mbtot;b++){const int32_t*w=BA+b*512; int64_t a=0; float*dst=Bf+goff[b]; for(int c=0;c<nn;c++){int lane=c|rl[k];int32_t v=w[lane];a+=v;dst[gbase[lane]]=(float)(v*ibv);} s1+=a;}
    double m1=s1/Vd; for(long i=0;i<nbl;i++)Bf[i]-=(float)m1; double e2=s2/Vd,e3=s3/Vd,e4=s4/Vd;
    int c=0; o[c++]=t; o[c++]=(double)Habs[k]+m1+shiftv[k]; o[c++]=e2-m1*m1; o[c++]=e3-3*m1*e2+2*m1*m1*m1; o[c++]=e4-4*m1*e3+6*m1*m1*e2-3*m1*m1*m1*m1;
    int mm=M; float*cur=Bf; if(Mi>M){coarsen(Bf,Mi,Bc);cur=Bc;} const float*F0=cur; for(int iq=0;iq<nq;iq++){if(mm==L){o[c]=o[2];o[c+1]=o[3];o[c+2]=o[4];}else if(mm>16||fd)o[c]=o[c+1]=o[c+2]=0;else block_moments(cur,mm,o+c);c+=3; if(iq+1<nq){float*nx=(iq&1)?C2:C1;coarsen(cur,mm,nx);cur=nx;mm/=2;}}
    currep=k; dft_power(F0,o+c);c+=norb; if(c!=ncol)die("ncol");
    for(int i=0;i<ncol;i++)accum[k*ncol+i]+=o[i]; }
  Bf=Bf0; if(fd)dyn_step(t);
  if(++nacc==nav){for(long i=0;i<(long)R*ncol;i++)accum[i]/=nav; if(fo){fwrite(accum,8,(size_t)R*ncol,fo);fflush(fo);} memset(accum,0,(size_t)R*ncol*8);nacc=0;}
  free(o);free(C1);free(C2);
}
// ---------- threads ----------
static pthread_barrier_t bar; static volatile int cmd; static volatile long nsw; static int TB=0; static long hstep0=0;
static int sb_cnt=0; static unsigned sb_gen=0;
static void sbar(void){ if(T==1)return; unsigned g=__atomic_load_n(&sb_gen,__ATOMIC_ACQUIRE); if(__atomic_add_fetch(&sb_cnt,1,__ATOMIC_ACQ_REL)==T){__atomic_store_n(&sb_cnt,0,__ATOMIC_RELAXED);__atomic_add_fetch(&sb_gen,1,__ATOMIC_RELEASE);} else {int k=0;while(__atomic_load_n(&sb_gen,__ATOMIC_ACQUIRE)==g){_mm_pause();if(++k>20000){sched_yield();k=10000;}}} }
static int QF=8; // slow sites are attempted in sweeps with index = 0 mod QF
#ifdef HASHRNG
#define SETSTEP(u) do{hk_step=(u);t->en=(((u)>>1)%QF)==0;}while(0)
#else
#define SETSTEP(u) do{t->en=(((u)>>1)%QF)==0;}while(0)
#endif
static void plane(TH*t,int p_,int c,long h){ SETSTEP(h); half(t,c,p_,p_+1); if(p_==0&&c==0&&t->id==0)ref_update(); }
static void pass(TH*t,int tb,long h0){ // tb half-steps (even), wavefront over the planes of the last dimension; order respects every neighbour dependency
  int Z=l[D-1];
  for(int z=0;z<Z+tb-1;z++)for(int u=0;u<tb;u++){int p_=z-u;if(p_<u||p_>Z-1-u)continue; plane(t,p_,u&1,h0+u); sbar();}
  for(int u=1;u<tb;u++){for(int p_=Z-u;p_<=Z-1+u;p_++)plane(t,p_%Z,u&1,h0+u); sbar();}
}
static int nreg(int Z,int W){int k=Z/W; if(k<1)k=1; return k+1;}
static void reg(int k,int nt,int u,int Z,int W,int*lo,int*hi){ // k<nt: skewed tile of the shrinking main part, k==nt: the growing seam
  if(k==nt){*lo=Z-u;*hi=Z-1+u;return;} int a=k*W-u,b=(k==nt-1)?Z-1-u:(k+1)*W-1-u; if(a<u)a=u; if(b>Z-1-u)b=Z-1-u; *lo=a;*hi=b; }
static void pass2(TH*t,int tb,long h0){ int Y=l[D-2],Z=l[D-1],ry=nreg(Y,TW),rz=nreg(Z,THK);
  for(int ky=0;ky<ry;ky++)for(int kz=0;kz<rz;kz++)for(int u=0;u<tb;u++){int a,b,c,d;reg(ky,ry-1,u,Y,TW,&a,&b);reg(kz,rz-1,u,Z,THK,&c,&d); if(b<a||d<c)continue; SETSTEP(h0+u); rect(t,u&1,a,b,c,d); sbar();}
}
static void sweeps(TH*t,long n){ long h=hstep0,i=0;
  if(TB>=2){ for(;2*i+TB<=2*n;i+=TB/2){if(TW)pass2(t,TB,h);else pass(t,TB,h);h+=TB;} }
  for(;i<n;i++)for(int c=0;c<2;c++){ SETSTEP(h); half(t,c,0,l[D-1]); if(c==0&&t->id==0)ref_update(); sbar(); h++; }
  if(T>1)pthread_barrier_wait(&bar); if(t->id==0)hstep0=h; if(T>1)pthread_barrier_wait(&bar); }
static void*worker(void*a){TH*t=a; for(;;){pthread_barrier_wait(&bar); if(cmd==0)return 0; if(cmd==1)sweeps(t,nsw); else if(cmd==2){meas_slices(&mj[t->id]);pthread_barrier_wait(&bar);} else if(cmd==3){ // first touch
   for(int c=0;c<2;c++)for(long z=0;z<l[D-1];z++)for(long y=t->x4a;y<t->x4b;y++){long r0=z*str[D-1]+y*str[jp];memset((void*)(A[c]+r0*n1*NP),0,(size_t)str[jp]*n1*NP*64);} pthread_barrier_wait(&bar);} }}
static void run(int c,long n){ cmd=c;nsw=n; if(T>1)pthread_barrier_wait(&bar); if(c==1)sweeps(th,n); else if(c==2){meas_slices(&mj[0]);if(T>1)pthread_barrier_wait(&bar);} else if(c==3){
   for(int cc=0;cc<2;cc++)for(long z=0;z<l[D-1];z++)for(long y=th->x4a;y<th->x4b;y++){long r0=z*str[D-1]+y*str[jp];memset((void*)(A[cc]+r0*n1*NP),0,(size_t)str[jp]*n1*NP*64);} if(T>1)pthread_barrier_wait(&bar);} }
int main(int argc,char**argv){
  long nburn=100,nmeas=100;int every=1,nav=1;uint64_t seed=1;const char*out=0;double tmax=1e30; for(int j=0;j<D;j++){s[j]=1;tile[j]=1<<30;} int node_=-1; 
  for(int i=1;i<argc;i++){ char*a=argv[i]; char*v=(i+1<argc)?argv[i+1]:0;
    if(!strcmp(a,"-L"))L=atoi(v),i++; else if(!strcmp(a,"-s")){int j=0;for(char*p=strtok(v,",");p&&j<D;p=strtok(0,","))s[j++]=atoi(p);i++;} else if(!strcmp(a,"-tile")){int j=0;for(char*p=strtok(v,",");p&&j<D;p=strtok(0,",")){int q_=atoi(p);tile[j++]=q_>0?q_:(1<<30);}i++;}
    else if(!strcmp(a,"-T"))T=atoi(v),i++; else if(!strcmp(a,"-burn"))nburn=atol(v),i++; else if(!strcmp(a,"-n"))nmeas=atol(v),i++; else if(!strcmp(a,"-every"))every=atoi(v),i++; else if(!strcmp(a,"-nav"))nav=atoi(v),i++;
    else if(!strcmp(a,"-seed"))seed=strtoull(v,0,10),i++; else if(!strcmp(a,"-o"))out=v,i++; else if(!strcmp(a,"-M"))M=atoi(v),i++; else if(!strcmp(a,"-Mi"))Mi=atoi(v),i++; else if(!strcmp(a,"-K"))Kmax=atoi(v),i++; else if(!strcmp(a,"-n2"))n2max=atoi(v),i++; else if(!strcmp(a,"-tmax"))tmax=atof(v),i++; else if(!strcmp(a,"-tb"))TB=atoi(v),i++; else if(!strcmp(a,"-tw"))TW=atoi(v),i++; else if(!strcmp(a,"-th"))THK=atoi(v),i++; else if(!strcmp(a,"-Q"))QF=atoi(v),i++; else if(!strcmp(a,"-check"))check_closure=1; else if(!strcmp(a,"-dyn"))dynout=v,i++; else if(!strcmp(a,"-na"))na=atoi(v),i++; else if(!strcmp(a,"-nblk"))nblk=atol(v),i++; else if(!strcmp(a,"-numa"))node_=atoi(v),i++; else die(a); }
  if(node_>=0){cpu_set_t cs;CPU_ZERO(&cs);for(int c=0;c<96;c++)if(((c/24)&1)==node_)CPU_SET(c,&cs);sched_setaffinity(0,sizeof(cs),&cs);}
  nrow=1;for(int j=0;j<D;j++){if(L%s[j])die("L%s");l[j]=L/s[j];if(l[j]&1)die("odd local size");if(j){str[j]=nrow;nrow*=l[j];}} n1=l[0]/2; setup_lanes(); jp=D-2; if(jp<1)jp=1;
  if(T>l[jp]&&!TW)die("too many threads"); if(TB){if(TB&1)die("tb odd"); if(s[D-1]!=1&&!TW)die("tb needs s_D=1"); if(TW&&2*TB>l[D-2])die("tb too large for x_{D-1}"); if(2*TB>l[D-1])die("tb too large");} if(L%M)die("L%M"); if(M&3)die("M must be a multiple of 4"); bs=L/M; if(!Mi)Mi=M; if(Mi!=M&&Mi!=2*M)die("Mi must be M or 2M"); if(L%Mi)die("L%Mi"); bsi=L/Mi; mbtot=1;for(int j=0;j<D;j++){if(Mi%s[j])die("Mi%s");mb[j]=Mi/s[j];mbtot*=mb[j];} if(Kmax>=M/2)Kmax=M/2-1; nq=0;for(int m=M;m>=2;m/=2){nq++;if(m&1)break;} // coarsen while even
  {int m=M;nq=1;while(m%2==0&&m/2>=2){m/=2;nq++;}}
  size_t bytes=(size_t)nrow*n1*NP*64; for(int c=0;c<2;c++){A[c]=aligned_alloc(2<<20,(bytes+(2<<20)-1)/(2<<20)*(2<<20));if(!A[c])die("alloc"); madvise(A[c],(bytes+(2<<20)-1)/(2<<20)*(2<<20),MADV_HUGEPAGE);}
  BA=aligned_alloc(64,(size_t)mbtot*512*4); zstart=aligned_alloc(64,sizeof(U8)*l[D-1]); {long n=1;for(int j=0;j<D;j++)n*=Mi;Bf=malloc(n*4);n=1;for(int j=0;j<D;j++)n*=M;Bc=malloc(n*4);} rl=malloc(R*sizeof(int)); for(int k=0;k<R;k++)rl[k]=k*(512/R);
  goff=malloc(mbtot*sizeof(long));gbase=malloc(512*sizeof(long)); {long gs[D],st=1;for(int j=0;j<D;j++){gs[j]=st;st*=Mi;} for(long b=0;b<mbtot;b++){long r=b,g=0;for(int j=0;j<D;j++){g+=gs[j]*(r%mb[j]);r/=mb[j];}goff[b]=g;} for(int a=0;a<512;a++){long g=0;for(int j=0;j<D;j++)g+=gs[j]*node(a,j)*mb[j];gbase[a]=g;}}
  setup_orbits(); ncol=5+3*nq+norb; accum=calloc((size_t)R*ncol,8); smx=seed*0x9e3779b97f4a7c15ull+D*1000003ull+L*7919ull+MM*104729ull; th=aligned_alloc(64,sizeof(TH)*T); mj=aligned_alloc(64,sizeof(MJ)*T);
  for(int k=0;k<T;k++){th[k].id=k;rng_init(&th[k].r);th[k].tmp=aligned_alloc(64,(size_t)(NB+4)*n1*NP*64*l[1]+64);th[k].x4a=(long)l[jp]*k/T;th[k].x4b=(long)l[jp]*(k+1)/T; mj[k].za=(long)l[D-1]*k/T;mj[k].zb=(long)l[D-1]*(k+1)/T;}
  pthread_t*h=malloc(sizeof(pthread_t)*T); if(T>1){pthread_barrier_init(&bar,0,T);for(int k=1;k<T;k++)pthread_create(h+k,0,worker,th+k);}
  run(3,0); memset(pv,0,sizeof(pv)); FILE*fo=0; if(out){fo=fopen(out,"wb");if(!fo)die("open out"); char hd[65536];int p=sprintf(hd,"rsos Q=%d D=%d MM=%d PM=%d L=%d R=%d M=%d every=%d nav=%d burn=%ld seed=%llu ncol=%d cols=t,h,w2,w3,w4",QF,D,MM,PM,L,R,M,every,nav,nburn,(unsigned long long)seed,ncol); {int m=M;for(int i=0;i<nq;i++){p+=sprintf(hd+p,",b%d_2,b%d_3,b%d_4",m,m,m);m/=2;}} for(int o=0;o<norb;o++){p+=sprintf(hd+p,",P");for(int j=0;j<D;j++)p+=sprintf(hd+p,"%s%d",j?".":"",orbn[o][j]);} p+=sprintf(hd+p,"\n");fwrite(hd,1,p,fo);}
  if(dynout){ dyn_setup(); fd=fopen(dynout,"wb"); if(!fd)die("open dyn"); fprintf(fd,"dyn D=%d MM=%d PM=%d L=%d R=%d M=%d every=%d burn=%ld seed=%llu nblk=%ld norb=%d nlag=%d lags=",D,MM,PM,L,R,M,every,nburn,(unsigned long long)seed,nblk,nol,nlag);
    for(int l=0;l<nlag;l++)fprintf(fd,"%s%d",l?",":"",lagv[l]); fprintf(fd," orbits="); for(int q=0;q<nol;q++){fprintf(fd,"%s",q?",":"");for(int j=0;j<D;j++)fprintf(fd,"%s%d",j?".":"",orbn[olist[q]][j]);} fprintf(fd,"\n"); fprintf(stderr,"dyn: %d modes, %d orbits, %d lags\n",nsel,nol,nlag); }
  double t0=now(); long t=0; if(nburn>0){run(1,nburn);t+=nburn;} double t1=now(),tm=0,ts=0; long done=0;
  for(long m=0;m<nmeas;m++){ double a=now(); run(1,every);t+=every; double b=now(); meas_prepare();run(2,0);meas_finish(t,fo,nav); double c=now(); ts+=b-a;tm+=c-b; done++; if(c-t0>tmax)break; }
  double Vv=pow(L,D)*R; fprintf(stderr,"D=%d m=%d L=%d R=%d T=%d s=%d,%d,.. mem=%.2fGB burn %.2fs; %ld meas; sweep %.4g s (%.4g ns/site), meas %.4g s; closure_errors=%ld\n",D,MM,L,R,T,s[0],s[1],2*bytes/1e9,t1-t0,done,ts/(done*every),1e9*ts/(done*every)/Vv,tm/done,closure_errors);
  {uint64_t ck=0;for(int c=0;c<2;c++){uint64_t*w=(uint64_t*)A[c];for(size_t i=0;i<bytes/8;i++)ck=(ck^w[i])*0x100000001b3ull;} fprintf(stderr,"checksum %016llx Habs0 %lld\n",(unsigned long long)ck,Habs[0]);}
  if(T>1){cmd=0;pthread_barrier_wait(&bar);for(int k=1;k<T;k++)pthread_join(h[k],0);} if(fo)fclose(fo); if(fd)fclose(fd); return closure_errors?2:0; }
