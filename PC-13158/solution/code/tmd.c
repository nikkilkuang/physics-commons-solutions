// Diagonal-to-diagonal transfer matrix of the monomer-dimer model with aligning interactions.
// Row of N sites (spacing sqrt2); a cut between two rows crosses 2N bonds; state = occupied bonds, no two adjacent (cyclic).
// bit 2i = left bond of site i, bit 2i+1 = right bond of site i (same labels for lower and upper bonds of the row).
// V(a,b): each site has at most one dimer among its 2 lower (b) and 2 upper (a) bonds, monomer weight xi if none;
// plaquette (i,i+1): W if [upper-right of i and lower-left of i+1] or [lower-right of i and upper-left of i+1].
// V is real symmetric, commutes with unit translation S^2 and reflection P. One-row transfer with half shift: Q = S V.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>
#include <math.h>
#include <stdio.h>
#define MAXN 40
static int64_t c_[MAXN+1]; // c_[n] = # open states of n pairs, c_[-1]=0
#define CC(n) ((n)<0?0:c_[n])
static void init_c(void){ c_[0]=1;c_[1]=3; for(int i=2;i<MAXN;i++) c_[i]=3*c_[i-1]-c_[i-2]; }
typedef void (*taskfn)(void*, int64_t);
typedef struct { taskfn f; void* arg; atomic_llong next; int64_t n; } pf_t;
static void* pf_worker(void* p_){ pf_t* p=(pf_t*)p_; for(;;){ int64_t i=atomic_fetch_add(&p->next,1); if(i>=p->n) break; p->f(p->arg,i);} return NULL; }
static void parfor(int nt,int64_t n,taskfn f,void* arg){ if(nt<=1||n<=1){ for(int64_t i=0;i<n;i++) f(arg,i); return; }
  pf_t p; p.f=f;p.arg=arg;p.n=n; atomic_init(&p.next,0); pthread_t th[256]; int k=nt<256?nt:256; if(k>n)k=(int)n;
  for(int i=1;i<k;i++) pthread_create(&th[i],NULL,pf_worker,&p); pf_worker(&p); for(int i=1;i<k;i++) pthread_join(th[i],NULL); }

// ---- V^{(n)} on an open chain, in place, tmp holds the extra z1 buffers (size >= 2*c[n-2]) ----
// segments: [.00] c1=c[n-1]; [.10] h1=c[n-1]-c[n-2]; [.01] c[n-1]
static inline __attribute__((always_inline)) void pre(double* restrict x0,double* restrict x10,double* restrict x01,int64_t lo,int64_t hi,int64_t h1,double xi){
  int64_t m=h1<lo?lo:(h1>hi?hi:h1);
  for(int64_t j=lo;j<m;j++){ double t=x0[j]; x0[j]=xi*t+x10[j]+x01[j]; x01[j]=t; }
  for(int64_t j=m;j<hi;j++){ double t=x0[j]; x0[j]=xi*t+x01[j]; x01[j]=t; }
}
static inline __attribute__((always_inline)) void V1(double* x,double xi){ double t=x[0]; x[0]=xi*t+x[1]+x[2]; x[1]=t; x[2]=t; }
static inline __attribute__((always_inline)) void V2(double* restrict x,double xi,double g){ // c0=1,c1=3,h1=2,c2=8 ; segments 0-2,3-4,5-7
  double z1=x[2], z2=x[3]; // b=(01,00) at index c0+h0=2 of [.00]; b=(00,10) first of [.10]
  double a0=xi*x[0]+x[3]+x[5], a1=xi*x[1]+x[4]+x[6], a2=xi*x[2]+x[7]; double b0=x[0],b1=x[1],b2=x[2];
  double B0=xi*b0+b1+b2; x[0]=xi*a0+a1+a2; x[1]=a0; x[2]=a0+g*z2; x[5]=B0; x[6]=b0; x[7]=b0; x[3]=B0+g*z1; x[4]=b0; }
