// Thermal elastoplastic models (scalar): unbiased Gillespie dynamics + continuous-time cloning (DMC).
// Rates: r(sigma)=exp(-(1-|sigma|)^{3/2}/T) for |sigma|<1, 1 otherwise (tau0=1).
// Event at i: sigma_i -> sgn(sigma_i)(1-z), z~Exp(1); others += G^psi * dsigma, dsigma=(z+|sigma_i|-1)sgn(sigma_i).
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef struct { uint64_t s[4]; } rng_t;
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t rnext(rng_t*r){uint64_t*s=r->s,res=rotl(s[0]+s[3],23)+s[0],t=s[1]<<17;
  s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static void rseed(rng_t*r,uint64_t x){for(int i=0;i<4;i++){x+=0x9e3779b97f4a7c15ULL;uint64_t z=x;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;r->s[i]=z^(z>>31);}}
static inline double ru(rng_t*r){return ((rnext(r)>>11)+0.5)*(1.0/9007199254740992.0);} // (0,1)
static inline double rexp_(rng_t*r){return -log(ru(r));}

static inline float fexpf(float x){ // x in [-87,0]
  x = x < -87.0f ? -87.0f : x;
  float y=x*1.44269504088896f, fl=floorf(y), f=y-fl;
  float p=1.0f+f*(0.693147182f+f*(0.240226462f+f*(0.0555032f+f*(0.00966949f+f*(0.00123949f+f*0.00021702f)))));
  int32_t e=((int32_t)fl+127)<<23; float s; memcpy(&s,&e,4); return p*s;
}
// ---- AVX-512 kernels.  x^{3/2}=x*x*rsqrt(x) (one Newton step), 2^t by a degree-6 polynomial + scalef; rel. error < 4e-7.
#if defined(__AVX512F__) && defined(__AVX512DQ__) && !defined(NO_AVX512)
#include <immintrin.h>
#else
#include "avx512_fallback.h"
#endif
#define BS 64
static inline __m512 v32(__m512 s){ // (1-|s|)_+^{3/2}
#ifdef RW   // positive control only (solution.md 5.10): |s| -> sqrt(s^2+w^2)-w, cusp of the barrier rounded over the width w = RW
  { __m512 w=_mm512_set1_ps(RW); s=_mm512_div_ps(_mm512_mul_ps(s,s),_mm512_add_ps(_mm512_sqrt_ps(_mm512_fmadd_ps(s,s,_mm512_mul_ps(w,w))),w)); }
#endif
#ifdef P14  // negative control only (solution.md 5.10): barrier exponent 1/4 instead of 3/2
  return _mm512_sqrt_ps(_mm512_sqrt_ps(_mm512_max_ps(_mm512_sub_ps(_mm512_set1_ps(1.0f),_mm512_abs_ps(s)),_mm512_setzero_ps())));
#endif
  __m512 x=_mm512_sub_ps(_mm512_set1_ps(1.0f),_mm512_abs_ps(s)); x=_mm512_max_ps(x,_mm512_set1_ps(1e-12f));
  __m512 y=_mm512_rsqrt14_ps(x); __m512 h=_mm512_mul_ps(_mm512_mul_ps(x,y),y);
  y=_mm512_mul_ps(y,_mm512_fnmadd_ps(_mm512_set1_ps(0.5f),h,_mm512_set1_ps(1.5f)));
  return _mm512_mul_ps(_mm512_mul_ps(x,x),y);
}
static inline __m512 exp2v(__m512 t){ __m512 f=_mm512_reduce_ps(t,0x09);
  __m512 p=_mm512_set1_ps(0.00021702f); p=_mm512_fmadd_ps(p,f,_mm512_set1_ps(0.00123949f)); p=_mm512_fmadd_ps(p,f,_mm512_set1_ps(0.00966949f));
  p=_mm512_fmadd_ps(p,f,_mm512_set1_ps(0.0555032f)); p=_mm512_fmadd_ps(p,f,_mm512_set1_ps(0.240226462f)); p=_mm512_fmadd_ps(p,f,_mm512_set1_ps(0.693147182f)); p=_mm512_fmadd_ps(p,f,_mm512_set1_ps(1.0f));
  return _mm512_scalef_ps(p,t);
}
// RATE: rate; RREL: rate relative to that of a site without stress (c = -log2(e)/T and +log2(e)/T)
#ifdef TWOSIDE   // control only (solution.md 5.10): both yield directions contribute, [exp(-E(1-|s|)/T)+exp(-E(1+|s|)/T)]/2
static inline __m512 vfar(__m512 s){ __m512 x=_mm512_add_ps(_mm512_set1_ps(1.0f),_mm512_abs_ps(s)); return _mm512_mul_ps(x,_mm512_sqrt_ps(x)); }
#define HALFSUM(a,b) _mm512_mul_ps(_mm512_set1_ps(0.5f),_mm512_add_ps(a,b))
#define RATE(c,s) HALFSUM(exp2v(_mm512_mul_ps(c,v32(s))),exp2v(_mm512_mul_ps(c,vfar(s))))
#define RREL(c,s) HALFSUM(exp2v(_mm512_mul_ps(c,_mm512_sub_ps(_mm512_set1_ps(1.0f),v32(s)))),exp2v(_mm512_mul_ps(c,_mm512_sub_ps(_mm512_set1_ps(1.0f),vfar(s)))))
#else
#define RATE(c,s) exp2v(_mm512_mul_ps(c,v32(s)))
#define RREL(c,s) exp2v(_mm512_mul_ps(c,_mm512_sub_ps(_mm512_set1_ps(1.0f),v32(s))))
#endif
// rates of all sites; returns the sum. beta=1/T.  Block sums (64 sites) are stored behind r for pick().
static inline double rates(int N,const float*restrict sig,float*restrict r,float beta){
  double tot=0; float*bs=r+((N+31)/16)*16; int q=0; __m512 c=_mm512_set1_ps(-beta*1.44269504088896f);
  for(int b=0;b<N;b+=BS,q++){int e=b+BS<N?b+BS:N; __m512 a=_mm512_setzero_ps(); int j=b;
    for(;j+16<=e;j+=16){ __m512 p=RATE(c,_mm512_loadu_ps(sig+j)); _mm512_storeu_ps(r+j,p); a=_mm512_add_ps(a,p);}
    if(j<e){ __mmask16 k=(__mmask16)((1u<<(e-j))-1); __m512 p=RATE(c,_mm512_maskz_loadu_ps(k,sig+j)); _mm512_mask_storeu_ps(r+j,k,p); a=_mm512_mask_add_ps(a,k,a,p);}
    float s=_mm512_reduce_add_ps(a); bs[q]=s; tot+=s;}
  return tot;
}
// T=infinity potential: sum of v=(1-|s|)_+^{3/2}
static inline double potv(int N,const float*restrict sig){
  double tot=0;
  for(int b=0;b<N;b+=256){int e=b+256<N?b+256:N; __m512 a=_mm512_setzero_ps(); int j=b;
    for(;j+16<=e;j+=16) a=_mm512_add_ps(a,v32(_mm512_loadu_ps(sig+j)));
    if(j<e){ __mmask16 k=(__mmask16)((1u<<(e-j))-1); a=_mm512_mask_add_ps(a,k,a,v32(_mm512_maskz_loadu_ps(k,sig+j))); }
    tot+=_mm512_reduce_add_ps(a);}
  return tot;
}
#ifdef MEANFIELD   // mf.c: uncorrelated kicks d*xi_m/sqrt(N) with xi_m uniform on [-sqrt(3J2),sqrt(3J2)] (same mean square as the lattice kernel); the on-site element is set by the caller
static __m512i vs0,vs1,vs2,vs3; static float mfA;
void mf_init(uint64_t x,double J2,int N){ rng_t g; rseed(&g,x); uint32_t a[64]; for(int i=0;i<64;i++)a[i]=(uint32_t)(rnext(&g)>>32); vs0=_mm512_loadu_si512(a);vs1=_mm512_loadu_si512(a+16);vs2=_mm512_loadu_si512(a+32);vs3=_mm512_loadu_si512(a+48); mfA=(float)(sqrt(3*J2/N)/2147483648.0); }
static inline void kick(int L,const float*restrict G2,float*restrict sig,int i,int ip,float d){
  int N=L*L; __m512 f=_mm512_set1_ps(d*mfA); for(int j=0;j<N;j+=16){ __m512i r=_mm512_add_epi32(vs0,vs3),t=_mm512_slli_epi32(vs1,9);      // xoshiro128+ in 16 lanes
    vs2=_mm512_xor_si512(vs2,vs0);vs3=_mm512_xor_si512(vs3,vs1);vs1=_mm512_xor_si512(vs1,vs2);vs0=_mm512_xor_si512(vs0,vs3);vs2=_mm512_xor_si512(vs2,t);vs3=_mm512_rol_epi32(vs3,11);
    __mmask16 k= j+16<=N?0xffff:(__mmask16)((1u<<(N-j))-1); __m512 s=_mm512_maskz_loadu_ps(k,sig+j); _mm512_mask_storeu_ps(sig+j,k,_mm512_fmadd_ps(_mm512_cvtepi32_ps(r),f,s)); }
}
#else
static inline void kick(int L,const float*restrict G2,float*restrict sig,int i,int ip,float d){
  int ix=i/L,iy=i%L; const float*K=G2+(size_t)ip*2*L*L;
  for(int jx=0;jx<L;jx++){int row=jx-ix; if(row<0)row+=L; const float*restrict g=K+(size_t)row*2*L+L-iy; float*restrict s=sig+(size_t)jx*L;
    #pragma clang loop vectorize(enable) interleave(enable)
    for(int jy=0;jy<L;jy++) s[jy]+=g[jy]*d;}
}
#endif
static inline int pick(int N,const float*r,double tot,rng_t*g){
  double u=ru(g)*tot; const float*bs=r+((N+31)/16)*16; int q=0,nb=(N+BS-1)/BS;
  while(q<nb-1&&u>=bs[q]){u-=bs[q];q++;}
  int i=q*BS,e=i+BS<N?i+BS:N; for(;i<e;i++){ if(u<r[i]) return i; u-=r[i]; }
  i=e-1; while(i>0&&r[i]<=0) i--; return i;
}
static inline void event(int L,int npsi,const float*G2,float*sig,int i,rng_t*g){
  float so=sig[i]; float sg= so>0?1.0f:(so<0?-1.0f:((rnext(g)>>63)?1.0f:-1.0f));
  float z=(float)rexp_(g); float d=(z+fabsf(so)-1.0f)*sg; int ip=(int)(ru(g)*npsi);
  kick(L,G2,sig,i,ip,d); sig[i]=so+G2[(size_t)ip*2*L*L]*d; (void)z;
}
// Unbiased run: from state sig, measure persistence at times tg[0..nt-1] (increasing), return number of events.
long run_pers(int L,int npsi,const float*G2,double T,float*sig,uint64_t seed,int nt,const double*tg,double*pers,double*cum_ev){
  int N=L*L; rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,sizeof(float)*(2*N+64)); char*p=malloc(N); memset(p,1,N); int np=N;
  double t=0,b=1.0/T; long nev=0; int k=0; double R=rates(N,sig,r,b);
  while(k<nt){ double dt=rexp_(&g)/R; while(k<nt && t+dt>tg[k]){pers[k]=(double)np/N; if(cum_ev)cum_ev[k]=nev; k++;} t+=dt; if(k>=nt)break;
    int i=pick(N,r,R,&g); if(p[i]){p[i]=0;np--;} event(L,npsi,G2,sig,i,&g); nev++; R=rates(N,sig,r,b); }
  free(r);free(p);return nev;
}
// Unbiased run for nev events; returns elapsed time; hist (nb bins of |sigma| in [0,1.0)) time-weighted if hist!=NULL
double run_ev(int L,int npsi,const float*G2,double T,float*sig,uint64_t seed,long nev,int nb,double*hist){
  int N=L*L; rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,sizeof(float)*(2*N+64)); double t=0,b=1.0/T; double R=rates(N,sig,r,b);
  for(long n=0;n<nev;n++){ double dt=rexp_(&g)/R; t+=dt; if(hist&&(n%16==0)) for(int j=0;j<N;j++){int q=(int)(fabsf(sig[j])*nb); if(q>nb)q=nb; hist[q]+=dt;}
    int i=pick(N,r,R,&g); event(L,npsi,G2,sig,i,&g); R=rates(N,sig,r,b);} free(r); return t;
}
// Unbiased run: number of events in consecutive windows of length tw (for brute-force reweighting)
void run_K(int L,int npsi,const float*G2,double T,float*sig,uint64_t seed,double tw,long nw,int32_t*K){
  int N=L*L; rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,sizeof(float)*(2*N+64)); double b=1.0/T; double R=rates(N,sig,r,b);
  double t=0,te=tw; long w=0; int32_t c=0;
  while(w<nw){ double dt=rexp_(&g)/R; while(w<nw&&t+dt>te){K[w++]=c;c=0;te+=tw;} t+=dt; if(w>=nw)break; int i=pick(N,r,R,&g); event(L,npsi,G2,sig,i,&g); c++; R=rates(N,sig,r,b);} free(r);
}
/* Cloning (diffusion Monte Carlo) for the tilted generator.
   T finite (beta>0): event rate zeta*r_i, weight exp(-(1-zeta) int R dt). lnW returned per step.
   T infinite (beta=0): scaled model, event rate lam per site, weight exp(+int V dt), V=sum v(sigma).
   par = zeta (beta>0) or lam (beta=0).  M walkers, nst steps of length dt.
   Outputs: lnW[nst] (log of mean weight in each step), parent[nst*M], Kinc[nst*M], Pinc[nst*M] (time-avg of R/N or V/N in the step). */
