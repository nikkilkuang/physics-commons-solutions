// Symmetric row-to-row transfer matrix of the square-lattice monomer-dimer model with aligning interactions
// on a cylinder of even circumference L, reduced to momentum K in {0,pi} and bond-centred reflection parity P.
//
// Cut states (between two rows): each site is '0' (nothing), 'v' (vertical dimer crossing the cut) or belongs to a
// linked pair 'LR' (two parallel horizontal dimers, one in each row, on the same bond; weight W-1 for the link, because
// W^{hh'} = 1 + (W-1) h h').  With g = sqrt(W-1) shared between the two rows and sqrt(W)^{#adjacent vv} on each side the
// matrix T = sqrt(D) A sqrt(D) is real symmetric.
// Open chain of n sites: a[n] = 2a[n-1]+a[n-2] states, rank ordered by the last token: [.0][.v][.LR].
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>
#include <math.h>
#include <stdio.h>

#define MAXN 40
static int64_t a[MAXN], fb[MAXN];
static int initdone = 0;
static void init_a(void){ if(initdone) return; a[0]=1;a[1]=2;fb[0]=1;fb[1]=1; for(int i=2;i<MAXN;i++){a[i]=2*a[i-1]+a[i-2];fb[i]=fb[i-1]+fb[i-2];} initdone=1; }

// ---------- fork-join parallel for ----------
typedef void (*taskfn)(void*, int64_t);
typedef struct { taskfn f; void* arg; atomic_llong next; int64_t n; } pf_t;
static void* pf_worker(void* p_){ pf_t* p=(pf_t*)p_; for(;;){ int64_t i=atomic_fetch_add(&p->next,1); if(i>=p->n) break; p->f(p->arg,i);} return NULL; }
static void parfor(int nt, int64_t n, taskfn f, void* arg){
  if(nt<=1 || n<=1){ for(int64_t i=0;i<n;i++) f(arg,i); return; }
  pf_t p; p.f=f; p.arg=arg; p.n=n; atomic_init(&p.next,0);
  pthread_t th[256]; int k = nt<256?nt:256; if(k>n) k=(int)n;
  for(int i=1;i<k;i++) pthread_create(&th[i],NULL,pf_worker,&p);
  pf_worker(&p);
  for(int i=1;i<k;i++) pthread_join(th[i],NULL);
}

// ---------- in-place application of A^{(n)} ----------
static inline __attribute__((always_inline)) void mix_pre(double* restrict x0,double* restrict xv,double* restrict xp,int64_t m,int64_t q,double xi,double g){
  for(int64_t j=0;j<q;j++){ double t=x0[j]; xp[j]=t+g*xp[j]; x0[j]=xi*t+xv[j]; xv[j]=t; }
  for(int64_t j=q;j<m;j++){ double t=x0[j]; x0[j]=xi*t+xv[j]; xv[j]=t; }
}
static inline __attribute__((always_inline)) void mix_post(double* restrict x0,double* restrict xp,int64_t q,double g){
  for(int64_t j=0;j<q;j++){ double t=xp[j]; x0[j]+=t; xp[j]=g*t; }
}
static inline __attribute__((always_inline)) void A1(double* x,double xi){ double t=x[0]; x[0]=xi*t+x[1]; x[1]=t; }
static inline __attribute__((always_inline)) void A2(double* x,double xi,double g){
  mix_pre(x,x+2,x+4,2,1,xi,g); A1(x,xi); A1(x+2,xi); mix_post(x,x+4,1,g); }
static inline __attribute__((always_inline)) void A3(double* x,double xi,double g){
  mix_pre(x,x+5,x+10,5,2,xi,g); A2(x,xi,g); A2(x+5,xi,g); A1(x+10,xi); mix_post(x,x+10,2,g); }
static void A4(double* x,double xi,double g){
  mix_pre(x,x+12,x+24,12,5,xi,g); A3(x,xi,g); A3(x+12,xi,g); A2(x+24,xi,g); mix_post(x,x+24,5,g); }