static void V_rec(double* restrict x,int n,double xi,double g,double* restrict tmp){
  if(n==0) return; if(n==1){ V1(x,xi); return; } if(n==2){ V2(x,xi,g); return; }
  int64_t c1=c_[n-1],c2=c_[n-2],h1=c1-c2,o=c1-c2; // offset of prev=01 inside a chain of n-1 pairs: c[n-2]+h[n-2] = 2c[n-2]-c[n-3] = c[n-1]-c[n-2]
  double *x10=x+c1,*x01=x+c1+h1; memcpy(tmp,x+o,sizeof(double)*c2);
  pre(x,x10,x01,0,c1,h1,xi);
  V_rec(x,n-1,xi,g,tmp+c2); V_rec(x01,n-1,xi,g,tmp+c2); V_rec(x10,n-2,xi,g,tmp+c2); V_rec(tmp,n-2,xi,g,tmp+c2);
  double* y=x+o; for(int64_t k=0;k<c2;k++) y[k]+=g*x10[k];
  for(int64_t j=0;j<c2;j++) x10[j]=x01[j]+g*tmp[j];
  for(int64_t j=c2;j<h1;j++) x10[j]=x01[j];
}
#define BIG 1000000
#define CHUNK 65536
typedef struct { double *x,*z; int n; int64_t lo,hi; } job_t;
typedef struct { job_t* j; double xi,g; int mode; } jobs_t;
static void job_run(void* p_,int64_t i){ jobs_t* p=(jobs_t*)p_; job_t* b=&p->j[i]; int n=b->n; double xi=p->xi,g=p->g;
  if(p->mode==1){ static __thread double* tb=NULL; static __thread int64_t tn=0; int64_t need=n>=2?2*c_[n-2]+64:64; if(tn<need){ free(tb); tb=(double*)malloc(sizeof(double)*need); tn=need; } V_rec(b->x,n,xi,g,tb);
    // thread-local buffer is released at thread exit of the pool only for the main thread; free here to avoid leaks in worker threads
    free(tb); tb=NULL; tn=0; return; }
  int64_t c1=c_[n-1],c2=c_[n-2],h1=c1-c2,o=c1-c2; double *x=b->x,*x10=x+c1,*x01=x+c1+h1,*z=b->z; int64_t lo=b->lo,hi=b->hi;
  if(p->mode==0){ int64_t l=lo<o?o:lo; if(hi>l) memcpy(z+(l-o),x+l,sizeof(double)*(hi-l)); pre(x,x10,x01,lo,hi,h1,xi); }
  else if(p->mode==2){ int64_t h=hi<c2?hi:c2; double* y=x+o; for(int64_t k=lo;k<h;k++) y[k]+=g*x10[k]; }
  else if(p->mode==3){ int64_t m=hi<c2?hi:c2; int64_t j=lo; for(;j<m;j++) x10[j]=x01[j]+g*z[j]; for(;j<hi;j++) x10[j]=x01[j]; }
}
static int64_t extra_size(int n){ if(n<2||c_[n]<=BIG) return 0; return c_[n-2]+2*extra_size(n-1)+2*extra_size(n-2); }
typedef struct { double *x,*z; } nd_t;
static void apply_par(double* x,int n,double xi,double g,int nt,double* ex){
  if(nt<=1||c_[n]<=BIG){ jobs_t J; job_t j={x,NULL,n,0,0}; J.j=&j;J.xi=xi;J.g=g;J.mode=1; job_run(&J,0); return; }
  nd_t* lev[MAXN]; int64_t cnt[MAXN],cap[MAXN]; for(int i=0;i<MAXN;i++){lev[i]=NULL;cnt[i]=0;cap[i]=0;}
  #define PUSH(l,X) do{ if(cnt[l]==cap[l]){ cap[l]=cap[l]?2*cap[l]:64; lev[l]=(nd_t*)realloc(lev[l],sizeof(nd_t)*cap[l]); } lev[l][cnt[l]].x=(X); lev[l][cnt[l]].z=NULL; cnt[l]++; }while(0)
  PUSH(n,x); int nbig=n; job_t* leaf=NULL; int64_t nleaf=0,lcap=0; double* exp=ex;
  for(int l=n;l>=0;l--){ if(!cnt[l]) continue;
    if(c_[l]<=BIG){ for(int64_t k=0;k<cnt[l];k++){ if(nleaf==lcap){ lcap=lcap?2*lcap:1024; leaf=(job_t*)realloc(leaf,sizeof(job_t)*lcap);} leaf[nleaf].x=lev[l][k].x; leaf[nleaf].n=l; nleaf++; } continue; }
    nbig=l; int64_t c1=c_[l-1],c2=c_[l-2],h1=c1-c2; int64_t nc=(c1+CHUNK-1)/CHUNK; job_t* j=(job_t*)malloc(sizeof(job_t)*nc*cnt[l]); int64_t nj=0;
    for(int64_t k=0;k<cnt[l];k++){ lev[l][k].z=exp; exp+=c2; for(int64_t c=0;c<nc;c++){ j[nj].x=lev[l][k].x; j[nj].z=lev[l][k].z; j[nj].n=l; j[nj].lo=c*CHUNK; j[nj].hi=(c+1)*CHUNK<c1?(c+1)*CHUNK:c1; nj++; } }
    jobs_t J={j,xi,g,0}; parfor(nt,nj,job_run,&J); free(j);
    for(int64_t k=0;k<cnt[l];k++){ double* b=lev[l][k].x; PUSH(l-1,b); PUSH(l-1,b+c1+h1); PUSH(l-2,b+c1); PUSH(l-2,lev[l][k].z); }
  }
  { jobs_t J={leaf,xi,g,1}; parfor(nt,nleaf,job_run,&J); }
  for(int l=nbig;l<=n;l++){ if(!cnt[l]||c_[l]<=BIG) continue; int64_t c1=c_[l-1],c2=c_[l-2],h1=c1-c2;
    for(int md=2;md<=3;md++){ int64_t len=md==2?c2:h1; int64_t nc=(len+CHUNK-1)/CHUNK; job_t* j=(job_t*)malloc(sizeof(job_t)*nc*cnt[l]); int64_t nj=0;
      for(int64_t k=0;k<cnt[l];k++) for(int64_t c=0;c<nc;c++){ j[nj].x=lev[l][k].x; j[nj].z=lev[l][k].z; j[nj].n=l; j[nj].lo=c*CHUNK; j[nj].hi=(c+1)*CHUNK<len?(c+1)*CHUNK:len; nj++; }
      jobs_t J={j,xi,g,md}; parfor(nt,nj,job_run,&J); free(j); } }
  for(int i=0;i<MAXN;i++) free(lev[i]); free(leaf);
}
void tmd_open_apply(double* x,int n,double xi,double W,int nt){ init_c(); double* ex=(double*)malloc(sizeof(double)*(extra_size(n)+8)); apply_par(x,n,xi,W-1,nt,ex); free(ex); }

