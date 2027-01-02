// Directed rounding by AVX-512 *embedded* rounding: the rounding direction is part of the machine
// instruction, so the result does not depend on MXCSR and the compiler cannot fold or re-associate it.
// Scalar helpers, intervals, and first order affine forms (6 noise symbols + 1 error term).
#pragma once
#include <immintrin.h>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <algorithm>
#include <limits>

#define R_UP (_MM_FROUND_TO_POS_INF|_MM_FROUND_NO_EXC)
#define R_DN (_MM_FROUND_TO_NEG_INF|_MM_FROUND_NO_EXC)
#define S1(x) _mm_set_sd(x)
#define G1(x) _mm_cvtsd_f64(x)
static inline double addu(double a,double b){return G1(_mm_add_round_sd(S1(a),S1(b),R_UP));}
static inline double addd(double a,double b){return G1(_mm_add_round_sd(S1(a),S1(b),R_DN));}
static inline double subu(double a,double b){return G1(_mm_sub_round_sd(S1(a),S1(b),R_UP));}
static inline double subd(double a,double b){return G1(_mm_sub_round_sd(S1(a),S1(b),R_DN));}
static inline double mulu(double a,double b){return G1(_mm_mul_round_sd(S1(a),S1(b),R_UP));}
static inline double muld(double a,double b){return G1(_mm_mul_round_sd(S1(a),S1(b),R_DN));}
static inline double divu(double a,double b){return G1(_mm_div_round_sd(S1(a),S1(b),R_UP));}
static inline double divd(double a,double b){return G1(_mm_div_round_sd(S1(a),S1(b),R_DN));}
static inline double sqrtu(double a){return G1(_mm_sqrt_round_sd(S1(a),S1(a),R_UP));}
static inline double sqrtd(double a){return G1(_mm_sqrt_round_sd(S1(a),S1(a),R_DN));}
static const double QNAN=std::numeric_limits<double>::quiet_NaN();
static const double DINF=std::numeric_limits<double>::infinity();

// ---------------------------------------------------------------- intervals
struct I{ double lo,hi; I(){} I(double a):lo(a),hi(a){} I(double a,double b):lo(a),hi(b){} };
static inline bool ok(I a){return a.lo<=a.hi && a.lo>-DINF && a.hi<DINF;}
static inline I operator+(I a,I b){return I(addd(a.lo,b.lo),addu(a.hi,b.hi));}
static inline I operator-(I a,I b){return I(subd(a.lo,b.hi),subu(a.hi,b.lo));}
static inline I operator-(I a){return I(-a.hi,-a.lo);}
static inline double min4(double a,double b,double c,double d){ if(!(a==a&&b==b&&c==c&&d==d)) return QNAN; return std::min(std::min(a,b),std::min(c,d));}
static inline double max4(double a,double b,double c,double d){ if(!(a==a&&b==b&&c==c&&d==d)) return QNAN; return std::max(std::max(a,b),std::max(c,d));}
static inline I operator*(I a,I b){
  return I(min4(muld(a.lo,b.lo),muld(a.lo,b.hi),muld(a.hi,b.lo),muld(a.hi,b.hi)),
           max4(mulu(a.lo,b.lo),mulu(a.lo,b.hi),mulu(a.hi,b.lo),mulu(a.hi,b.hi)));}
static inline I inv(I a){ if(!(a.lo>0||a.hi<0)) return I(QNAN,QNAN); return I(divd(1,a.hi),divu(1,a.lo)); }
static inline I operator/(I a,I b){ if(!(b.lo>0||b.hi<0)) return I(QNAN,QNAN);
  return I(min4(divd(a.lo,b.lo),divd(a.lo,b.hi),divd(a.hi,b.lo),divd(a.hi,b.hi)),
           max4(divu(a.lo,b.lo),divu(a.lo,b.hi),divu(a.hi,b.lo),divu(a.hi,b.hi)));}
