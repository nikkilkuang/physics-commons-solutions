// immintrin.h -- stands in for the compiler's header of the same name, so that the second proof can be built for processors without AVX-512.
//
// rnd.hpp takes its directed rounding from AVX-512 instructions. When this folder is searched first for header files (option -Iportable, set by
// ../build.sh if the processor has no AVX-512), the operations below are used instead: exactly those that occur in the programs of this folder, in
// C++ with the vector types of GCC and Clang, for any processor with IEEE double arithmetic in the default mode (rounding to nearest). The programs themselves are not changed.
//
// How an operation is rounded up. Let e be the exact result and x the double nearest to it (that is what +,*,/,sqrt,fma return).
// If e<=x, the result is x; otherwise it is the next double above x. So only the sign of e-x is needed:
//   a+b      two_sum gives t with a+b=x+t exactly
//   a*b      fma(a,b,-x) is the double nearest to a*b-x, so it has the same sign and is 0 only if a*b=x
//   a/b      the sign of a-x*b, found in the same way, times the sign of b
//   sqrt(a)  the sign of a-x*x, found in the same way
//   a*b+c    p=a*b (rounded), q=fma(a,b,-p)=a*b-p; c+q=h+l and p+h=s+t (two_sum), so e-x=(s-x)+t+l; the first two of these three additions are
//            done with two_sum, and if both are exact, the sign of the last, rounded sum is the sign of e-x
// These statements need numbers that are neither tiny nor huge (otherwise a difference could be rounded to 0 or overflow). So the sign is used only if
//   a+b: |x|<=2^1000;    a*b: 2^-900<=|x|<=2^1000;    a/b: the same for x and for a;    sqrt(a): the same for a;
//   a*b+c: the same for p (or a factor is 0), |c| and |x| are <=2^1000, and the first two additions in the last line are exact.
// A result that is exact because a factor, a numerator or the number under the root is 0 is taken as it is, and so is the infinity of a division by 0. In all other
// cases the next double above x is taken without looking at the sign; this is still an upper bound, because x is the nearest double. (If an operand is infinite, the
// bound can be the largest double where the instruction gives infinity; it is still a bound.) Rounding down is done by changing signs.
//
// Compile with -ffp-contract=off (products must not be fused with later sums) and without -ffast-math or any part of it. -ffast-math and -ffinite-math-only are
// refused below, and the self-test at the end stops the program if sums are re-ordered (-fassociative-math, -funsafe-math-optimizations). It does not notice
// -ffp-contract=on or fast (no wrong result was found with them).
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstring>
#if defined(__FAST_MATH__) || (defined(__FINITE_MATH_ONLY__) && __FINITE_MATH_ONLY__)
#error "strict IEEE arithmetic is needed: no -ffast-math, no -ffinite-math-only"
#endif
#define _MM_FROUND_TO_NEAREST_INT 0x00   // used only by a control that must fail (../controls.sh, A)
#define _MM_FROUND_TO_NEG_INF 0x01
#define _MM_FROUND_TO_POS_INF 0x02
#define _MM_FROUND_NO_EXC 0x08

typedef double __m512d __attribute__((vector_size(64)));
typedef double __m128d __attribute__((vector_size(16)));
typedef unsigned char __mmask8;