static void A_rec(double* x,int n,double xi,double g){
  switch(n){ case 0: return; case 1: A1(x,xi); return; case 2: A2(x,xi,g); return; case 3: A3(x,xi,g); return; case 4: A4(x,xi,g); return; }
  int64_t m=a[n-1], q=a[n-2]; double *xv=x+m,*xp=x+2*m;
  mix_pre(x,xv,xp,m,q,xi,g);
  A_rec(x,n-1,xi,g); A_rec(xv,n-1,xi,g); A_rec(xp,n-2,xi,g);
  mix_post(x,xp,q,g);
}
// projected: outputs only valid for states without 'v'
static void P_rec(double* x,int n,double xi,double g){
  if(n==0) return; if(n==1){ x[0]=xi*x[0]+x[1]; return; }
  int64_t m=a[n-1], q=a[n-2]; double *xv=x+m,*xp=x+2*m;
  for(int64_t j=0;j<q;j++){ double t=x[j]; xp[j]=t+g*xp[j]; x[j]=xi*t+xv[j]; }
  for(int64_t j=q;j<m;j++) x[j]=xi*x[j]+xv[j];
  P_rec(x,n-1,xi,g); P_rec(xp,n-2,xi,g);
  mix_post(x,xp,q,g);
}
#define BIG 1500000
#define CHUNK 65536
typedef struct { double* x; int n; int64_t lo,hi; } job_t;
typedef struct { job_t* j; double xi,g; int mode; } jobs_t; // mode 0: A pre,1: A leaf,2: post,3: P pre,4: P leaf
static void job_run(void* p_, int64_t i){
  jobs_t* p=(jobs_t*)p_; job_t* b=&p->j[i]; double xi=p->xi,g=p->g;
  if(p->mode==1){ A_rec(b->x,b->n,xi,g); return; }
  if(p->mode==4){ P_rec(b->x,b->n,xi,g); return; }
  int64_t m=a[b->n-1], q=a[b->n-2]; double *x0=b->x,*xv=b->x+m,*xp=b->x+2*m; int64_t lo=b->lo,hi=b->hi;
  if(p->mode==0){
    int64_t qq = q<lo?lo:(q>hi?hi:q);
    mix_pre(x0+lo,xv+lo,xp+lo,hi-lo,qq-lo,xi,g);
  } else if(p->mode==2){ if(lo<q){ if(hi>q) hi=q; mix_post(x0+lo,xp+lo,hi-lo,g);} }
  else if(p->mode==3){
    int64_t qq = q<lo?lo:(q>hi?hi:q);
    for(int64_t j=lo;j<qq;j++){ double t=x0[j]; xp[j]=t+g*xp[j]; x0[j]=xi*t+xv[j]; }
    for(int64_t j=qq;j<hi;j++) x0[j]=xi*x0[j]+xv[j];
  }
}
static void apply_par(double* x,int n,double xi,double g,int nt,int proj){
  if(nt<=1 || a[n]<=BIG){ if(proj) P_rec(x,n,xi,g); else A_rec(x,n,xi,g); return; }
  // breadth-first block lists by level
  double** lev[MAXN]; int64_t cnt[MAXN]; for(int i=0;i<MAXN;i++){lev[i]=NULL;cnt[i]=0;}
  int64_t cap=1; for(int i=n;i>0 && a[i]>BIG/6;i--) cap*=3; if(cap>4000000) cap=4000000;
  for(int i=0;i<=n;i++) lev[i]=(double**)malloc(sizeof(double*)*( (a[n]/a[i>0?i:1])*4+16 ));
  lev[n][cnt[n]++]=x; int nbig=n;
  job_t* leaf=(job_t*)malloc(sizeof(job_t)*(a[n]/(BIG/12)+1024)*4); int64_t nleaf=0;
  for(int l=n;l>=0;l--){
    if(cnt[l]==0) continue;
    if(a[l]<=BIG){ for(int64_t k=0;k<cnt[l];k++){ leaf[nleaf].x=lev[l][k]; leaf[nleaf].n=l; nleaf++; } continue; }
    nbig=l;
    int64_t m=a[l-1]; int64_t nc=(m+CHUNK-1)/CHUNK; job_t* j=(job_t*)malloc(sizeof(job_t)*nc*cnt[l]); int64_t nj=0;
    for(int64_t k=0;k<cnt[l];k++) for(int64_t c=0;c<nc;c++){ j[nj].x=lev[l][k]; j[nj].n=l; j[nj].lo=c*CHUNK; j[nj].hi=(c+1)*CHUNK<m?(c+1)*CHUNK:m; nj++; }
    jobs_t J={j,xi,g,proj?3:0}; parfor(nt,nj,job_run,&J); free(j);
    for(int64_t k=0;k<cnt[l];k++){ double* b=lev[l][k]; lev[l-1][cnt[l-1]++]=b; if(!proj) lev[l-1][cnt[l-1]++]=b+m; lev[l-2][cnt[l-2]++]=b+2*m; }
  }
  { jobs_t J={leaf,xi,g,proj?4:1}; parfor(nt,nleaf,job_run,&J); }
  for(int l=nbig;l<=n;l++){
    if(cnt[l]==0 || a[l]<=BIG) continue;
    int64_t q=a[l-2]; int64_t nc=(q+CHUNK-1)/CHUNK; job_t* j=(job_t*)malloc(sizeof(job_t)*nc*cnt[l]); int64_t nj=0;
    for(int64_t k=0;k<cnt[l];k++) for(int64_t c=0;c<nc;c++){ j[nj].x=lev[l][k]; j[nj].n=l; j[nj].lo=c*CHUNK; j[nj].hi=(c+1)*CHUNK<q?(c+1)*CHUNK:q; nj++; }
    jobs_t J={j,xi,g,2}; parfor(nt,nj,job_run,&J); free(j);
  }
  for(int i=0;i<=n;i++) free(lev[i]); free(leaf);
}
// exported for tests: in-place A on an open chain
void tm_open_apply(double* x,int n,double xi,double g,int nt,int proj){ init_a(); apply_par(x,n,xi,g,nt,proj); }