// ---- reduced basis ----
typedef struct { int N,K,P,nt; int64_t an,norb; int has0; uint32_t* idx0; uint32_t* mrep; uint8_t *cnt,*none; uint64_t* bm; uint32_t* pre; double *B,*ex; } tmd;
static uint32_t RT[4][4096]; static int rtN=-1;
static void init_rt(int n){ if(rtN==n) return; for(int c=0;c<4;c++) for(int b=0;b<4096;b++){ int64_t s=0; for(int i=0;i<12;i++) if(b>>i&1){ int p=i+12*c; int k=p>>1; if(k<n) s+= (p&1)? 2*c_[k]-CC(k-1) : c_[k]; } RT[c][b]=(uint32_t)s; } rtN=n; }
static inline uint32_t rk(uint64_t s){ return RT[0][s&4095]+RT[1][(s>>12)&4095]+RT[2][(s>>24)&4095]+RT[3][(s>>36)&4095]; }
static inline uint64_t rot2(uint64_t s,int t,int N2,uint64_t mask){ return t?(((s<<(2*t))|(s>>(N2-2*t)))&mask):s; }
static uint8_t rev8[256]; static void init_rev(void){ for(int i=0;i<256;i++){ int r=0; for(int k=0;k<8;k++) if(i>>k&1) r|=1<<(7-k); rev8[i]=(uint8_t)r; } }
static inline uint64_t revb(uint64_t x,int N2){ x=__builtin_bswap64(x); uint64_t y=0; for(int k=0;k<8;k++) y|=(uint64_t)rev8[(x>>(8*k))&255]<<(8*k); return y>>(64-N2); }
static inline uint32_t canon(uint64_t s,int N,uint64_t mask,int K,int P,int* phase,int* mult){ // s has at least one occupied bond
  int N2=2*N; uint32_t best=0xffffffffu; int ph=0,mu=0,bad=0; const uint64_t odd=0xaaaaaaaaaaaaaaaaull; uint64_t low=mask>>2;
  for(int ref=0;ref<2;ref++){ uint64_t z=ref?revb(s,N2):s; uint64_t w=z&odd; while(w){ int p=__builtin_ctzll(w); w&=w-1; int i=p>>1; int t=N-1-i; uint32_t m=rk(rot2(z,t,N2,mask)&low); int sg=(K&&(t&1))?-1:1; if(ref) sg*=P;
      if(m<best){best=m;ph=sg;mu=1;bad=0;} else if(m==best){mu++; if(sg!=ph) bad=1;} } }
  *phase=bad?0:ph; *mult=mu; return best; }