static inline I sqr(I a){ if(!(a.lo<=a.hi)) return I(QNAN,QNAN); double l=std::fabs(a.lo),h=std::fabs(a.hi); double M=std::max(l,h),m=(a.lo<=0&&a.hi>=0)?0:std::min(l,h); return I(muld(m,m),mulu(M,M)); }
static inline I sqrt(I a){ if(!(a.lo>=0)) return I(QNAN,QNAN); return I(sqrtd(a.lo),sqrtu(a.hi)); }
static inline I hull(I a,I b){ if(!(a.lo<=a.hi&&b.lo<=b.hi)) return I(QNAN,QNAN); return I(std::min(a.lo,b.lo),std::max(a.hi,b.hi)); }
static inline I abs(I a){ if(!(a.lo<=a.hi)) return I(QNAN,QNAN); if(a.lo>=0) return a; if(a.hi<=0) return -a; return I(0,std::max(-a.lo,a.hi)); }
static inline double mag(I a){ return abs(a).hi; }

// pi
static inline I PI_I(){ return I(3.141592653589793,3.1415926535897936); }      // 0x1.921fb54442d18p+1 and its successor
static inline I HPI_I(){ return I(1.5707963267948966,1.5707963267948968); }

// rigorous sin, cos of a double |x|<100: reduction by multiples of pi/2, Taylor polynomials, remainder
static inline void sincosI(double x,I&s,I&c){
  if(!(std::fabs(x)<100)){ s=c=I(-1,1); return; }
  double k=std::nearbyint(x*0.6366197723675814); int ki=(int)k;
  I y=I(x)-I(k)*HPI_I();
  I y2=sqr(y);
  // sin y = y*(1 - y2/6(1 - y2/20(1 - ...)))  Horner with intervals, last remainder |y|^{2n+3}/(2n+3)!
  I ps(1),pc(1);
  for(int n=10;n>=1;n--){ ps=I(1)-y2/I((2.0*n)*(2.0*n+1))*ps; pc=I(1)-y2/I((2.0*n-1)*(2.0*n))*pc; }
  // after degree 21 / 20: remainder |y|<=0.7854.. : |y|^23/23! < 1e-24 ; |y|^22/22! < 1e-23
  I Y=abs(y); if(!(Y.hi<0.8)){ s=c=I(-1,1); return; }
  I ss=y*ps+I(-1e-22,1e-22), cc=pc+I(-1e-22,1e-22);
  switch(((ki%4)+4)%4){ case 0:s=ss;c=cc;break; case 1:s=cc;c=-ss;break; case 2:s=-ss;c=-cc;break; default:s=-cc;c=ss; }
  s.lo=std::max(s.lo,-1.0); s.hi=std::min(s.hi,1.0); c.lo=std::max(c.lo,-1.0); c.hi=std::min(c.hi,1.0);
}

// ---------------------------------------------------------------- affine forms
// value = v0 + sum_{i=1..6} v_i eps_i + e,  |eps_i|<=1, |e|<=v7
static inline double hsum(__m512d x,std::integral_constant<int,1>){ // rounding up
  __m512d y=_mm512_shuffle_f64x2(x,x,0x4E); x=_mm512_add_round_pd(x,y,R_UP);
  y=_mm512_shuffle_f64x2(x,x,0xB1); x=_mm512_add_round_pd(x,y,R_UP);
  y=_mm512_permute_pd(x,0x55); x=_mm512_add_round_pd(x,y,R_UP); return _mm512_cvtsd_f64(x); }
static inline double hsum(__m512d x,std::integral_constant<int,0>){ // rounding down
  __m512d y=_mm512_shuffle_f64x2(x,x,0x4E); x=_mm512_add_round_pd(x,y,R_DN);
  y=_mm512_shuffle_f64x2(x,x,0xB1); x=_mm512_add_round_pd(x,y,R_DN);
  y=_mm512_permute_pd(x,0x55); x=_mm512_add_round_pd(x,y,R_DN); return _mm512_cvtsd_f64(x); }
#define HU(x) hsum(x,std::integral_constant<int,1>())
#define HD(x) hsum(x,std::integral_constant<int,0>())

struct A{ __m512d v; A(){} explicit A(__m512d x):v(x){} A(double c):v(_mm512_maskz_broadcastsd_pd(1,_mm_set_sd(c))){}
  double operator[](int i)const{ alignas(64) double t[8]; _mm512_store_pd(t,v); return t[i]; }
  double c()const{ return _mm512_cvtsd_f64(v); } };