namespace port {
typedef double V1 __attribute__((vector_size(8)));      // one double
typedef long long N1 __attribute__((vector_size(8)));
typedef long long N8 __attribute__((vector_size(64)));

// V: vector of n doubles, N: vector of n 64-bit integers; a comparison gives -1 (true) or 0 in every place
template<class V,class N,int n> struct Ops{
  static const int UP=_MM_FROUND_TO_POS_INF, DN=_MM_FROUND_TO_NEG_INF;
  static inline V all(double c){ V r; for(int i=0;i<n;i++) r[i]=c; return r; }
  static inline V sel(N m,V a,V b){ return (V)((m&(N)a)|(~m&(N)b)); }                       // m ? a : b
  static inline V abs(V a){ V r; for(int i=0;i<n;i++) r[i]=__builtin_fabs(a[i]); return r; }
  static inline V fma(V a,V b,V c){ V r; for(int i=0;i<n;i++) r[i]=__builtin_fma(a[i],b[i],c[i]); return r; }
  // the next double above x, for x not +inf and not a NaN: as integers, positive doubles increase and negative ones decrease
  static inline V next(V x){ N s=(N)(x>all(0)); V y=(V)((N)x-1-2*s); return sel((N)(x==all(0)),all(0x1p-1074),y); }
  // x: nearest double; err has the sign of e-x where reg is true; exact: x is known to be the exact result
  static inline V up(V x,V err,N reg,N exact){ N keep=(N)(x!=x)|(N)(x==all(__builtin_inf()))|exact|(reg&~(N)(err>all(0))); return sel(keep,x,next(x)); }
  static inline N size_ok(V x){ V a=abs(x); return (N)(a>=all(0x1p-900))&(N)(a<=all(0x1p1000)); }
  static inline N small(V x){ return (N)(abs(x)<=all(0x1p1000)); }
  static inline void two_sum(V a,V b,V&s,V&t){ s=a+b; V bb=s-a; V aa=s-bb; V db=b-bb; V da=a-aa; t=da+db; }
  static inline V addu(V a,V b){ V s,t; two_sum(a,b,s,t); return up(s,t,small(s),(N)(s!=s)); }
  static inline V mulu(V a,V b){ V p=a*b; V q=fma(a,b,-p); return up(p,q,size_ok(p),(N)(a==all(0))|(N)(b==all(0))); }
  static inline V divu(V a,V b){ V x=a/b; V d=fma(-x,b,a); return up(x,sel((N)(b>all(0)),d,-d),size_ok(x)&size_ok(a),(N)(a==all(0))|(N)(b==all(0))); }
  static inline V fmau(V a,V b,V c){ V x=fma(a,b,c); V p=a*b; V q=fma(a,b,-p); V h,l,s,t,x1,y1,x2,y2; two_sum(c,q,h,l); two_sum(p,h,s,t); two_sum(s,-x,x1,y1); two_sum(x1,t,x2,y2);
    V err=x2+l; N z=(N)(a==all(0))|(N)(b==all(0)); return up(x,err,(size_ok(p)|z)&small(c)&small(x)&(N)(y1==all(0))&(N)(y2==all(0)),(N)(x!=x)); }
  static inline V add(V a,V b,int R){ return (R&UP)?addu(a,b):(R&DN)?-addu(-a,-b):a+b; }
  static inline V mul(V a,V b,int R){ return (R&UP)?mulu(a,b):(R&DN)?-mulu(-a,b):a*b; }
  static inline V div(V a,V b,int R){ return (R&UP)?divu(a,b):(R&DN)?-divu(-a,b):a/b; }
  static inline V fmadd(V a,V b,V c,int R){ return (R&UP)?fmau(a,b,c):(R&DN)?-fmau(-a,b,-c):fma(a,b,c); }
  static inline V sqrt(V a,int R){ V x; for(int i=0;i<n;i++) x[i]=__builtin_sqrt(a[i]); V d=fma(-x,x,a); N z=(N)(a==all(0));
    return (R&UP)?up(x,d,size_ok(a),z):(R&DN)?-up(-x,-d,size_ok(a),z):x; }
};
typedef Ops<V1,N1,1> O1;
typedef Ops<__m512d,N8,8> O8;
static inline V1 lo(__m128d a){ V1 r={a[0]}; return r; }
static inline __m128d put(__m128d a,V1 x){ a[0]=x[0]; return a; }
static inline __m512d mix(__m512d s,__mmask8 k,__m512d a){ for(int i=0;i<8;i++) s[i]=(k>>i&1)?a[i]:s[i]; return s; }   // places with bit 1 from a, others from s
}

static inline __m128d _mm_set_sd(double x){ __m128d r={x,0}; return r; }
static inline double _mm_cvtsd_f64(__m128d a){ return a[0]; }
static inline __m128d _mm_add_round_sd(__m128d a,__m128d b,int R){ return port::put(a,port::O1::add(port::lo(a),port::lo(b),R)); }
static inline __m128d _mm_sub_round_sd(__m128d a,__m128d b,int R){ return port::put(a,port::O1::add(port::lo(a),-port::lo(b),R)); }
static inline __m128d _mm_mul_round_sd(__m128d a,__m128d b,int R){ return port::put(a,port::O1::mul(port::lo(a),port::lo(b),R)); }
static inline __m128d _mm_div_round_sd(__m128d a,__m128d b,int R){ return port::put(a,port::O1::div(port::lo(a),port::lo(b),R)); }
static inline __m128d _mm_sqrt_round_sd(__m128d a,__m128d b,int R){ return port::put(a,port::O1::sqrt(port::lo(b),R)); }

