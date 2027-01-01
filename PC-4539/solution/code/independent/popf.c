// Population dynamics for the event chain of the tensorial elastoplastic model (separately written check program of an internal AI reviewer).
#include <immintrin.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef __m512d V; typedef __m512i I;
#define S(x) _mm512_set1_pd(x)
#define add _mm512_add_pd
#define sub _mm512_sub_pd
#define mul _mm512_mul_pd
#define fma _mm512_fmadd_pd
#define fnma _mm512_fnmadd_pd
#define load _mm512_loadu_pd
#define store _mm512_storeu_pd
static inline V vexp(V x){
  x=_mm512_max_pd(_mm512_min_pd(x,S(700.0)),S(-700.0));
  V n=_mm512_roundscale_pd(mul(x,S(1.4426950408889634)),0);
  V r=fnma(n,S(6.93147180369123816490e-01),x); r=fnma(n,S(1.90821492927058770002e-10),r);
  V p=S(1.0/39916800.0);
  p=fma(p,r,S(1.0/3628800.0)); p=fma(p,r,S(1.0/362880.0)); p=fma(p,r,S(1.0/40320.0)); p=fma(p,r,S(1.0/5040.0));
  p=fma(p,r,S(1.0/720.0)); p=fma(p,r,S(1.0/120.0)); p=fma(p,r,S(1.0/24.0)); p=fma(p,r,S(1.0/6.0)); p=fma(p,r,S(0.5)); p=fma(p,r,S(1.0)); p=fma(p,r,S(1.0));
  return _mm512_scalef_pd(p,n);
}
static inline V vexp9(V x){ // |rel err| ~ 1e-11
  V n=_mm512_roundscale_pd(mul(x,S(1.4426950408889634)),0);
  V r=fnma(n,S(0.69314718055994531),x);
  V p=S(1.0/362880.0);
  p=fma(p,r,S(1.0/40320.0)); p=fma(p,r,S(1.0/5040.0));
  p=fma(p,r,S(1.0/720.0)); p=fma(p,r,S(1.0/120.0)); p=fma(p,r,S(1.0/24.0)); p=fma(p,r,S(1.0/6.0)); p=fma(p,r,S(0.5)); p=fma(p,r,S(1.0)); p=fma(p,r,S(1.0));
  return _mm512_scalef_pd(p,n);
}
static inline V vlog(V x){
  V e=_mm512_getexp_pd(x);
  V m=_mm512_getmant_pd(x,_MM_MANT_NORM_1_2,_MM_MANT_SIGN_src);
  __mmask8 k=_mm512_cmp_pd_mask(m,S(1.4142135623730951),_CMP_GT_OQ);
  m=_mm512_mask_mul_pd(m,k,m,S(0.5)); e=_mm512_mask_add_pd(e,k,e,S(1.0));
  V mp=add(m,S(1.0)); V rc=_mm512_rcp14_pd(mp); rc=mul(rc,fnma(mp,rc,S(2.0))); rc=mul(rc,fnma(mp,rc,S(2.0))); V t=mul(sub(m,S(1.0)),rc), t2=mul(t,t);
  V p=S(1.0/17); p=fma(p,t2,S(1.0/15)); p=fma(p,t2,S(1.0/13)); p=fma(p,t2,S(1.0/11)); p=fma(p,t2,S(1.0/9)); p=fma(p,t2,S(1.0/7)); p=fma(p,t2,S(1.0/5)); p=fma(p,t2,S(1.0/3)); p=fma(p,t2,S(1.0));
  return fma(e,S(0.69314718055994531),mul(mul(S(2.0),t),p));
}
// u(p) = 1-(1-|p|)_+^{3/2}
static inline V ufun(V p){
  V y=_mm512_max_pd(sub(S(1.0),_mm512_abs_pd(p)),S(1e-60));
  V r=_mm512_rsqrt14_pd(y);
  r=mul(r,fnma(mul(S(0.5),y),mul(r,r),S(1.5)));
  r=mul(r,fnma(mul(S(0.5),y),mul(r,r),S(1.5)));
  return fnma(mul(y,y),r,S(1.0));
}
typedef struct {I s0,s1,s2,s3;} Rng;
static inline I rnext(Rng*r){
  I res=_mm512_add_epi64(_mm512_rol_epi64(_mm512_add_epi64(r->s0,r->s3),23),r->s0);
  I t=_mm512_slli_epi64(r->s1,17);
  r->s2=_mm512_xor_si512(r->s2,r->s0); r->s3=_mm512_xor_si512(r->s3,r->s1); r->s1=_mm512_xor_si512(r->s1,r->s2); r->s0=_mm512_xor_si512(r->s0,r->s3);
  r->s2=_mm512_xor_si512(r->s2,t); r->s3=_mm512_rol_epi64(r->s3,45);
  return res;
}
static inline V u01(I x){ return sub(_mm512_castsi512_pd(_mm512_or_si512(_mm512_srli_epi64(x,12),_mm512_set1_epi64(0x3ff0000000000000ULL))),S(1.0)); }
static uint64_t splitmix(uint64_t*x){ uint64_t z=(*x+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31); }
#define NANG 16384
static double ctab[NANG], stab[NANG];
#define MAXNP 592   // (264 in the original; enlarged for L = 24)
#define MAXG 8