static inline A Abad(){ return A(_mm512_set1_pd(QNAN)); }
static inline double errof(A a){ return a[7]; }
static inline A seterr(__m512d u,double e){ return A(_mm512_mask_broadcastsd_pd(u,0x80,S1(e))); }
static inline double rad(A a){ return HU(_mm512_maskz_mov_pd(0xFE,_mm512_abs_pd(a.v))); }
static inline I range(A a){ double r=rad(a),c=a.c(); return I(subd(c,r),addu(c,r)); }
static inline A fromI(I a){ if(!(a.lo<=a.hi)) return Abad(); double m=0.5*(a.lo+a.hi); if(!(std::fabs(m)<DINF)) return Abad();
  double r=std::max(subu(a.hi,m),subu(m,a.lo)); return seterr(_mm512_maskz_broadcastsd_pd(1,_mm_set_sd(m)),r); }
static inline A var(int i,double lo,double hi){ double m=0.5*(lo+hi); double r=std::max(subu(hi,m),subu(m,lo));
  __m512d u=_mm512_maskz_broadcastsd_pd(1,_mm_set_sd(m)); return A(_mm512_mask_broadcastsd_pd(u,(__mmask8)(1<<i),S1(r))); }
static inline A operator-(A a){ return A(_mm512_mask_sub_pd(a.v,0x7F,_mm512_setzero_pd(),a.v)); } // exact
static inline A operator+(A a,A b){ __m512d u=_mm512_add_round_pd(a.v,b.v,R_UP), d=_mm512_add_round_pd(a.v,b.v,R_DN);
  return seterr(u,HU(_mm512_mask_sub_round_pd(u,0x7F,u,d,R_UP))); }
static inline A operator-(A a,A b){ return a+(-b); }
static inline A operator+(A a,double b){ double c=a.c(),u=addu(c,b),d=addd(c,b); double e=addu(errof(a),subu(u,d));
  return seterr(_mm512_mask_broadcastsd_pd(a.v,1,S1(u)),e); }
static inline A operator+(double b,A a){ return a+b; }
static inline A operator-(A a,double b){ return a+(-b); }
static inline A operator-(double b,A a){ return (-a)+b; }
static inline A operator*(A a,double k){ __m512d kk=_mm512_set1_pd(k); kk=_mm512_mask_abs_pd(kk,0x80,kk);
  __m512d u=_mm512_mul_round_pd(a.v,kk,R_UP), d=_mm512_mul_round_pd(a.v,kk,R_DN);
  return seterr(u,HU(_mm512_mask_sub_round_pd(u,0x7F,u,d,R_UP))); }
static inline A operator*(double k,A a){ return a*k; }
static inline A adderr(A a,double e){ return seterr(a.v,addu(errof(a),e)); }
static inline A operator*(A a,A b){
  __m512d a0=_mm512_broadcastsd_pd(_mm512_castpd512_pd128(a.v)), b0=_mm512_broadcastsd_pd(_mm512_castpd512_pd128(b.v));
  a0=_mm512_mask_abs_pd(a0,0x80,a0); b0=_mm512_mask_abs_pd(b0,0x80,b0);
  __m512d al=_mm512_maskz_mov_pd(0xFE,a.v), bl=_mm512_maskz_mov_pd(0xFE,b.v);
  __m512d aa=_mm512_abs_pd(al), ab=_mm512_abs_pd(bl);
  double q=mulu(HU(aa),HU(ab));
  // diagonal products a_i b_i eps_i^2 with eps_i^2 in [0,1]: move half of them to the centre
  __m512d pu=_mm512_maskz_mul_round_pd(0x7E,al,bl,R_UP), pd=_mm512_maskz_mul_round_pd(0x7E,al,bl,R_DN);
  double su=0.5*HU(pu), sd=0.5*HD(pd), sa=0.5*HD(_mm512_maskz_mul_round_pd(0x7E,aa,ab,R_DN));
  q=subu(q,sa);
  __m512d tu=_mm512_mul_round_pd(b0,al,R_UP), td=_mm512_mul_round_pd(b0,al,R_DN);
  __m512d u=_mm512_fmadd_round_pd(a0,b.v,tu,R_UP), d=_mm512_fmadd_round_pd(a0,b.v,td,R_DN);
  double cu=addu(_mm512_cvtsd_f64(u),su), cd=addd(_mm512_cvtsd_f64(d),sd);
  __m512d e=_mm512_mask_sub_round_pd(u,0x7E,u,d,R_UP); e=_mm512_mask_broadcastsd_pd(e,1,S1(subu(cu,cd)));
  double er=addu(HU(e),q);
  return seterr(_mm512_mask_broadcastsd_pd(u,1,S1(cu)),er); }