typedef struct { int64_t off; int nb; uint64_t s; } sub_t; // nb = # low bonds still free; if the bond nb is occupied then bond nb-1 must be empty
typedef struct { tmd* t; sub_t* s; int mode; uint32_t** rl; int64_t* rn; } bld_t;
static int64_t F_[100]; static void init_f(void){ F_[0]=1;F_[1]=2; for(int i=2;i<90;i++) F_[i]=F_[i-1]+F_[i-2]; } // # strings of nb free bonds
static void split(sub_t* o,int64_t* k,int64_t off,int nb,uint64_t s,int leaf){ if(nb<=leaf){ o[*k].off=off;o[*k].nb=nb<0?0:nb;o[*k].s=s;(*k)++;return; } split(o,k,off,nb-1,s,leaf); split(o,k,off+F_[nb-1],nb-2,s|(1ull<<(nb-1)),leaf); }
static inline void visit(bld_t* b,int64_t is,int64_t m,uint64_t s){ tmd* t=b->t; int N=t->N; uint64_t mask=(1ull<<(2*N))-1; int ph,mu;
  if(b->mode==0){ if(s&1ull) return; // ring: last pair 01 (bond 2N-1 occupied) forbids bond 0
    uint32_t c=canon(s|(1ull<<(2*N-1)),N,mask,t->K,t->P,&ph,&mu); if(c==(uint32_t)m&&ph!=0) b->rl[is][b->rn[is]++]=(uint32_t)m; }
  else { uint32_t fl=((s&3ull)==1ull)?0x40000000u:0u; if(s==0){ t->idx0[m]=t->has0?0u:(uint32_t)t->norb; return; }
    uint32_t c=canon(s,N,mask,t->K,t->P,&ph,&mu); if(ph==0){ t->idx0[m]=(uint32_t)t->norb; return; }
    uint32_t id=t->pre[c>>6]+(uint32_t)__builtin_popcountll(t->bm[c>>6]&((1ull<<(c&63))-1))+(uint32_t)t->has0; t->idx0[m]=id|fl|(ph<0?0x80000000u:0u); } }
static void enumr(bld_t* b,int64_t is,int64_t off,int nb,uint64_t s){ if(nb<=0){ visit(b,is,off,s); return; } if(nb==1){ visit(b,is,off,s); visit(b,is,off+1,s|1ull); return; } enumr(b,is,off,nb-1,s); enumr(b,is,off+F_[nb-1],nb-2,s|(1ull<<(nb-1))); }
static void bld_task(void* p,int64_t i){ bld_t* b=(bld_t*)p; sub_t* s=&b->s[i]; if(b->mode==0){ b->rl[i]=(uint32_t*)malloc(4*(F_[s->nb]+1)); b->rn[i]=0; } enumr(b,i,s->off,s->nb,s->s); if(b->mode==0) b->rl[i]=(uint32_t*)realloc(b->rl[i],4*(b->rn[i]+1)); }
static uint64_t unrank(int64_t m,int nb){ uint64_t s=0; while(nb>0){ if(m<F_[nb-1]) nb-=1; else { m-=F_[nb-1]; s|=1ull<<(nb-1); nb-=2; } } return s; }
typedef struct { tmd* t; int64_t chunk; } inf_t;
static void inf_task(void* p_,int64_t c){ inf_t* p=(inf_t*)p_; tmd* t=p->t; int N=t->N; uint64_t mask=(1ull<<(2*N))-1; int64_t nr=t->norb-t->has0; int64_t lo=c*p->chunk,hi=lo+p->chunk; if(hi>nr) hi=nr;
  for(int64_t i=lo;i<hi;i++){ uint64_t s=unrank(t->mrep[i],2*(N-1))|(1ull<<(2*N-1)); int ph,mu; canon(s,N,mask,t->K,t->P,&ph,&mu); t->cnt[i+t->has0]=(uint8_t)mu; t->none[i+t->has0]=(uint8_t)__builtin_popcountll(s); } }
