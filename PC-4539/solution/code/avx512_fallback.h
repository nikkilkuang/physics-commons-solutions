// Portable replacement for the AVX-512 intrinsics used in this directory (GCC/Clang vector extensions, no x86 needed).
// Included by epm.c if the compiler has no AVX-512 (or with -DNO_AVX512).  Same algorithms and random numbers; results agree with the AVX-512 version up to rounding.  About 1.5 times slower.
#ifndef AVX512_FALLBACK_H
#define AVX512_FALLBACK_H
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef float __m512 __attribute__((vector_size(64),aligned(64)));
typedef int32_t __m512i __attribute__((vector_size(64),aligned(64)));
typedef uint32_t fb_u __attribute__((vector_size(64),aligned(64)));
typedef uint16_t __mmask16;
#define FB static inline __attribute__((always_inline))
#define _MM_MANT_NORM_1_2 0
#define _MM_MANT_SIGN_zero 0
// loops over plain arrays, because compilers vectorise these best
#define LD(T,x,a) T x[16]; memcpy(x,&a,64)
#define MAP(TR,V,e) TR o[16]; for(int i=0;i<16;i++) o[i]=e; V r; memcpy(&r,o,64); return r
FB __m512 _mm512_setzero_ps(void){ __m512 r={0}; return r; }
FB __m512 _mm512_set1_ps(float a){ MAP(float,__m512,a); }
FB __m512i _mm512_set1_epi32(int32_t a){ MAP(int32_t,__m512i,a); }
FB __m512 _mm512_add_ps(__m512 a,__m512 b){ return a+b; }
FB __m512 _mm512_sub_ps(__m512 a,__m512 b){ return a-b; }
FB __m512 _mm512_mul_ps(__m512 a,__m512 b){ return a*b; }
FB __m512 _mm512_div_ps(__m512 a,__m512 b){ return a/b; }
FB __m512 _mm512_fmadd_ps(__m512 a,__m512 b,__m512 c){ return a*b+c; }
FB __m512 _mm512_fmsub_ps(__m512 a,__m512 b,__m512 c){ return a*b-c; }
FB __m512 _mm512_fnmadd_ps(__m512 a,__m512 b,__m512 c){ return c-a*b; }
FB __m512 _mm512_sqrt_ps(__m512 a){ LD(float,x,a); MAP(float,__m512,sqrtf(x[i])); }
FB __m512 _mm512_rsqrt14_ps(__m512 a){ LD(float,x,a); MAP(float,__m512,1.0f/sqrtf(x[i])); }
FB __m512 _mm512_max_ps(__m512 a,__m512 b){ LD(float,x,a); LD(float,y,b); MAP(float,__m512,x[i]>y[i]?x[i]:y[i]); }
FB __m512 _mm512_min_ps(__m512 a,__m512 b){ LD(float,x,a); LD(float,y,b); MAP(float,__m512,x[i]<y[i]?x[i]:y[i]); }
FB __m512 _mm512_castsi512_ps(__m512i a){ __m512 r; memcpy(&r,&a,64); return r; }
FB __m512i _mm512_castps_si512(__m512 a){ __m512i r; memcpy(&r,&a,64); return r; }
FB __m512i _mm512_xor_si512(__m512i a,__m512i b){ return a^b; }
FB __m512i _mm512_and_si512(__m512i a,__m512i b){ return a&b; }
FB __m512i _mm512_or_si512(__m512i a,__m512i b){ return a|b; }
FB __m512 _mm512_abs_ps(__m512 a){ LD(float,x,a); MAP(float,__m512,fabsf(x[i])); }
FB __m512i _mm512_add_epi32(__m512i a,__m512i b){ return (__m512i)((fb_u)a+(fb_u)b); }
FB __m512i _mm512_mullo_epi32(__m512i a,__m512i b){ return (__m512i)((fb_u)a*(fb_u)b); }
FB __m512i _mm512_min_epi32(__m512i a,__m512i b){ LD(int32_t,x,a); LD(int32_t,y,b); MAP(int32_t,__m512i,x[i]<y[i]?x[i]:y[i]); }
FB __m512i fb_sll(__m512i a,int n){ LD(uint32_t,x,a); MAP(uint32_t,__m512i,x[i]<<n); }
FB __m512i fb_srl(__m512i a,int n){ LD(uint32_t,x,a); MAP(uint32_t,__m512i,x[i]>>n); }
#define _mm512_slli_epi32(a,n) fb_sll(a,n)
#define _mm512_rol_epi32(a,n) _mm512_or_si512(fb_sll(a,n),fb_srl(a,32-(n)))
FB __m512i _mm512_cvttps_epi32(__m512 a){ LD(float,x,a); MAP(int32_t,__m512i,(int32_t)(x[i]<2147483520.0f?x[i]:2147483520.0f)); }
FB __m512 _mm512_cvtepi32_ps(__m512i a){ LD(int32_t,x,a); MAP(float,__m512,(float)x[i]); }
FB __m512 _mm512_loadu_ps(const float*p){ __m512 r; memcpy(&r,p,64); return r; }
FB __m512i _mm512_loadu_si512(const void*p){ __m512i r; memcpy(&r,p,64); return r; }
FB void _mm512_storeu_ps(float*p,__m512 a){ memcpy(p,&a,64); }
// masks: in this code always the lowest n lanes
FB __m512 _mm512_maskz_loadu_ps(__mmask16 k,const float*p){ if(k==0xffff) return _mm512_loadu_ps(p); __m512 r={0}; memcpy(&r,p,4*__builtin_popcount(k)); return r; }
FB void _mm512_mask_storeu_ps(float*p,__mmask16 k,__m512 a){ if(k==0xffff) memcpy(p,&a,64); else memcpy(p,&a,4*__builtin_popcount(k)); }
FB __m512 fb_sel(__mmask16 k,__m512 a,__m512 b){ LD(float,x,a); LD(float,y,b); int n=__builtin_popcount(k); MAP(float,__m512,i<n?x[i]:y[i]); }
FB __m512 _mm512_mask_add_ps(__m512 s,__mmask16 k,__m512 a,__m512 b){ return k==0xffff? a+b : fb_sel(k,a+b,s); }
FB __m512 _mm512_mask3_fmadd_ps(__m512 a,__m512 b,__m512 c,__mmask16 k){ return k==0xffff? a*b+c : fb_sel(k,a*b+c,c); }
FB float _mm512_reduce_add_ps(__m512 a){ LD(float,x,a); float s=0; for(int i=0;i<16;i++) s+=x[i]; return s; }
FB float _mm512_reduce_max_ps(__m512 a){ LD(float,x,a); float s=x[0]; for(int i=1;i<16;i++) s=x[i]>s?x[i]:s; return s; }
FB float _mm512_cvtss_f32(__m512 a){ float x; memcpy(&x,&a,4); return x; }
FB __m512 _mm512_permutexvar_ps(__m512i k,__m512 a){ LD(int32_t,q,k); LD(float,x,a); MAP(float,__m512,x[q[i]&15]); }
FB __m512 fb_gather(__m512i k,const float*b){ LD(int32_t,q,k); MAP(float,__m512,b[q[i]]); }
#define _mm512_i32gather_ps(k,b,s) fb_gather(k,b)      // scale 4 only
// t - floor(t) (the only mode used: imm = 0x09), 2^floor(t) p, exponent and mantissa of a positive normal number
FB __m512 fb_frac(__m512 t){ LD(float,x,t); MAP(float,__m512,x[i]-floorf(x[i])); }
#define _mm512_reduce_ps(t,imm) fb_frac(t)
FB __m512 _mm512_scalef_ps(__m512 p,__m512 t){ LD(float,x,t); int32_t e[16]; for(int i=0;i<16;i++){ float f=floorf(x[i]); f=f<-127.0f?-127.0f:f; f=f>127.0f?127.0f:f; e[i]=((int32_t)f+127)<<23; } __m512 m; memcpy(&m,e,64); return p*m; }
FB __m512 _mm512_getexp_ps(__m512 a){ LD(int32_t,u,a); MAP(float,__m512,(float)(((u[i]>>23)&255)-127)); }
FB __m512 fb_mant(__m512 a){ LD(int32_t,u,a); MAP(int32_t,__m512,(u[i]&0x7fffff)|0x3f800000); }
#define _mm512_getmant_ps(a,x,y) fb_mant(a)
#endif