// ---------- symmetry-reduced basis ----------
typedef struct {
  int L,n,K,P,nt; int64_t an; int64_t nV,nN,norb;
  uint32_t* idx0;      // size an: orbit of (m,'0') with sign in bit 31; excluded -> norb
  uint32_t* mrep;      // size nV: rank m such that (m,'v') is the representative
  uint8_t *cnt,*nvv,*nv,*npair; // per orbit: stabiliser order, # adjacent vv, # v, # linked pairs
  // N-type (no v)
  int64_t nNopen; uint32_t* No_m; int32_t* No_k; int8_t* No_s; // open no-v states of length n=L-1, in block ranking
  int64_t nNring; int32_t* Nr_k; int8_t* Nr_s; uint64_t* Nr_R; // ring no-v states: first fb[L] open (f-rank order), then fb[L-2] wrap
  double* B; // work block
} tmb;

static uint32_t TV[2][8192]; static int tabn=-1; // rank tables: sum a[i]
static void init_tab(int n){ if(tabn==n) return; for(int c=0;c<2;c++) for(int b=0;b<8192;b++){ int64_t s=0; for(int i=0;i<13;i++) if(b>>i&1){ int p=i+13*c; if(p<n) s+=a[p]; } TV[c][b]=(uint32_t)s; } tabn=n; }
static inline uint32_t rk(uint32_t V,uint32_t R){ return TV[0][V&8191]+TV[1][(V>>13)&8191]+2*(TV[0][R&8191]+TV[1][(R>>13)&8191]); }
static inline uint32_t rotl(uint32_t x,int t,int L,uint32_t mask){ return t? (((x<<t)|(x>>(L-t)))&mask) : x; }
static inline uint32_t rev(uint32_t x,int L){ uint32_t r=0; for(int i=0;i<L;i++) r|=((x>>i)&1u)<<(L-1-i); return r; }
static uint8_t rev8[256]; static void init_rev(void){ for(int i=0;i<256;i++) rev8[i]=(uint8_t)rev(i,8); }
static inline uint32_t revf(uint32_t x,int L){ uint32_t r=((uint32_t)rev8[x&255]<<24)|((uint32_t)rev8[(x>>8)&255]<<16)|((uint32_t)rev8[(x>>16)&255]<<8)|rev8[x>>24]; return r>>(32-L); }
// canonical form of a ring state with at least one v; returns min rank, phase (0 if incompatible) and multiplicity
static inline uint32_t canonV(uint32_t V,uint32_t R,int L,uint32_t mask,int K,int P,int* phase,int* mult){
  uint32_t best=0xffffffffu; int ph=0,mu=0,bad=0;
  uint32_t Lb=((R>>1)|(R<<(L-1)))&mask; uint32_t V2=revf(V,L), R2=revf(Lb,L);
  for(int ref=0;ref<2;ref++){
    uint32_t v=ref?V2:V, r=ref?R2:R; uint32_t w=v;
    while(w){ int p=__builtin_ctz(w); w&=w-1; int t=(L-1-p); uint32_t vv=rotl(v,t,L,mask), rr=rotl(r,t,L,mask);
      uint32_t m=rk(vv&(mask>>1),rr); int s=(K&&(t&1))?-1:1; if(ref) s*=P;
      if(m<best){best=m;ph=s;mu=1;bad=0;} else if(m==best){mu++; if(s!=ph) bad=1;} }
  }
  *phase=bad?0:ph; *mult=mu; return best;
}
static inline uint64_t canonN(uint32_t R,int L,uint32_t mask,int K,int P,int* phase,int* mult){
  uint32_t best=0xffffffffu; int ph=0,mu=0,bad=0; uint32_t Lb=((R>>1)|(R<<(L-1)))&mask; uint32_t R2=revf(Lb,L);
  for(int ref=0;ref<2;ref++){ uint32_t r=ref?R2:R; for(int t=0;t<L;t++){ uint32_t rr=rotl(r,t,L,mask); int s=(K&&(t&1))?-1:1; if(ref) s*=P;
      if(rr<best){best=rr;ph=s;mu=1;bad=0;} else if(rr==best){mu++; if(s!=ph) bad=1;} } }
  *phase=bad?0:ph; *mult=mu; return best;
}
typedef struct { int64_t off; int n; uint32_t V,R; } sub_t;
static void split(sub_t* out,int64_t* k,int64_t off,int n,uint32_t V,uint32_t R,int nleaf){
  if(n<=nleaf){ out[*k].off=off; out[*k].n=n; out[*k].V=V; out[*k].R=R; (*k)++; return; }
  split(out,k,off,n-1,V,R,nleaf); split(out,k,off+a[n-1],n-1,V|(1u<<(n-1)),R,nleaf); split(out,k,off+2*a[n-1],n-2,V,R|(1u<<(n-1)),nleaf);
}
typedef struct { tmb* t; sub_t* s; int mode; uint32_t** rl; int64_t* rn; uint64_t* bm; uint32_t* pre; uint64_t* nkey; } bld_t;
static void enumr(bld_t* b,int64_t is,int64_t off,int n,uint32_t V,uint32_t R);
static inline void visit(bld_t* b,int64_t is,int64_t m,uint32_t V,uint32_t R){
  tmb* t=b->t; int L=t->L; uint32_t mask=(L==32)?0xffffffffu:((1u<<L)-1); int ph,mu;
  if(b->mode==0){ uint32_t c=canonV(V|(1u<<(L-1)),R,L,mask,t->K,t->P,&ph,&mu); if(c==(uint32_t)m && ph!=0){ b->rl[is][b->rn[is]++]=(uint32_t)m; } }
  else { if(V){ uint32_t c=canonV(V,R,L,mask,t->K,t->P,&ph,&mu); if(ph==0){ t->idx0[m]=(uint32_t)t->norb; return; }
      uint64_t w=b->bm[c>>6]; uint32_t id=b->pre[c>>6]+(uint32_t)__builtin_popcountll(w&((1ull<<(c&63))-1)); t->idx0[m]=id|(ph<0?0x80000000u:0u); }
    else { uint64_t c=canonN(R,L,mask,t->K,t->P,&ph,&mu); if(ph==0){ t->idx0[m]=(uint32_t)t->norb; return; }
      int64_t lo=0,hi=t->nN-1; while(lo<hi){ int64_t md=(lo+hi)/2; if(b->nkey[md]<c) lo=md+1; else hi=md; } t->idx0[m]=(uint32_t)(t->nV+lo)|(ph<0?0x80000000u:0u); } }
}
static void enumr(bld_t* b,int64_t is,int64_t off,int n,uint32_t V,uint32_t R){
  if(n==0){ visit(b,is,off,V,R); return; }
  if(n==1){ visit(b,is,off,V,R); visit(b,is,off+1,V|1u,R); return; }
  enumr(b,is,off,n-1,V,R); enumr(b,is,off+a[n-1],n-1,V|(1u<<(n-1)),R); enumr(b,is,off+2*a[n-1],n-2,V,R|(1u<<(n-1)));
}
static void bld_task(void* p,int64_t i){ bld_t* b=(bld_t*)p; sub_t* s=&b->s[i]; if(b->mode==0){ b->rl[i]=(uint32_t*)malloc(sizeof(uint32_t)*(a[s->n])); b->rn[i]=0; } enumr(b,i,s->off,s->n,s->V,s->R);
  if(b->mode==0) b->rl[i]=(uint32_t*)realloc(b->rl[i],sizeof(uint32_t)*(b->rn[i]+1)); }