typedef struct {
  int N,NP; const double*Gxx,*Gxy,*Gyy; double Tinv,e,a1,c1,a2,c2; int ng,nexp; double beta,kappa,cq,q11,q12,q22,x0,p0,dx,dp;
  Rng rng; double ubuf[8]; int nu;
} Par;
static inline double su(Par*P){ if(P->nu==0){ store(P->ubuf,u01(rnext(&P->rng))); P->nu=8;} return P->ubuf[--P->nu]; }

static inline V gfun(V p,double Tinv,V vTinv,V vT){ V u=ufun(p); if(Tinv>0) return mul(vT,sub(vexp9(mul(u,vTinv)),S(1.0))); return u; }

// one event for one walker; returns log weight increment; *obs = N/(eN+X) before the event
static inline double step(Par*P,double*sx,double*sy,double*nx,double*ny,double*Phi,double*obs,double*Xout){
  const int N=P->N,NP=P->NP; const double Tinv=P->Tinv; const V vTinv=S(Tinv), vT=S(Tinv>0?1.0/Tinv:0.0);
  double p[MAXNP] __attribute__((aligned(64))), rr[MAXNP] __attribute__((aligned(64))), cum[MAXNP] __attribute__((aligned(64)));
  V Xv=S(0),sv=S(0);
  for(int i=0;i<NP;i+=8){
    V pp=fma(load(nx+i),load(sx+i),mul(load(ny+i),load(sy+i))); store(p+i,pp);
    V u=ufun(pp);
    if(Tinv>0){ V r=vexp9(mul(u,vTinv)); store(rr+i,r); Xv=add(Xv,mul(vT,sub(r,S(1.0)))); } else { store(rr+i,S(1.0)); Xv=add(Xv,u); }
    sv=add(sv,_mm512_abs_pd(pp));
  }
  double X=_mm512_reduce_add_pd(Xv), sm=_mm512_reduce_add_pd(sv)/N;
  double cqs=P->cq/(sm+1e-3), Q=0;
  for(int i=0;i<N;i++){ Q+=rr[i]*(1.0+cqs*fabs(p[i])); cum[i]=Q; }
  for(int i=N;i<NP;i++) cum[i]=1e300;
  double b=P->beta*(sm+1e-3);
  *obs=N/(P->e*N+X); *Xout=X;
  const int m=8*P->ng;
  double om[8*MAXG] __attribute__((aligned(64))), Da[8*MAXG] __attribute__((aligned(64))), cn[8*MAXG], sn[8*MAXG]; int jj[8*MAXG]; 
  double off=floor(su(P)*m);
  const V lane=_mm512_set_pd(7,6,5,4,3,2,1,0);
  double invN=1.0/N;
  double lxo=log(X*invN+P->c1),lpo=log(*Phi*invN+P->c2); const int quad=(P->q11!=0||P->q12!=0||P->q22!=0);
  double cx=fmin(fmax(lxo-P->x0,-P->dx),P->dx), cp=fmin(fmax(lpo-P->p0,-P->dp),P->dp);
  double lU=-N*(P->a1*lxo+0.5*P->a2*lpo+P->q11*cx*cx+P->q12*cx*cp+P->q22*cp*cp);
  double w1=(double)P->nexp/8.0;
  __mmask8 kexp=(__mmask8)((1u<<P->nexp)-1u);
  double tot=0;
  for(int g=0;g<P->ng;g++){
    V str=add(add(lane,S(8.0*g)),S(off)); 
    str=_mm512_mask_sub_pd(str,_mm512_cmp_pd_mask(str,S((double)m),_CMP_GE_OQ),str,S((double)m));
    double tg[8]; store(tg,mul(add(str,u01(rnext(&P->rng))),S(Q/m)));
    V U2=fma(u01(rnext(&P->rng)),S(1.0-2e-13),S(1e-13));
    uint64_t r3[8]; _mm512_storeu_si512(r3,rnext(&P->rng));
    double pj[8],njx[8],njy[8],sjx[8],sjy[8],sgr[8]; int *J=jj+8*g; double*cnl=cn+8*g,*snl=sn+8*g;
    for(int c=0;c<8;c++){
      V t=S(tg[c]); int cnt=0;
      for(int i=0;i<NP;i+=8) cnt+=__builtin_popcount(_mm512_cmp_pd_mask(load(cum+i),t,_CMP_LE_OQ));
      if(cnt>N-1) cnt=N-1;
      J[c]=cnt; pj[c]=p[cnt]; njx[c]=nx[cnt]; njy[c]=ny[cnt]; sjx[c]=sx[cnt]; sjy[c]=sy[cnt];
      int ia=(int)(r3[c]>>50); cnl[c]=ctab[ia]; snl[c]=stab[ia];
      sgr[c]= pj[c]>0?1.0:(pj[c]<0?-1.0:((r3[c]>>20)&1?1.0:-1.0));
    }
    V vp=load(pj), a=_mm512_abs_pd(vp), sg=load(sgr);
    V z=sub(S(0.0),vlog(sub(S(1.0),U2)));
    V D1=mul(sg,sub(add(z,a),S(1.0)));
    V vv=_mm512_div_pd(sub(U2,S(0.5)),_mm512_sqrt_pd(mul(U2,sub(S(1.0),U2))));
    V ctr=mul(S(P->kappa),vp);
    V D2=fma(S(b),vv,ctr);
    V D=_mm512_mask_blend_pd(kexp,D2,D1);
    V u=mul(D,sg);
    V f=vexp(sub(sub(a,S(1.0)),u));
    f=_mm512_maskz_mov_pd(_mm512_cmp_pd_mask(u,sub(a,S(1.0)),_CMP_GE_OQ),f);
    V q=mul(sub(D,ctr),S(1.0/b)); V q1=fma(q,q,S(1.0));
    V h2=_mm512_div_pd(S(0.5/b),mul(q1,_mm512_sqrt_pd(q1)));
    V h=fma(S(w1),f,mul(S(1.0-w1),h2));
    double*Dl=Da+8*g; store(Dl,D);
    double Xc[8];
    for(int c=0;c<8;c++){
      const double*gxx=P->Gxx+(size_t)J[c]*NP,*gxy=P->Gxy+(size_t)J[c]*NP,*gyy=P->Gyy+(size_t)J[c]*NP;
      V dx=S(Dl[c]*njx[c]),dy=S(Dl[c]*njy[c]),acc=S(0);
      for(int i=0;i<NP;i+=8){
        V k=load(gxy+i);
        V gx=fma(load(gxx+i),dx,mul(k,dy)), gy=fma(k,dx,mul(load(gyy+i),dy));
        V pn=fma(load(nx+i),gx,fma(load(ny+i),gy,load(p+i)));
        acc=add(acc,gfun(pn,Tinv,vTinv,vT));
      }
      Xc[c]=_mm512_reduce_add_pd(acc);
    }
    // site j: old normal -> p_j-D; replace by the value with the new normal
    V nX=fnma(D,load(njx),load(sjx)), nY=fnma(D,load(njy),load(sjy));
    V pnew=sub(mul(load(cnl),nY),mul(load(snl),nX)); // n'=(-sin,cos)
    V Xn=add(sub(load(Xc),gfun(sub(vp,D),Tinv,vTinv,vT)),gfun(pnew,Tinv,vTinv,vT));
    Xn=_mm512_max_pd(Xn,S(1e-12));
    V Ph=_mm512_max_pd(fma(D,sub(D,mul(S(2.0),vp)),S(*Phi)),S(1e-14));
    V l=S(-lU);
    V lx=vlog(fma(Xn,S(invN),S(P->c1))), lp=vlog(fma(Ph,S(invN),S(P->c2)));
    l=fma(S(-P->a1*N),lx,l); l=fma(S(-0.5*P->a2*N),lp,l);
    if(quad){ V c1=_mm512_min_pd(_mm512_max_pd(sub(lx,S(P->x0)),S(-P->dx)),S(P->dx)), c2=_mm512_min_pd(_mm512_max_pd(sub(lp,S(P->p0)),S(-P->dp)),S(P->dp));
      l=fma(S(-N*P->q11),mul(c1,c1),l); l=fma(S(-N*P->q12),mul(c1,c2),l); l=fma(S(-N*P->q22),mul(c2,c2),l); }
    V sel=_mm512_div_pd(S(Q),fma(S(cqs),a,S(1.0)));
    V o=mul(mul(sel,_mm512_div_pd(f,h)),vexp(l));
    store(om+8*g,o); tot+=_mm512_reduce_add_pd(o);
  }
  double lw=log(tot/m/(P->e*N+X));
  double t=su(P)*tot; int c=0; for(;c<m-1;c++){ t-=om[c]; if(t<0) break; } while(c>0&&om[c]==0) c--;
  int j=jj[c]; double D=Da[c], dx=D*nx[j], dy=D*ny[j];
  const double*gxx=P->Gxx+(size_t)j*NP,*gxy=P->Gxy+(size_t)j*NP,*gyy=P->Gyy+(size_t)j*NP; V vx=S(dx),vy=S(dy);
  *Phi+=D*D-2*D*p[j]; if(*Phi<1e-14) *Phi=1e-14;
  for(int i=0;i<NP;i+=8){ V k=load(gxy+i); store(sx+i,add(load(sx+i),fma(load(gxx+i),vx,mul(k,vy)))); store(sy+i,add(load(sy+i),fma(k,vx,mul(load(gyy+i),vy)))); }
  nx[j]=-sn[c]; ny[j]=cn[c];
  return lw;
}