int dmc(int L,int npsi,const float*G2,double beta,double par,int M,int nst,double dt,float*sig,uint64_t seed,
        double*lnW,int32_t*parent,int32_t*Kinc,float*Pinc,double*effM){
  int N=L*L; rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,sizeof(float)*(2*N+64));
  double*lw=malloc(sizeof(double)*M); int*cnt=malloc(sizeof(int)*M); 
  for(int st=0;st<nst;st++){
    double mx=-1e300;
    for(int m=0;m<M;m++){ float*s=sig+(size_t)m*N; double t=0,acc=0; int k=0;
      if(beta>0){ double R=rates(N,s,r,beta);
        for(;;){ double h=rexp_(&g)/(par*R); if(t+h>=dt){acc+=(dt-t)*R;break;} t+=h; acc+=h*R; int i=pick(N,r,R,&g); event(L,npsi,G2,s,i,&g); k++; R=rates(N,s,r,beta);} 
        lw[m]=-(1.0-par)*acc;
      } else { double V=potv(N,s), tot=par*N;
        for(;;){ double h=rexp_(&g)/tot; if(t+h>=dt){acc+=(dt-t)*V;break;} t+=h; acc+=h*V; int i=(int)(ru(&g)*N); event(L,npsi,G2,s,i,&g); k++; V=potv(N,s);} 
        lw[m]=acc;
      }
      if(Kinc)Kinc[(size_t)st*M+m]=k; if(Pinc)Pinc[(size_t)st*M+m]=(float)(acc/(dt*N)); if(lw[m]>mx)mx=lw[m];
    }
    double S=0,S2=0; for(int m=0;m<M;m++){lw[m]=exp(lw[m]-mx);S+=lw[m];S2+=lw[m]*lw[m];}
    lnW[st]=mx+log(S/M); if(effM)effM[st]=S*S/S2;
    // systematic resampling, in place
    double u=ru(&g), c=0; int q=0; for(int m=0;m<M;m++){c+=lw[m]*M/S; int n=0; while(q<M && u+q<c){n++;q++;} cnt[m]=n;} 
    { int m=M-1; while(q<M){cnt[m]++;q++;} }
    int32_t*pp=parent?parent+(size_t)st*M:NULL; int src=0;
    for(int m=0;m<M;m++) if(pp)pp[m]=m;
    for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,sizeof(float)*N); cnt[src]--; if(pp)pp[m]=src; }
    // keep zero-mean drift (float roundoff) under control for the conserving kernel: done by caller if wanted
  }
  free(r);free(lw);free(cnt);return 0;
}