tmd* tmd_new(int N,int K,int P,int nt){ init_c(); init_f(); init_rev(); init_rt(N-1); tmd* t=(tmd*)calloc(1,sizeof(tmd)); t->N=N;t->K=K;t->P=P;t->nt=nt;t->an=c_[N-1]; t->has0=(K==0&&P==1);
  int nb=2*(N-1); int leaf=nb>20?20:nb; sub_t* s=(sub_t*)malloc(sizeof(sub_t)*(F_[nb-leaf>0?nb-leaf+2:1]+8)); int64_t ns=0; split(s,&ns,0,nb,0,leaf);
  bld_t b; memset(&b,0,sizeof b); b.t=t;b.s=s;b.rl=(uint32_t**)calloc(ns,sizeof(void*)); b.rn=(int64_t*)calloc(ns,8); b.mode=0; parfor(nt,ns,bld_task,&b);
  int64_t nr=0; for(int64_t i=0;i<ns;i++) nr+=b.rn[i]; t->norb=nr+t->has0; t->mrep=(uint32_t*)malloc(4*(nr+1)); int64_t o=0; for(int64_t i=0;i<ns;i++){ memcpy(t->mrep+o,b.rl[i],4*b.rn[i]); o+=b.rn[i]; free(b.rl[i]); }
  int64_t nw=(t->an>>6)+2; t->bm=(uint64_t*)calloc(nw,8); t->pre=(uint32_t*)malloc(4*nw); for(int64_t i=0;i<nr;i++) t->bm[t->mrep[i]>>6]|=1ull<<(t->mrep[i]&63); uint32_t acc=0; for(int64_t i=0;i<nw;i++){ t->pre[i]=acc; acc+=(uint32_t)__builtin_popcountll(t->bm[i]); }
  t->idx0=(uint32_t*)malloc(4*t->an); b.mode=1; parfor(nt,ns,bld_task,&b); free(b.rl);free(b.rn);free(s);
  t->cnt=(uint8_t*)calloc(t->norb+1,1); t->none=(uint8_t*)calloc(t->norb+1,1); if(t->has0){ t->cnt[0]=(uint8_t)(2*N); t->none[0]=0; } inf_t inf={t,1<<15}; parfor(nt,(nr+32767)>>15,inf_task,&inf);
  t->B=(double*)malloc(8*t->an); t->ex=(double*)malloc(8*(extra_size(N-1)+8)); return t; }
void tmd_free(tmd* t){ if(!t) return; free(t->idx0);free(t->mrep);free(t->cnt);free(t->none);free(t->bm);free(t->pre);free(t->B);free(t->ex);free(t); }
int64_t tmd_dim(tmd* t){ return t->norb; }
void tmd_info(tmd* t,uint8_t* cnt,uint8_t* none){ memcpy(cnt,t->cnt,t->norb); memcpy(none,t->none,t->norb); }
typedef struct { tmd* t; const double* x; double *y,*w; const double* fN; int64_t chunk; double W; int mode; } mv_t;
static void mv_task(void* p_,int64_t c){ mv_t* p=(mv_t*)p_; tmd* t=p->t; int64_t lo=c*p->chunk,hi=lo+p->chunk;
  if(p->mode==0){ if(hi>t->norb) hi=t->norb; for(int64_t i=lo;i<hi;i++) p->w[i]=p->x[i]/p->fN[t->cnt[i]]; }
  else if(p->mode==1){ if(hi>t->an) hi=t->an; const uint32_t* id=t->idx0; const double* w=p->w; double* B=t->B; double f[2]={1.0,p->W}; for(int64_t m=lo;m<hi;m++){ uint32_t u=id[m]; union{double d;uint64_t u;} z; z.d=w[u&0x3fffffffu]*f[(u>>30)&1]; z.u^=((uint64_t)(u>>31))<<63; B[m]=z.d; } }
  else if(p->mode==2){ int h=t->has0; int64_t nr=t->norb-h; if(hi>nr) hi=nr; for(int64_t i=lo;i<hi;i++) p->y[i+h]=t->B[t->mrep[i]]*p->fN[t->cnt[i+h]]; } }