typedef __m512 F;
#define SF(x) _mm512_set1_ps(x)
#define lf _mm512_loadu_ps
#define mf _mm512_mul_ps
#define af _mm512_add_ps
#define ff _mm512_fmadd_ps
static inline F uf(F p){ F y=_mm512_max_ps(_mm512_sub_ps(SF(1.f),_mm512_abs_ps(p)),SF(1e-12f)); F r=_mm512_rsqrt14_ps(y);
  r=mf(r,_mm512_fnmadd_ps(mf(SF(0.5f),y),mf(r,r),SF(1.5f))); return _mm512_fnmadd_ps(mf(y,y),r,SF(1.f)); }
static inline F expf0(F x){ F n=_mm512_roundscale_ps(mf(x,SF(1.44269504f)),0); F r=_mm512_fnmadd_ps(n,SF(0.693147182f),x); r=_mm512_fnmadd_ps(n,SF(-1.90465421e-9f),r);
  F p=SF(1.f/720); p=ff(p,r,SF(1.f/120)); p=ff(p,r,SF(1.f/24)); p=ff(p,r,SF(1.f/6)); p=ff(p,r,SF(0.5f)); p=ff(p,r,SF(1.f)); p=ff(p,r,SF(1.f)); return _mm512_scalef_ps(p,n); }