/* Event-chain cloning (x-ensemble).  Chain = embedded jump chain of the unbiased dynamics: site i with prob r_i/R (T=inf: uniform).
   Weight of a configuration: finite T: R/(E+R-N r0), r0=exp(-beta); T=inf (beta=0): N/(E+U), U=N-V.   E = N e.
   ln rho(E) = lim (1/n) ln < prod weights >;  s = ln rho (finite T), lambda = 1/rho (T=inf); psi = e - r0 (resp. Phi = 1 + e).
   nst steps (events per walker); lnG[b]: ln-growth accumulated in block b of nst/nb steps. seg[m*nb+b]: expected waiting time summed over block b
   along the ancestry of final walker m; seg2: same for |mean stress| m=(1/N)sum|sigma|.  Resampling when ESS < thr*M. */
int chain(int L,int npsi,const float*G2,double beta,double e,int M,long nst,int nb,double thr,float*sig,uint64_t seed,double*lnG,double*seg,double*seg2,long*nres){
  int N=L*L; rng_t g; rseed(&g,seed); float*r=aligned_alloc(64,sizeof(float)*(2*N+64)); double r0=beta>0?exp(-beta):0, E=N*e;
  double*lw=calloc(M,sizeof(double)),*Rm=malloc(sizeof(double)*M),*p=malloc(sizeof(double)*M); int*cnt=malloc(sizeof(int)*M); float*rs=NULL;
  if(beta>0){ rs=aligned_alloc(64,sizeof(float)*(size_t)M*(2*N+64)); for(int m=0;m<M;m++) Rm[m]=rates(N,sig+(size_t)m*N,rs+(size_t)m*(2*N+64),(float)beta); }
  memset(seg,0,sizeof(double)*M*nb); memset(seg2,0,sizeof(double)*M*nb); for(int b=0;b<nb;b++)lnG[b]=0; *nres=0;
  long per=nst/nb;
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per); 
    for(int m=0;m<M;m++){ float*s=sig+(size_t)m*N; double tau;
      if(beta>0){ float*rr=rs+(size_t)m*(2*N+64); int i=pick(N,rr,Rm[m],&g); event(L,npsi,G2,s,i,&g); double R=rates(N,s,rr,(float)beta); Rm[m]=R; double d=E+R-N*r0; if(d<1e-300)d=1e-300; tau=1.0/d; lw[m]+=log(R*tau); }
      else { int i=(int)(ru(&g)*N); event(L,npsi,G2,s,i,&g); double U=N-potv(N,s); double d=E+U; if(d<1e-6)d=1e-6; tau=1.0/d; lw[m]+=log(N*tau); }
      seg[(size_t)m*nb+b]+=tau; if(st%N==0){double a=0; for(int j=0;j<N;j++)a+=fabsf(s[j]); seg2[(size_t)m*nb+b]+=a/N;}
    }
    double mx=-1e300,S=0,S2=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; for(int m=0;m<M;m++){p[m]=exp(lw[m]-mx);S+=p[m];S2+=p[m]*p[m];}
    if(S*S/S2<thr*M || (st+1)%per==0){ lnG[b]+=mx+log(S/M); (*nres)++;
      double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){c+=p[m]*M/S; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n;} {int m=M-1; while(q<M){cnt[m]++;q++;}}
      int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,sizeof(float)*N);
        memcpy(seg+(size_t)m*nb,seg+(size_t)src*nb,sizeof(double)*nb); memcpy(seg2+(size_t)m*nb,seg2+(size_t)src*nb,sizeof(double)*nb);
        if(beta>0){memcpy(rs+(size_t)m*(2*N+64),rs+(size_t)src*(2*N+64),sizeof(float)*(2*N+64)); Rm[m]=Rm[src];} cnt[src]--; }
      for(int m=0;m<M;m++)lw[m]=0; }
  }
  free(r);free(lw);free(Rm);free(p);free(cnt);if(rs)free(rs);return 0;
}