static void unrank(int64_t m,int n,uint32_t* V,uint32_t* R){ uint32_t v=0,r=0; while(n>0){ int64_t q=a[n-1]; if(m<q){ n-=1; } else if(m<2*q){ m-=q; v|=1u<<(n-1); n-=1; } else { m-=2*q; r|=1u<<(n-1); n-=2; } } *V=v; *R=r; }
typedef struct { tmb* t; int64_t chunk; } inf_t;
static void inf_task(void* p_,int64_t c){ inf_t* p=(inf_t*)p_; tmb* t=p->t; int L=t->L; uint32_t mask=(1u<<L)-1; int64_t lo=c*p->chunk,hi=lo+p->chunk; if(hi>t->nV) hi=t->nV;
  for(int64_t i=lo;i<hi;i++){ uint32_t V,R; unrank(t->mrep[i],t->n,&V,&R); V|=1u<<(L-1); int ph,mu; canonV(V,R,L,mask,t->K,t->P,&ph,&mu); t->cnt[i]=(uint8_t)mu; t->nvv[i]=(uint8_t)__builtin_popcount(V&rotl(V,1,L,mask)); t->nv[i]=(uint8_t)__builtin_popcount(V); t->npair[i]=(uint8_t)__builtin_popcount(R); } }
static int cmp64(const void* x,const void* y){ uint64_t p=*(const uint64_t*)x,q=*(const uint64_t*)y; return p<q?-1:(p>q); }
static void ringN(int n,uint32_t R,uint32_t* out,int64_t* k){ if(n<=0){ out[(*k)++]=R; return; } if(n==1){ out[(*k)++]=R; return; } ringN(n-1,R,out,k); ringN(n-2,R|(1u<<(n-1)),out,k); }