static inline V rsq(V x){ V r=_mm512_rsqrt14_pd(x); V h=mul(S(0.5),x); r=mul(r,fnma(h,mul(r,r),S(1.5))); r=mul(r,fnma(h,mul(r,r),S(1.5))); return r; }
// returns weight factor (not log)
static inline double stepf(Par*P,const float*Gxx,const float*Gxy,const float*Gyy,float*sx,float*sy,float*nx,float*ny,double*Phi,double*obs,double*Xout){
  const int N=P->N,NP=P->NP; const double Tinv=P->Tinv; const V vTinv=S(Tinv), vT=S(Tinv>0?1.0/Tinv:0.0); const int fin=Tinv>0; const F fTi=SF((float)Tinv);
  float p[MAXNP] __attribute__((aligned(64))), rr[MAXNP] __attribute__((aligned(64))), cum[MAXNP] __attribute__((aligned(64)));
  const __mmask16 lastm=(N%16)?(__mmask16)((1u<<(N%16))-1u):(__mmask16)0xffff;
  F Xv=SF(0),sv=SF(0);
  for(int i=0;i<NP;i+=16){
    F pp=ff(lf(nx+i),lf(sx+i),mf(lf(ny+i),lf(sy+i))); _mm512_store_ps(p+i,pp);
    F u=uf(pp); __mmask16 mk=(i+16>N)?lastm:(__mmask16)0xffff;
    if(fin){ F r=expf0(mf(u,fTi)); _mm512_store_ps(rr+i,_mm512_maskz_mov_ps(mk,r)); Xv=af(Xv,_mm512_sub_ps(r,SF(1.f))); } else { _mm512_store_ps(rr+i,_mm512_maskz_mov_ps(mk,SF(1.f))); Xv=af(Xv,u); }
    sv=af(sv,_mm512_abs_ps(pp));
  }
  double X=_mm512_reduce_add_ps(Xv), sm=_mm512_reduce_add_ps(sv)/N; if(fin) X/=Tinv; if(X<1e-9) X=1e-9;
  double cqs=P->cq/(sm+1e-3);
  F carry=SF(0); const __m512i z0=_mm512_setzero_si512(), i15=_mm512_set1_epi32(15);
  #define SH(v,k) _mm512_castsi512_ps(_mm512_alignr_epi32(_mm512_castps_si512(v),z0,16-k))
  for(int i=0;i<NP;i+=16){
    F v=mf(_mm512_load_ps(rr+i),ff(SF((float)cqs),_mm512_abs_ps(_mm512_load_ps(p+i)),SF(1.f)));
    v=af(v,SH(v,1)); v=af(v,SH(v,2)); v=af(v,SH(v,4)); v=af(v,SH(v,8)); v=af(v,carry); carry=_mm512_permutexvar_ps(i15,v); _mm512_store_ps(cum+i,v);
  }
  const double Q=_mm512_cvtss_f32(carry);
  const double b=P->beta*(sm+1e-3), invb=1.0/b, invN=1.0/N;
  *obs=N/(P->e*N+X); *Xout=X;
  const int m=8*P->ng;
  double om[8*MAXG] __attribute__((aligned(64))), Da[8*MAXG] __attribute__((aligned(64))); float cn[8*MAXG], sn[8*MAXG]; int jj[8*MAXG];
  double off=floor(su(P)*m);
  const V lane=_mm512_set_pd(7,6,5,4,3,2,1,0);
  double la[8]; store(la,vlog(_mm512_set_pd(1,1,1,1,1,1,*Phi*invN+P->c2,X*invN+P->c1)));
  double lU=-N*(P->a1*la[0]+0.5*P->a2*la[1]);
  double w1=(double)P->nexp/8.0; __mmask8 kexp=(__mmask8)((1u<<P->nexp)-1u);
  double tot=0;
  for(int g=0;g<P->ng;g++){
    V str=add(add(lane,S(8.0*g)),S(off));
    str=_mm512_mask_sub_pd(str,_mm512_cmp_pd_mask(str,S((double)m),_CMP_GE_OQ),str,S((double)m));
    float tg[8]; _mm256_storeu_ps(tg,_mm512_cvtpd_ps(mul(add(str,u01(rnext(&P->rng))),S(Q/m))));
    V U2=fma(u01(rnext(&P->rng)),S(1.0-2e-13),S(1e-13));
    I r3=rnext(&P->rng); int *J=jj+8*g;
    for(int c=0;c<8;c++){ F t=SF(tg[c]); int cnt=0; for(int i=0;i<NP;i+=16) cnt+=__builtin_popcount(_mm512_cmp_ps_mask(_mm512_load_ps(cum+i),t,_CMP_LE_OQ)); J[c]=cnt>N-1?N-1:cnt; }
    __m256i vj=_mm256_loadu_si256((const __m256i*)J), ia=_mm512_cvtepi64_epi32(_mm512_srli_epi64(r3,50));
    #define GA(a) _mm512_cvtps_pd(_mm256_i32gather_ps(a,vj,4))
    V vp=GA(p),njx=GA(nx),njy=GA(ny),sjx=GA(sx),sjy=GA(sy);
    V cnv=_mm512_i32gather_pd(ia,ctab,8), snv=_mm512_i32gather_pd(ia,stab,8);
    _mm256_storeu_ps(cn+8*g,_mm512_cvtpd_ps(cnv)); _mm256_storeu_ps(sn+8*g,_mm512_cvtpd_ps(snv));
    V a=_mm512_abs_pd(vp);
    __mmask8 neg=_mm512_cmp_pd_mask(vp,S(0),_CMP_LT_OQ)|(_mm512_cmp_pd_mask(vp,S(0),_CMP_EQ_OQ)&_mm512_test_epi64_mask(r3,_mm512_set1_epi64(1<<20)));
    V sg=_mm512_mask_blend_pd(neg,S(1.0),S(-1.0));
    V z=sub(S(0.0),vlog(sub(S(1.0),U2)));
    V D1=mul(sg,sub(add(z,a),S(1.0)));
    V vv=mul(sub(U2,S(0.5)),rsq(mul(U2,sub(S(1.0),U2))));
    V ctr=mul(S(P->kappa),vp);
    V D=_mm512_mask_blend_pd(kexp,fma(S(b),vv,ctr),D1);
    V u=mul(D,sg);
    V f=vexp(sub(sub(a,S(1.0)),u));
    f=_mm512_maskz_mov_pd(_mm512_cmp_pd_mask(u,sub(a,S(1.0)),_CMP_GE_OQ),f);
    V q=mul(sub(D,ctr),S(invb)); V q1=fma(q,q,S(1.0)); V s3=mul(mul(q1,q1),rsq(q1)); // q1^{3/2}
    V fs=mul(f,s3);
    V ratio=_mm512_div_pd(mul(S(Q),fs),mul(fma(S(cqs),a,S(1.0)),fma(S(w1),fs,S((1.0-w1)*0.5*invb))));
    double*Dl=Da+8*g; store(Dl,D);
    float dxa[8],dya[8]; _mm256_storeu_ps(dxa,_mm512_cvtpd_ps(mul(D,njx))); _mm256_storeu_ps(dya,_mm512_cvtpd_ps(mul(D,njy)));
    double Xc[8];
    for(int c=0;c<8;c++){
      const float*gxx=Gxx+(size_t)J[c]*NP,*gxy=Gxy+(size_t)J[c]*NP,*gyy=Gyy+(size_t)J[c]*NP;
      F dx=SF(dxa[c]),dy=SF(dya[c]),acc=SF(0);
      for(int i=0;i<NP;i+=16){
        F k=lf(gxy+i);
        F gx=ff(lf(gxx+i),dx,mf(k,dy)), gy=ff(k,dx,mf(lf(gyy+i),dy));
        F pn=ff(lf(nx+i),gx,ff(lf(ny+i),gy,_mm512_load_ps(p+i)));
        F uu=uf(pn); acc=af(acc,fin?_mm512_sub_ps(expf0(mf(uu,fTi)),SF(1.f)):uu);
      }
      Xc[c]=_mm512_reduce_add_ps(acc);
    }
    V XX=load(Xc); if(fin) XX=mul(XX,vT);
    V nX=fnma(D,njx,sjx), nY=fnma(D,njy,sjy);
    V pnew=sub(mul(cnv,nY),mul(snv,nX));
    V Xn=add(sub(XX,gfun(sub(vp,D),Tinv,vTinv,vT)),gfun(pnew,Tinv,vTinv,vT));
    Xn=_mm512_max_pd(Xn,S(1e-9));
    V Ph=_mm512_max_pd(fma(D,sub(D,mul(S(2.0),vp)),S(*Phi)),S(1e-14));
    V l=S(-lU);
    l=fma(S(-P->a1*N),vlog(fma(Xn,S(invN),S(P->c1))),l); l=fma(S(-0.5*P->a2*N),vlog(fma(Ph,S(invN),S(P->c2))),l);
    V o=mul(ratio,vexp(l));
    store(om+8*g,o); tot+=_mm512_reduce_add_pd(o);
  }
  double t=su(P)*tot; int c=0; for(;c<m-1;c++){ t-=om[c]; if(t<0) break; } while(c>0&&om[c]==0) c--;
  int j=jj[c]; double D=Da[c]; F vx=SF((float)(D*nx[j])),vy=SF((float)(D*ny[j]));
  const float*gxx=Gxx+(size_t)j*NP,*gxy=Gxy+(size_t)j*NP,*gyy=Gyy+(size_t)j*NP;
  *Phi+=D*D-2*D*p[j]; if(*Phi<1e-14) *Phi=1e-14;
  for(int i=0;i<NP;i+=16){ F k=lf(gxy+i); _mm512_storeu_ps(sx+i,af(lf(sx+i),ff(lf(gxx+i),vx,mf(k,vy)))); _mm512_storeu_ps(sy+i,af(lf(sy+i),ff(k,vx,mf(lf(gyy+i),vy)))); }
  nx[j]=-sn[c]; ny[j]=cn[c];
  return tot/(m*(P->e*N+X));
}