/* Guided, windowed event-chain cloning.  State functional X >= 0:
     mode 0 (T=inf):   X = sum (1-v_j)                      weight N/(E'+X)
     mode 1 (finite T): X = T sum (r_j/r0 - 1)              weight (N+X/T)/(E'+X)       [lambda = T e^{-s} = 1/rho]
     mode 2 (scaling limit sigma->0): X = 1.5 sum |sigma_j|, flat jump density e^{-1}; weight N/(E'+X)
   Guiding function f = X^{-a}.  nc candidate events per step (exact look-ahead); jump z proposed from a mixture (1-pl) Exp(1) + pl Cauchy(z0, cw*m),
   z0 = value giving zero post-event stress, m = X/(1.5 N).  Window: configurations with X/N outside [lo,hi] are killed.
   lnG[b]: growth per block; obs: ancestry averages per block of (tau = 1/(E'+X)*N, x = X/N, m1 = mean|sigma|, m2 = mean sigma^2). */
static inline double evalX(int mode,int N,const float*restrict s,float*restrict r,double T){
  double tot=0; __m512 one=_mm512_set1_ps(1.0f);
  if(mode==1){ __m512 c=_mm512_set1_ps((float)(1.44269504088896/T)); float*bs=r+((N+31)/16)*16; int q=0;
    for(int b=0;b<N;b+=BS,q++){int e=b+BS<N?b+BS:N; __m512 a=_mm512_setzero_ps(); for(int j=b;j<e;j+=16){ int k=e-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1);
      __m512 p=_mm512_sub_ps(RREL(c,_mm512_maskz_loadu_ps(mk,s+j)),one); _mm512_mask_storeu_ps(r+j,mk,p); a=_mm512_mask_add_ps(a,mk,a,p);} 
      float x=_mm512_reduce_add_ps(a); bs[q]=x; tot+=x;}   // r holds r_j/r0-1
    return tot*T; }
  __m512 a=_mm512_setzero_ps(); for(int j=0;j<N;j+=16){ int k=N-j; __mmask16 mk=k>=16?0xffff:(__mmask16)((1u<<k)-1); __m512 v=_mm512_maskz_loadu_ps(mk,s+j);
    __m512 p= mode==0? _mm512_sub_ps(one,v32(v)) : _mm512_mul_ps(_mm512_set1_ps(1.5f),_mm512_abs_ps(v)); a=_mm512_mask_add_ps(a,mk,a,p); if((j&255)==240){tot+=_mm512_reduce_add_ps(a);a=_mm512_setzero_ps();} }
  return tot+_mm512_reduce_add_ps(a);
}
static inline int pickx(int N,const float*r,double X,double T,rng_t*g){ // prob ~ 1 + r_j  (r_j = rate/r0 - 1), X/T = sum r_j
  double S=X/T, u=ru(g)*(N+S); if(u<N) return (int)u; u-=N; const float*bs=r+((N+31)/16)*16; int q=0,nb=(N+BS-1)/BS;
  while(q<nb-1&&u>=bs[q]){u-=bs[q];q++;} int i=q*BS,e=i+BS<N?i+BS:N; for(;i<e;i++){ if(u<r[i]) return i; u-=r[i]; } return e-1; }