static inline __m512d _mm512_set1_pd(double x){ return port::O8::all(x); }
static inline __m512d _mm512_setzero_pd(){ return port::O8::all(0); }
static inline __m512d _mm512_load_pd(const void*p){ __m512d r; memcpy(&r,p,sizeof r); return r; }
static inline void _mm512_store_pd(void*p,__m512d a){ memcpy(p,&a,sizeof a); }
static inline double _mm512_cvtsd_f64(__m512d a){ return a[0]; }
static inline __m128d _mm512_castpd512_pd128(__m512d a){ __m128d r={a[0],a[1]}; return r; }
static inline __m512d _mm512_broadcastsd_pd(__m128d a){ return port::O8::all(a[0]); }
static inline __m512d _mm512_mask_broadcastsd_pd(__m512d s,__mmask8 k,__m128d a){ return port::mix(s,k,port::O8::all(a[0])); }
static inline __m512d _mm512_maskz_broadcastsd_pd(__mmask8 k,__m128d a){ return port::mix(port::O8::all(0),k,port::O8::all(a[0])); }
static inline __m512d _mm512_mask_mov_pd(__m512d s,__mmask8 k,__m512d a){ return port::mix(s,k,a); }
static inline __m512d _mm512_maskz_mov_pd(__mmask8 k,__m512d a){ return port::mix(port::O8::all(0),k,a); }
static inline __m512d _mm512_abs_pd(__m512d a){ return port::O8::abs(a); }
static inline __m512d _mm512_mask_abs_pd(__m512d s,__mmask8 k,__m512d a){ return port::mix(s,k,port::O8::abs(a)); }
static inline __m512d _mm512_shuffle_f64x2(__m512d a,__m512d b,int c){ __m512d r;                                     // pairs of doubles: two from a, two from b
  for(int i=0;i<4;i++){ int j=c>>2*i&3; const __m512d&s=i<2?a:b; r[2*i]=s[2*j]; r[2*i+1]=s[2*j+1]; } return r; }
static inline __m512d _mm512_permute_pd(__m512d a,int c){ __m512d r; for(int i=0;i<8;i++) r[i]=a[(i&6)+(c>>i&1)]; return r; }
static inline __m512d _mm512_add_round_pd(__m512d a,__m512d b,int R){ return port::O8::add(a,b,R); }
static inline __m512d _mm512_mul_round_pd(__m512d a,__m512d b,int R){ return port::O8::mul(a,b,R); }
static inline __m512d _mm512_fmadd_round_pd(__m512d a,__m512d b,__m512d c,int R){ return port::O8::fmadd(a,b,c,R); }
static inline __m512d _mm512_maskz_mul_round_pd(__mmask8 k,__m512d a,__m512d b,int R){ return port::mix(port::O8::all(0),k,port::O8::mul(a,b,R)); }
static inline __m512d _mm512_mask_sub_round_pd(__m512d s,__mmask8 k,__m512d a,__m512d b,int R){ return port::mix(s,k,port::O8::add(a,-b,R)); }
static inline __m512d _mm512_mask_sub_pd(__m512d s,__mmask8 k,__m512d a,__m512d b){ return port::mix(s,k,a-b); }      // rounded to nearest

namespace port {   // self-test at the start of the program, with operands that the compiler cannot see: a wrong compiler option stops the program
static inline bool selftest(){ volatile double v[4]={1,0x1p-80,3,0.1}; double u=0x1p-52; const int U=_MM_FROUND_TO_POS_INF,D=_MM_FROUND_TO_NEG_INF; bool g=true;
  V1 a={v[0]},e={v[1]},c={v[2]},t={v[3]}; 
  g=g&&O1::add(a,e,U)[0]==1+u&&O1::add(a,e,D)[0]==1&&O1::add(a,-e,U)[0]==1&&O1::add(a,-e,D)[0]==1-u/2;
  g=g&&O1::div(a,c,D)[0]==0x1.5555555555555p-2&&O1::div(a,c,U)[0]==0x1.5555555555556p-2&&O1::div(-a,c,D)[0]==-0x1.5555555555556p-2;
  g=g&&O1::mul(t,t,D)[0]==0x1.47ae147ae147bp-7&&O1::mul(t,t,U)[0]==0x1.47ae147ae147cp-7&&O1::mul(-t,t,U)[0]==-0x1.47ae147ae147bp-7;
  g=g&&O1::sqrt(c,D)[0]==0x1.bb67ae8584caap+0&&O1::sqrt(c,U)[0]==0x1.bb67ae8584cabp+0;
  g=g&&O1::fmadd(a,a,e,U)[0]==1+u&&O1::fmadd(a,a,e,D)[0]==1&&O1::fmadd(t,t,-O1::mul(t,t,D),D)[0]>0&&O1::fmadd(t,t,-O1::mul(t,t,U),U)[0]<0;
  if(!g){ fprintf(stderr,"portable/immintrin.h: self-test failed (compiler options?)\n"); abort(); } return g; }
static const bool selftest_done=selftest();
}