tmb* tm_new(int L,int K,int P,int nt){
  init_a(); init_rev(); tmb* t=(tmb*)calloc(1,sizeof(tmb)); t->L=L; t->n=L-1; t->K=K; t->P=P; t->nt=nt; t->an=a[L-1]; init_tab(L-1);
  uint32_t mask=(1u<<L)-1;
  // N-type ring states: open (no wrap pair) in f-rank order, then wrap pair (L-end at site L-1, R-end at site 0) with middle sites 1..L-2
  int64_t nr=fb[L]+fb[L-2]; uint32_t* ring=(uint32_t*)malloc(sizeof(uint32_t)*nr); int64_t k=0; ringN(L,0,ring,&k); int64_t k2=0; uint32_t* mid=(uint32_t*)malloc(sizeof(uint32_t)*fb[L-2]); ringN(L-2,0,mid,&k2);
  for(int64_t i=0;i<k2;i++) ring[k++]=(mid[i]<<1)|1u; free(mid);
  t->nNring=nr; t->Nr_k=(int32_t*)malloc(sizeof(int32_t)*nr); t->Nr_s=(int8_t*)malloc(nr); t->Nr_R=(uint64_t*)malloc(sizeof(uint64_t)*nr);
  uint64_t* keys=(uint64_t*)malloc(sizeof(uint64_t)*nr); int64_t nk=0;
  for(int64_t i=0;i<nr;i++){ int ph,mu; uint64_t c=canonN(ring[i],L,mask,K,P,&ph,&mu); if(ph!=0 && c==ring[i]) keys[nk++]=c; }
  qsort(keys,nk,sizeof(uint64_t),cmp64); t->nN=nk;
  // V-type representatives
  int nleaf=t->n>11?11:t->n; int64_t ncap=1; { int64_t c0=a[t->n]/a[nleaf>0?nleaf:1]*4+64; ncap=c0; }
  sub_t* s=(sub_t*)malloc(sizeof(sub_t)*ncap); int64_t ns=0; split(s,&ns,0,t->n,0,0,nleaf);
  bld_t b; memset(&b,0,sizeof b); b.t=t; b.s=s; b.rl=(uint32_t**)calloc(ns,sizeof(uint32_t*)); b.rn=(int64_t*)calloc(ns,sizeof(int64_t)); b.nkey=keys; b.mode=0;
  parfor(nt,ns,bld_task,&b); int64_t nV=0; for(int64_t i=0;i<ns;i++) nV+=b.rn[i]; t->nV=nV; t->norb=nV+nk;
  t->mrep=(uint32_t*)malloc(sizeof(uint32_t)*(nV+1)); int64_t o=0; for(int64_t i=0;i<ns;i++){ memcpy(t->mrep+o,b.rl[i],sizeof(uint32_t)*b.rn[i]); o+=b.rn[i]; free(b.rl[i]); }
  int64_t nw=(t->an>>6)+2; b.bm=(uint64_t*)calloc(nw,8); b.pre=(uint32_t*)malloc(sizeof(uint32_t)*nw);
  for(int64_t i=0;i<nV;i++) b.bm[t->mrep[i]>>6]|=1ull<<(t->mrep[i]&63); uint32_t acc=0; for(int64_t i=0;i<nw;i++){ b.pre[i]=acc; acc+=(uint32_t)__builtin_popcountll(b.bm[i]); }
  t->idx0=(uint32_t*)malloc(sizeof(uint32_t)*t->an); b.mode=1; parfor(nt,ns,bld_task,&b);
  t->cnt=(uint8_t*)calloc(t->norb+1,1); t->nvv=(uint8_t*)calloc(t->norb+1,1); t->nv=(uint8_t*)calloc(t->norb+1,1); t->npair=(uint8_t*)calloc(t->norb+1,1);
  inf_t inf={t,1<<16}; parfor(nt,(nV+65535)>>16,inf_task,&inf);
  for(int64_t i=0;i<nk;i++){ int ph,mu; canonN((uint32_t)keys[i],L,mask,K,P,&ph,&mu); t->cnt[nV+i]=(uint8_t)mu; t->npair[nV+i]=(uint8_t)__builtin_popcount((uint32_t)keys[i]); }
  // ring no-v map
  for(int64_t i=0;i<nr;i++){ int ph,mu; uint64_t c=canonN(ring[i],L,mask,K,P,&ph,&mu); t->Nr_R[i]=ring[i]; if(ph==0){ t->Nr_k[i]=-1; t->Nr_s[i]=0; continue; } int64_t lo=0,hi=nk-1; while(lo<hi){ int64_t md=(lo+hi)/2; if(keys[md]<c) lo=md+1; else hi=md; } t->Nr_k[i]=(int32_t)lo; t->Nr_s[i]=(int8_t)ph; }
  // open no-v states of length L-1 followed by '0'
  int64_t no=fb[L-1]; uint32_t* op=(uint32_t*)malloc(sizeof(uint32_t)*no); int64_t k3=0; ringN(L-1,0,op,&k3); t->No_m=(uint32_t*)malloc(sizeof(uint32_t)*no); t->No_k=(int32_t*)malloc(sizeof(int32_t)*no); t->No_s=(int8_t*)malloc(no); t->nNopen=no;
  for(int64_t i=0;i<no;i++){ uint32_t m=rk(0,op[i]); t->No_m[i]=m; int ph,mu; uint64_t c=canonN(op[i],L,mask,K,P,&ph,&mu); if(ph==0){ t->No_k[i]=-1; t->No_s[i]=0; continue; } int64_t lo=0,hi=nk-1; while(lo<hi){ int64_t md=(lo+hi)/2; if(keys[md]<c) lo=md+1; else hi=md; } t->No_k[i]=(int32_t)lo; t->No_s[i]=(int8_t)ph; }
  free(op); free(ring); free(keys); free(b.bm); free(b.pre); free(b.rl); free(b.rn); free(s);
  t->B=(double*)malloc(sizeof(double)*t->an);
  return t;
}
void tm_free(tmb* t){ if(!t) return; free(t->idx0); free(t->mrep); free(t->cnt); free(t->nvv); free(t->nv); free(t->npair); free(t->No_m); free(t->No_k); free(t->No_s); free(t->Nr_k); free(t->Nr_s); free(t->Nr_R); free(t->B); free(t); }
int64_t tm_dim(tmb* t){ return t->norb; }
int64_t tm_nV(tmb* t){ return t->nV; }
void tm_info(tmb* t,uint8_t* cnt,uint8_t* nvv,uint8_t* nv,uint8_t* np){ memcpy(cnt,t->cnt,t->norb); memcpy(nvv,t->nvv,t->norb); memcpy(nv,t->nv,t->norb); memcpy(np,t->npair,t->norb); }