int gchain(int L,int npsi,const float*G2,int mode,double T,double Ep,int M,long nst,int nb,double a,int nc,double pl,double cw,double lo,double hi,float*sig,uint64_t seed,double*lnG,double*obs,double*xfinal,long*nres){
  int N=L*L; int S1=((N+15)/16)*16, S2=2*N+64; rng_t g; rseed(&g,seed); int no=4;
  float*r= mode==1? aligned_alloc(64,sizeof(float)*(size_t)M*S2):NULL; double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*S1),*cr=aligned_alloc(64,4*(size_t)nc*S2); double*cx=malloc(8*nc),*cg=malloc(8*nc);
  for(int m=0;m<M;m++) X[m]=evalX(mode,N,sig+(size_t)m*N,r?r+(size_t)m*S2:NULL,T);
  memset(obs,0,8*(size_t)M*nb*no); for(int b=0;b<nb;b++)lnG[b]=0; *nres=0; long per=nst/nb; double Lo=lo*N,Hi=hi*N;
  for(long st=0;st<per*nb;st++){ int b=(int)(st/per);
    for(int m=0;m<M;m++){ float*s=sig+(size_t)m*N; double Xm=X[m], w0=cw*Xm/(1.5*N), tot=0;
      for(int c=0;c<nc;c++){ int i= mode==1? pickx(N,r+(size_t)m*S2,Xm,T,&g):(int)(ru(&g)*N); int ip=(int)(ru(&g)*npsi); float so=s[i]; double ao=fabsf(so), sg=so>0?1:-1, G0=G2[(size_t)ip*2*L*L];
        double z0=1-ao-ao/G0, z, q; if(ru(&g)<pl) z=z0+w0*tan(M_PI*(ru(&g)-0.5)); else z= mode==2? z0+tan(M_PI*(ru(&g)-0.5)) : rexp_(&g);
        double dz=z-z0; q=pl*w0/(M_PI*(w0*w0+dz*dz)) + (1-pl)*(mode==2? 1.0/(M_PI*(1+dz*dz)) : (z>0?exp(-z):0)); double pd= mode==2? exp(-1.0) : (z>0?exp(-z):0);
        cg[c]=0; if(pd<=0) continue; float d=(float)((z+ao-1)*sg); float*t=cb+(size_t)c*S1; memcpy(t,s,4*N); kick(L,G2,t,i,ip,d); t[i]=so+(float)G0*d;
        double x=evalX(mode,N,t,cr+(size_t)c*S2,T); if(x<Lo||x>Hi||!(x>0)) continue; cx[c]=x; double w=(mode==1?(N+x/T):N)/(Ep+x); cg[c]=pd/q*w*exp(-a*log(x/Xm)); tot+=cg[c]; }
      if(tot<=0){lw[m]=-1e300; continue;}
      double u=ru(&g)*tot; int c=0; while(c<nc-1&&u>=cg[c]){u-=cg[c];c++;} while(cg[c]<=0)c--; memcpy(s,cb+(size_t)c*S1,4*N); if(mode==1)memcpy(r+(size_t)m*S2,cr+(size_t)c*S2,4*S2); X[m]=cx[c]; lw[m]+=log(tot/nc);
      double*o=obs+((size_t)m*nb+b)*no; o[0]+=N/(Ep+X[m]); o[1]+=X[m]/N; if(st%16==0){double a1=0,a2=0; for(int j=0;j<N;j++){a1+=fabsf(s[j]);a2+=s[j]*s[j];} o[2]+=16*a1/N;o[3]+=16*a2/N;}
    }
    double mx=-1e300,S=0,SS=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1;
    for(int m=0;m<M;m++){p[m]=lw[m]>-1e299?exp(lw[m]-mx):0;S+=p[m];SS+=p[m]*p[m];}
    if(S*S/SS<0.6*M || (st+1)%per==0){ lnG[b]+=mx+log(S/M); (*nres)++;
      double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){c+=p[m]*M/S; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n;} {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
      int src=0; for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,4*N); memcpy(obs+(size_t)m*nb*no,obs+(size_t)src*nb*no,8*(size_t)nb*no);
        if(mode==1)memcpy(r+(size_t)m*S2,r+(size_t)src*S2,4*S2); X[m]=X[src]; cnt[src]--; }
      for(int m=0;m<M;m++)lw[m]=0; }
  }
  for(int m=0;m<M;m++)xfinal[m]=X[m]/N;
  free(r);free(X);free(lw);free(p);free(cnt);free(cb);free(cr);free(cx);free(cg); return 0;
}