static inline A sqr(A a){ return a*a; }
static inline A operator*(A a,I k){ return a*fromI(k); }
static inline A operator+(A a,I k){ return a+fromI(k); }
// first order Taylor form: f0 contains f(c), f1 contains f'(c), f2 contains f'' on range(x)
static inline A taylor1(A x,I f0,I f1,I f2){
  if(!(f0.lo<=f0.hi&&f1.lo<=f1.hi&&f2.lo<=f2.hi)) return Abad();
  double r=rad(x), r2=mulu(r,r)*0.5;
  I q(std::min(0.0,muld(f2.lo,r2)),std::max(0.0,mulu(f2.hi,r2)));
  I c=f0+q; double m=0.5*(c.lo+c.hi), e0=std::max(subu(c.hi,m),subu(m,c.lo));
  double g=0.5*(f1.lo+f1.hi), ge=std::max(subu(f1.hi,g),subu(g,f1.lo));
  __m512d kk=_mm512_set1_pd(g); kk=_mm512_mask_abs_pd(kk,0x80,kk);
  __m512d xl=_mm512_maskz_mov_pd(0xFE,x.v);
  __m512d u=_mm512_mul_round_pd(xl,kk,R_UP), d=_mm512_mul_round_pd(xl,kk,R_DN);
  double er=HU(_mm512_mask_sub_round_pd(u,0x7F,u,d,R_UP));
  er=addu(er,addu(e0,mulu(ge,r)));
  return seterr(_mm512_mask_broadcastsd_pd(u,1,S1(m)),er); }
static inline A inv(A x){ I R=range(x); if(!(R.lo>0||R.hi<0)) return Abad(); I c(x.c()); I ic=inv(c); I i2=inv(R);
  return taylor1(x,ic,-(ic*ic),I(2)*i2*sqr(i2)); }
static inline A operator/(A a,A b){ return a*inv(b); }
static inline A operator/(double a,A b){ return a*inv(b); }
static inline A sqrt(A x){ I R=range(x); if(!(R.lo>0)) return Abad(); I c(x.c()); I s=sqrt(c), S=sqrt(R);
  return taylor1(x,s,inv(I(2)*s),-inv(I(4)*S*R)); }
// x^(-n/2), n>=1
static inline I powi(I a,int n){ I r(1); for(int i=0;i<n;i++) r=r*a; return r; }
static inline A powmh(A x,int n){ I R=range(x); if(!(R.lo>0)) return Abad(); I c(x.c()); I s=inv(sqrt(c)), S=inv(sqrt(R));
  double h=0.5*n; I f0=powi(s,n), f1=-(I(h)*powi(s,n+2)), f2=I(h*(h+1))*powi(S,n+4); return taylor1(x,f0,f1,f2); }
static inline void sincos(A x,A&s,A&c){ I s0,c0; sincosI(x.c(),s0,c0); double r=rad(x);
  I sr(std::max(-1.0,subd(s0.lo,r)),std::min(1.0,addu(s0.hi,r))), cr(std::max(-1.0,subd(c0.lo,r)),std::min(1.0,addu(c0.hi,r)));
  s=taylor1(x,s0,c0,-sr); c=taylor1(x,c0,-s0,-cr); }
// drop the dependence on noise symbol i by its mean over eps_i in [-1,1]  (the linear term averages to 0)
static inline A meanover(A a,int i){ return A(_mm512_mask_mov_pd(a.v,(__mmask8)(1<<i),_mm512_setzero_pd())); }
// enclosure as error term only for symbol i
static inline double lower(A a){ double r=rad(a); return subd(a.c(),r); }
static inline double upper(A a){ double r=rad(a); return addu(a.c(),r); }

// ---------------------------------------------------------------- the same names for double (floating point tests only)
static inline double sqr(double a){return a*a;}
static inline double inv(double a){return 1/a;}
static inline double powmh(double x,int n){ return std::pow(x,-0.5*n); }
static inline double lower(double a){return a;} static inline double upper(double a){return a;}