int runf(int N,int NP,const float*Gxx,const float*Gxy,const float*Gyy,const double*dp,const int*ip,
        long M,int K,long nk,int B,double thr,uint64_t seed,float*st,double*Phi,double*lr,double*anc,double*diag,double*LW){
  Par P; P.N=N;P.NP=NP; P.Tinv=dp[0];P.e=dp[1];P.a1=dp[2];P.c1=dp[3];P.a2=dp[4];P.c2=dp[5];P.beta=dp[6];P.kappa=dp[7];P.cq=dp[8];P.q11=dp[9];P.q12=dp[10];P.q22=dp[11];P.x0=dp[12];P.p0=dp[13];P.dx=dp[14];P.dp=dp[15];
  P.ng=ip[0];P.nexp=ip[1];P.nu=0;
  if(NP>MAXNP||P.ng>MAXG) return 1;
  static int init=0; if(!init){ init=1; for(int i=0;i<NANG;i++){ ctab[i]=cos(2*M_PI*(i+0.5)/NANG); stab[i]=sin(2*M_PI*(i+0.5)/NANG); } }
  uint64_t x=seed*0x1234567ULL+77; uint64_t tmp[32]; for(int i=0;i<32;i++) tmp[i]=splitmix(&x);
  P.rng.s0=_mm512_loadu_si512(tmp);P.rng.s1=_mm512_loadu_si512(tmp+8);P.rng.s2=_mm512_loadu_si512(tmp+16);P.rng.s3=_mm512_loadu_si512(tmp+24);
  double*W=malloc(M*sizeof(double)); float*hist=calloc((size_t)M*B,sizeof(float)); int*cnt=malloc(M*sizeof(int));
  for(long w=0;w<M;w++) W[w]=1.0;
  const size_t sz=4*(size_t)NP;
  for(int b=0;b<B;b++){
    double lg=0,essm=0,vlm=0,sXm=0,sPm=0; long nres=0;
    for(long kk=0;kk<nk;kk++){
      double sn=0,s2=0,d1=0,d2=0,sX=0,sP=0;
      for(long w=0;w<M;w++){
        float*q=st+w*sz; double lw,wf=1,hs=0,ob,X=0;
        for(int s=0;s<K;s++){ wf*=stepf(&P,Gxx,Gxy,Gyy,q,q+NP,q+2*NP,q+3*NP,Phi+w,&ob,&X); hs+=ob; }
        hist[(size_t)w*B+b]+=(float)hs;
        lw=log(wf); LW[w]+=lw; W[w]*=wf; sn+=W[w]; s2+=W[w]*W[w]; d1+=lw; d2+=lw*lw; sX+=W[w]*X; sP+=W[w]*Phi[w];
      }
      lg+=log(sn/M); double ess=sn*sn/s2/M; essm+=ess; vlm+=d2/M-(d1/M)*(d1/M); sXm+=sX/sn/N; sPm+=sP/sn/N;
      if(ess<thr){
        nres++;
        double u=su(&P),c=0; double sc=M/sn; long tot=0;
        for(long w=0;w<M;w++){ c+=W[w]*sc; long n=(long)ceil(c-u); if(n>M) n=M; if(w==M-1) n=M; cnt[w]=(int)(n-tot); if(cnt[w]<0) cnt[w]=0; tot+=cnt[w]; }
        long d=0;
        for(long w=0;w<M;w++) if(cnt[w]==0){
          while(d<M&&cnt[d]<=1) d++;
          if(d>=M) break;
          memcpy(st+w*sz,st+d*sz,sz*sizeof(float)); Phi[w]=Phi[d]; memcpy(hist+(size_t)w*B,hist+(size_t)d*B,(b+1)*sizeof(float)); cnt[d]--; cnt[w]=1;
        }
        for(long w=0;w<M;w++) W[w]=1.0;
      } else { double sc=M/sn; for(long w=0;w<M;w++) W[w]*=sc; }
    }
    lr[b]=lg/(nk*K); diag[6*b]=essm/nk; diag[6*b+1]=nres; diag[6*b+2]=vlm/nk; diag[6*b+3]=sXm/nk; diag[6*b+4]=sPm/nk;
    double sw=0; double acc[B]; for(int i=0;i<=b;i++) acc[i]=0;
    for(long w=0;w<M;w++){ sw+=W[w]; float*h=hist+(size_t)w*B; for(int i=0;i<=b;i++) acc[i]+=W[w]*h[i]; }
    for(int i=0;i<=b;i++) anc[(size_t)b*B+i]=acc[i]/(sw*nk*K);
  }
  free(W);free(hist);free(cnt); return 0;
}
