# one-off patch of rsos.c: temporal blocking along the last dimension (option -tb N, N even), spin barrier, HASHRNG debug build, config checksum
p='./src/rsos.c'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("// ---------- update kernel ----------\n","""#ifdef HASHRNG // debug: random bits are a hash of (site vector, half-step, lane word); any valid update order must give identical configurations
static __thread uint64_t hk_step; static __thread long hk_row;
#undef RND
#define RND(r,x) do{V _k=_mm512_add_epi64(_mm512_set1_epi64((long long)((hk_step<<40)^((uint64_t)(hk_row*n1+i)<<3))),_mm512_set_epi64(7,6,5,4,3,2,1,0));_k=_mm512_mullo_epi64(_k,_mm512_set1_epi64(0x9e3779b97f4a7c15ull));_k=_mm512_mullo_epi64(_mm512_xor_si512(_k,_mm512_srli_epi64(_k,30)),_mm512_set1_epi64(0xbf58476d1ce4e5b9ull));_k=_mm512_mullo_epi64(_mm512_xor_si512(_k,_mm512_srli_epi64(_k,27)),_mm512_set1_epi64(0x94d049bb133111ebull));x=_mm512_xor_si512(_k,_mm512_srli_epi64(_k,31));}while(0)
#endif
// ---------- update kernel ----------
""")
rep("INL void do_row(TH*t,RNG*r,int c,long row,const int*x,int o){ // o: offset of the active sites in this row\n","INL void do_row(TH*t,RNG*r,int c,long row,const int*x,int o){ // o: offset of the active sites in this row\n#ifdef HASHRNG\n  hk_row=row;\n#endif\n")
rep("static void half(TH*t,int c){\n  RNG r=t->r; int lo[D],hi[D],a[D],x[D];\n  for(int j=1;j<D;j++){lo[j]=0;hi[j]=l[j];}","static void half(TH*t,int c,int za,int zb){ // restricted to za<=x_D<zb\n  RNG r=t->r; int lo[D],hi[D],a[D],x[D];\n  for(int j=1;j<D;j++){lo[j]=0;hi[j]=l[j];} lo[D-1]=za;hi[D-1]=zb;")
old=s[s.index("static pthread_barrier_t bar; static volatile int cmd;"):s.index("static void*worker(void*a)")]
new='''static pthread_barrier_t bar; static volatile int cmd; static volatile long nsw; static int TB=0; static long hstep0=0;
static _Atomic int sb_cnt=0; static _Atomic unsigned sb_gen=0;
static void sbar(void){ if(T==1)return; unsigned g=__atomic_load_n(&sb_gen,__ATOMIC_ACQUIRE); if(__atomic_add_fetch(&sb_cnt,1,__ATOMIC_ACQ_REL)==T){__atomic_store_n(&sb_cnt,0,__ATOMIC_RELAXED);__atomic_add_fetch(&sb_gen,1,__ATOMIC_RELEASE);} else {int k=0;while(__atomic_load_n(&sb_gen,__ATOMIC_ACQUIRE)==g){_mm_pause();if(++k>20000){sched_yield();k=10000;}}} }
#ifdef HASHRNG
#define SETSTEP(u) hk_step=(u)
#else
#define SETSTEP(u) (void)(u)
#endif
static void plane(TH*t,int p_,int c,long h){ SETSTEP(h); half(t,c,p_,p_+1); if(p_==0&&c==0&&t->id==0)ref_update(); }
static void pass(TH*t,int tb,long h0){ // tb half-steps (even), wavefront over the planes of the last dimension; order respects every neighbour dependency
  int Z=l[D-1];
  for(int z=0;z<Z+tb-1;z++)for(int u=0;u<tb;u++){int p_=z-u;if(p_<u||p_>Z-1-u)continue; plane(t,p_,u&1,h0+u); sbar();}
  for(int u=1;u<tb;u++){for(int p_=Z-u;p_<=Z-1+u;p_++)plane(t,p_%Z,u&1,h0+u); sbar();}
}
static void sweeps(TH*t,long n){ long h=hstep0,i=0;
  if(TB>=2){ for(;2*i+TB<=2*n;i+=TB/2){pass(t,TB,h);h+=TB;} }
  for(;i<n;i++)for(int c=0;c<2;c++){ SETSTEP(h); half(t,c,0,l[D-1]); if(c==0&&t->id==0)ref_update(); sbar(); h++; }
  if(T>1)pthread_barrier_wait(&bar); if(t->id==0)hstep0=h; if(T>1)pthread_barrier_wait(&bar); }
'''
s=s.replace(old,new)
rep('else if(!strcmp(a,"-check"))','else if(!strcmp(a,"-tb"))TB=atoi(v),i++; else if(!strcmp(a,"-check"))')
rep('  if(T>l[jp])die("too many threads");','  if(T>l[jp])die("too many threads"); if(TB){if(TB&1)die("tb odd"); if(s[D-1]!=1)die("tb needs s_D=1"); if(2*TB>l[D-1])die("tb too large");}')
rep('  if(T>1){cmd=0;','  {uint64_t ck=0;for(int c=0;c<2;c++){uint64_t*w=(uint64_t*)A[c];for(size_t i=0;i<bytes/8;i++)ck=(ck^w[i])*0x100000001b3ull;} fprintf(stderr,"checksum %016llx Habs0 %lld\\n",(unsigned long long)ck,Habs[0]);}\n  if(T>1){cmd=0;')
open(p,'w').write(s); print('ok')