// no-v periodic application (small), f-ranking: [.0: fb[n-1]][.LR: fb[n-2]]
static void N_rec(double* x,int n,double xi,double g){ if(n<=0) return; if(n==1){ x[0]*=xi; return; } int64_t m=fb[n-1],q=fb[n-2]; double* xp=x+m; for(int64_t j=0;j<q;j++) xp[j]=x[j]+g*xp[j]; for(int64_t j=0;j<m;j++) x[j]*=xi; N_rec(x,n-1,xi,g); N_rec(xp,n-2,xi,g); for(int64_t j=0;j<q;j++){ double t=xp[j]; x[j]+=t; xp[j]=g*t; } }

typedef struct { tmb* t; const double* x; double* y; double* w; const double* fN; int64_t chunk; double lW; int mode; double* tabD; } mv_t;
static void mv_task(void* p_,int64_t c){ mv_t* p=(mv_t*)p_; tmb* t=p->t; int64_t lo=c*p->chunk, hi=lo+p->chunk;
  if(p->mode==0){ if(hi>t->norb) hi=t->norb; for(int64_t i=lo;i<hi;i++) p->w[i]=p->x[i]*p->tabD[t->nvv[i]]/p->fN[t->cnt[i]]; }
  else if(p->mode==1){ if(hi>t->an) hi=t->an; const uint32_t* id=t->idx0; const double* w=p->w; double* B=t->B; for(int64_t m=lo;m<hi;m++){ uint32_t u=id[m]; union{double d;uint64_t u;} z; z.d=w[u&0x7fffffffu]; z.u^=((uint64_t)(u>>31))<<63; B[m]=z.d; } }
  else if(p->mode==2){ if(hi>t->nV) hi=t->nV; for(int64_t i=lo;i<hi;i++) p->y[i]=t->B[t->mrep[i]]*p->tabD[t->nvv[i]]*p->fN[t->cnt[i]]; }
  else if(p->mode==3){ if(hi>t->an) hi=t->an; memset(t->B+lo,0,sizeof(double)*(hi-lo)); }
  else if(p->mode==4){ if(hi>t->nV) hi=t->nV; for(int64_t i=lo;i<hi;i++) t->B[t->mrep[i]]=p->x[i]*p->tabD[t->nvv[i]]*p->fN[t->cnt[i]]; }
}
// y = T x ; w: work array of size norb+1.  wh = extra fugacity per horizontal dimer (1 for the model), entering as
// g -> pair amplitude: a horizontal dimer has weight wh, i.e. d = wh |p><p|.  Implemented through scaling below.
void tm_apply(tmb* t,double xi,double W,const double* x,double* y,double* w){
  int nt=t->norb>20000?t->nt:1; double g=sqrt(W-1.0); double fN[256]; for(int c=1;c<256;c++) fN[c]=sqrt(2.0*t->L/(double)c); fN[0]=1.0;
  double tabD[64]; for(int i=0;i<64;i++) tabD[i]=pow(W,0.5*i);
  mv_t p; p.t=t; p.x=x; p.y=y; p.w=w; p.fN=fN; p.tabD=tabD; p.lW=0; p.chunk=1<<15;
  p.mode=0; parfor(nt,(t->norb+p.chunk-1)/p.chunk,mv_task,&p); w[t->norb]=0.0;
  p.chunk=1<<17; p.mode=1; parfor(nt,(t->an+p.chunk-1)/p.chunk,mv_task,&p);
  apply_par(t->B,t->n,xi,g,nt,0);
  p.chunk=1<<15; p.mode=2; parfor(nt,(t->nV+p.chunk-1)/p.chunk,mv_task,&p);
  // N rows
  p.chunk=1<<17; p.mode=3; parfor(nt,(t->an+p.chunk-1)/p.chunk,mv_task,&p);
  p.chunk=1<<15; p.mode=4; parfor(nt,(t->nV+p.chunk-1)/p.chunk,mv_task,&p);
  apply_par(t->B,t->n,xi,g,nt,1);
  double* yN=y+t->nV; for(int64_t k=0;k<t->nN;k++) yN[k]=0.0;
  for(int64_t i=0;i<t->nNopen;i++){ int32_t k=t->No_k[i]; if(k>=0) yN[k]+=t->No_s[i]*t->B[t->No_m[i]]/fN[t->cnt[t->nV+k]]; }
  // N -> N on the ring
  int L=t->L; int64_t fo=fb[L],fw=fb[L-2]; double* r=(double*)malloc(sizeof(double)*(fo+2*fw)); double* z=r+fo+fw; const double* xN=x+t->nV;
  for(int64_t i=0;i<fo+fw;i++){ int32_t k=t->Nr_k[i]; r[i]=(k>=0)? t->Nr_s[i]*xN[k]/fN[t->cnt[t->nV+k]] : 0.0; }
  // map (0,mid,0) -> f-rank in the open ring list: R bits of mid shifted by one site; f-rank = sum fb[i] over R bits
  for(int64_t j=0;j<fw;j++){ uint64_t R=t->Nr_R[fo+j]&~1ull; int64_t rr=0; uint64_t q=R; while(q){ int b=__builtin_ctzll(q); q&=q-1; rr+=fb[b]; } z[j]=r[rr]+g*r[fo+j]; }
  N_rec(r,L,xi,g); N_rec(z,L-2,xi,g);
  for(int64_t j=0;j<fw;j++){ uint64_t R=t->Nr_R[fo+j]&~1ull; int64_t rr=0; uint64_t q=R; while(q){ int b=__builtin_ctzll(q); q&=q-1; rr+=fb[b]; } r[rr]+=z[j]; r[fo+j]=g*z[j]; }
  for(int64_t i=0;i<fo+fw;i++){ int32_t k=t->Nr_k[i]; if(k>=0) yN[k]+=t->Nr_s[i]*r[i]/fN[t->cnt[t->nV+k]]; }
  free(r);
}