// ---------- guided cloning in real time.  Walkers follow the x-ensemble chain with waiting times tau~Exp(R-N r0); guide U=X^{-a}, a=av[b] in slice b (av has nb+1 entries; av[0]=av[nb]=0: plain E[e^{-sK}]).
// Weight per event e^{-s} (N+X/T)/X * <U'/U>; the population is resampled at equally spaced times. mode 1 only (finite T). Time unit: 1/r0.
// lnZ[b]: cumulative ln sum for guided weights at slice b (E0[e^{-sK} U(t)/U(0)] with e^{-N r0 t} removed); final walkers: K, X, lnw=0 after resampling.
int gtime(int L,int npsi,const float*G2,double T,double s,double tobs,int nb,int M,const double*av,int nc,double pl,double cw,float*sig,uint64_t seed,double*lnZ,int64_t*K,double*Xf,int64_t*Khist,int32_t*anc){
  int N=L*L; int S1=((N+15)/16)*16, S2=2*N+64; rng_t g; rseed(&g,seed); double dt=tobs/nb;
  float*r=aligned_alloc(64,sizeof(float)*(size_t)M*S2); double*X=malloc(8*M),*lw=calloc(M,8),*p=malloc(8*M); int*cnt=malloc(4*M);
  float*cb=aligned_alloc(64,4*(size_t)nc*S1),*cr=aligned_alloc(64,4*(size_t)nc*S2); double*cx=malloc(8*nc),*cg=malloc(8*nc);
  for(int m=0;m<M;m++){ X[m]=evalX(1,N,sig+(size_t)m*N,r+(size_t)m*S2,T); K[m]=0; }
  double cum=0; for(int m=0;m<M;m++) lw[m]=-av[0]*log(X[m]);
  for(int b=0;b<nb;b++){ double a=av[b];
    for(int m=0;m<M;m++){ float*sg=sig+(size_t)m*N; double t=0;
      while(1){ double Xm=X[m]; t+=rexp_(&g)/(Xm/T); if(t>=dt) break; double w0=cw*Xm/(1.5*N), tot=0;
        for(int c=0;c<nc;c++){ int i=pickx(N,r+(size_t)m*S2,Xm,T,&g); int ip=(int)(ru(&g)*npsi); float so=sg[i]; double ao=fabsf(so), sn=so>0?1:-1, G0=G2[(size_t)ip*2*L*L];
          double z0=1-ao-ao/G0,z; if(ru(&g)<pl) z=z0+w0*tan(M_PI*(ru(&g)-0.5)); else z=rexp_(&g);
          double dz=z-z0, q=pl*w0/(M_PI*(w0*w0+dz*dz))+(1-pl)*(z>0?exp(-z):0), pd=z>0?exp(-z):0;
          cg[c]=0; if(pd<=0) continue; float d=(float)((z+ao-1)*sn); float*u=cb+(size_t)c*S1; memcpy(u,sg,4*N); kick(L,G2,u,i,ip,d); u[i]=so+(float)G0*d;
          double x=evalX(1,N,u,cr+(size_t)c*S2,T); if(!(x>0)) continue; cx[c]=x; cg[c]=pd/q*exp(-a*log(x/Xm)); tot+=cg[c]; }
        if(tot<=0){ lw[m]=-1e300; break; }
        double v=ru(&g)*tot; int c=0; while(c<nc-1&&v>=cg[c]){v-=cg[c];c++;} while(cg[c]<=0)c--; memcpy(sg,cb+(size_t)c*S1,4*N); memcpy(r+(size_t)m*S2,cr+(size_t)c*S2,4*S2); X[m]=cx[c]; K[m]++;
        lw[m]+=-s+log((N+Xm/T)/(Xm/T)*(tot/nc)); }
      if(lw[m]>-1e299) lw[m]-=(av[b+1]-a)*log(X[m]); }
    double mx=-1e300,S=0; for(int m=0;m<M;m++) if(lw[m]>mx)mx=lw[m]; if(mx<=-1e299) return 1;
    for(int m=0;m<M;m++){ p[m]=lw[m]>-1e299?exp(lw[m]-mx):0; S+=p[m]; }
    cum+=mx+log(S/M); lnZ[b]=cum;
    double u=ru(&g),c=0; int q=0; for(int m=0;m<M;m++){ c+=p[m]*M/S; int n=0; while(q<M&&u+q<c){n++;q++;} cnt[m]=n; } {int m=M-1; while(m>0&&p[m]<=0)m--; while(q<M){cnt[m]++;q++;}}
    int src=0; for(int m=0;m<M;m++) anc[(size_t)b*M+m]=m;
    for(int m=0;m<M;m++) if(cnt[m]==0){ while(src<M&&cnt[src]<=1)src++; if(src>=M)break; memcpy(sig+(size_t)m*N,sig+(size_t)src*N,4*N); memcpy(r+(size_t)m*S2,r+(size_t)src*S2,4*S2); X[m]=X[src]; K[m]=K[src]; anc[(size_t)b*M+m]=src; cnt[src]--; }
    for(int m=0;m<M;m++){ lw[m]=0; Khist[(size_t)b*M+m]=K[m]; }
  }
  for(int m=0;m<M;m++)Xf[m]=X[m];
  free(r);free(X);free(lw);free(p);free(cnt);free(cb);free(cr);free(cx);free(cg); return 0;
}