void tmd_apply(tmd* t,double xi,double W,const double* x,double* y,double* w){ int nt=t->norb>20000?t->nt:1; double fN[256]; fN[0]=1; for(int c=1;c<256;c++) fN[c]=sqrt(2.0*t->N/(double)c);
  double y0=0; if(t->has0){ double px[64]; for(int i=0;i<64;i++) px[i]=(i<=t->N)?pow(xi,t->N-i):0.0; for(int64_t i=0;i<t->norb;i++) y0+=px[t->none[i]]*fN[t->cnt[i]]*x[i]; }
  mv_t p; p.t=t;p.x=x;p.y=y;p.w=w;p.fN=fN;p.W=W; p.chunk=1<<15; p.mode=0; parfor(nt,(t->norb+p.chunk-1)/p.chunk,mv_task,&p); w[t->norb]=0.0;
  p.chunk=1<<17; p.mode=1; parfor(nt,(t->an+p.chunk-1)/p.chunk,mv_task,&p); apply_par(t->B,t->N-1,xi,W-1.0,nt,t->ex);
  p.chunk=1<<15; p.mode=2; parfor(nt,(t->norb-t->has0+p.chunk-1)/p.chunk,mv_task,&p); if(t->has0) y[0]=y0; }
// shift map: (S x)_{dst orbit r'} = sgn * x_{src orbit r},  r = orbit(S^{-1} s_{r'}) ; dir=+1: S (bond j->j+1), dir=-1: S^{-1}
typedef struct { tmd *s,*d; int dir; uint32_t* map; int64_t chunk; } sh_t;
static void sh_task(void* p_,int64_t c){ sh_t* p=(sh_t*)p_; tmd *t=p->d,*q=p->s; int N=t->N,N2=2*N; uint64_t mask=(1ull<<N2)-1; int h=t->has0; int64_t nr=t->norb-h; int64_t lo=c*p->chunk,hi=lo+p->chunk; if(hi>nr) hi=nr;
  for(int64_t i=lo;i<hi;i++){ uint64_t s=unrank(t->mrep[i],2*(N-1))|(1ull<<(N2-1)); uint64_t z=p->dir>0? ((s>>1)|(s<<(N2-1)))&mask : ((s<<1)|(s>>(N2-1)))&mask; int ph,mu; uint32_t c2=canon(z,N,mask,q->K,q->P,&ph,&mu);
    if(ph==0){ p->map[i+h]=0xffffffffu; continue; } uint32_t id=q->pre[c2>>6]+(uint32_t)__builtin_popcountll(q->bm[c2>>6]&((1ull<<(c2&63))-1))+(uint32_t)q->has0; p->map[i+h]=id|(ph<0?0x80000000u:0u); } if(h) p->map[0]=0; }
void tmd_shiftmap(tmd* src,tmd* dst,int dir,uint32_t* map){ sh_t p={src,dst,dir,map,1<<14}; parfor(dst->nt,(dst->norb-dst->has0+p.chunk-1)/p.chunk,sh_task,&p); if(dst->has0) map[0]=0; }
typedef struct { const uint32_t* map; const double* x; double* y; int64_t n,chunk; } ap_t;
static void ap_task(void* p_,int64_t c){ ap_t* p=(ap_t*)p_; int64_t lo=c*p->chunk,hi=lo+p->chunk; if(hi>p->n) hi=p->n; for(int64_t i=lo;i<hi;i++){ uint32_t u=p->map[i]; double v=p->x[u&0x7fffffffu]; p->y[i]=(u>>31)?-v:v; } }
void tmd_permute(const uint32_t* map,const double* x,double* y,int64_t n,int nt){ ap_t p={map,x,y,n,1<<16}; parfor(n>200000?nt:1,(n+p.chunk-1)/p.chunk,ap_task,&p); }
