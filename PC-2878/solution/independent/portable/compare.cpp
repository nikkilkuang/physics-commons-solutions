// Compares the operations of portable/immintrin.h with the AVX-512 instructions that they replace (needs a processor with AVX-512; see compare.sh).
// The file is compiled three times: PART=1 with the compiler's <immintrin.h>, PART=2 with the one in this folder, PART=0 the main program.
#if PART
#include <immintrin.h>
#include <cstring>
#if PART==1
#define RUN run_hardware
#else
#define RUN run_portable
#endif
#define U (_MM_FROUND_TO_POS_INF|_MM_FROUND_NO_EXC)
#define D (_MM_FROUND_TO_NEG_INF|_MM_FROUND_NO_EXC)
#define SD(f,x,y) for(int i=0;i<8;i++) o[i]=_mm_cvtsd_f64(f(_mm_set_sd(x),_mm_set_sd(y),R)); break
// operation op on 8 triples (a,b,c); even op: rounded up, odd: down; from 16 on: operations without rounding, with mask k
void RUN(int op,const double*a,const double*b,const double*c,int k,double*o){ __m512d A=_mm512_load_pd(a),B=_mm512_load_pd(b),C=_mm512_load_pd(c),r=A; __mmask8 m=(__mmask8)k;
  switch(op){
#define R U
    case 0: SD(_mm_add_round_sd,a[i],b[i]); case 2: SD(_mm_sub_round_sd,a[i],b[i]); case 4: SD(_mm_mul_round_sd,a[i],b[i]); case 6: SD(_mm_div_round_sd,a[i],b[i]); case 8: SD(_mm_sqrt_round_sd,b[i],a[i]);
    case 10: r=_mm512_add_round_pd(A,B,R); break; case 12: r=_mm512_mul_round_pd(A,B,R); break; case 14: r=_mm512_fmadd_round_pd(A,B,C,R); break;
#undef R
#define R D
    case 1: SD(_mm_add_round_sd,a[i],b[i]); case 3: SD(_mm_sub_round_sd,a[i],b[i]); case 5: SD(_mm_mul_round_sd,a[i],b[i]); case 7: SD(_mm_div_round_sd,a[i],b[i]); case 9: SD(_mm_sqrt_round_sd,b[i],a[i]);
    case 11: r=_mm512_add_round_pd(A,B,R); break; case 13: r=_mm512_mul_round_pd(A,B,R); break; case 15: r=_mm512_fmadd_round_pd(A,B,C,R); break;
#undef R
    case 16: r=_mm512_shuffle_f64x2(A,B,0x4E); break; case 17: r=_mm512_shuffle_f64x2(A,B,0xB1); break; case 18: r=_mm512_permute_pd(A,0x55); break;
    case 19: r=_mm512_mask_broadcastsd_pd(A,m,_mm_set_sd(b[0])); break; case 20: r=_mm512_maskz_broadcastsd_pd(m,_mm_set_sd(b[0])); break; case 21: r=_mm512_mask_mov_pd(A,m,B); break;
    case 22: r=_mm512_maskz_mov_pd(m,A); break; case 23: r=_mm512_abs_pd(A); break; case 24: r=_mm512_mask_abs_pd(A,m,B); break; case 25: r=_mm512_broadcastsd_pd(_mm512_castpd512_pd128(A)); break;
    case 26: r=_mm512_mask_sub_pd(A,m,B,C); break; case 27: r=_mm512_mask_sub_round_pd(A,m,B,C,U); break; case 28: r=_mm512_maskz_mul_round_pd(m,A,B,U); break; case 29: r=_mm512_maskz_mul_round_pd(m,A,B,D); break;
    case 30: r=_mm512_add_round_pd(_mm512_set1_pd(_mm512_cvtsd_f64(A)),_mm512_setzero_pd(),U); break; }
  if(op>9) _mm512_store_pd(o,r); }
#else
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <atomic>
#include <thread>
#include <vector>
void run_hardware(int,const double*,const double*,const double*,int,double*); void run_portable(int,const double*,const double*,const double*,int,double*);
static const char*NAME[31]={"add_sd up","add_sd down","sub_sd up","sub_sd down","mul_sd up","mul_sd down","div_sd up","div_sd down","sqrt_sd up","sqrt_sd down","add_pd up","add_pd down","mul_pd up","mul_pd down","fmadd_pd up","fmadd_pd down",
  "shuffle 4E","shuffle B1","permute 55","mask_broadcastsd","maskz_broadcastsd","mask_mov","maskz_mov","abs","mask_abs","broadcastsd","mask_sub","mask_sub_round up","maskz_mul up","maskz_mul down","set1(a)+0 up"};
typedef std::mt19937_64 G;
static double bits(uint64_t x){ double d; memcpy(&d,&x,8); return d; }
static double num(G&g,int e){ return bits((g()&0x800FFFFFFFFFFFFFull)|((uint64_t)(1023+(int)(g()%(2*e+1))-e)<<52)); }      // random sign and digits, exponent -e..e
static double few(G&g,int e){ return std::ldexp((double)((int64_t)(g()%4097)-2048),(int)(g()%(2*e+1))-e); }                 // at most 12 binary digits: exact results and ties
static double step(G&g,double x){ int n=(int)(g()%5)-2; for(;n>0;n--) x=std::nextafter(x,INFINITY); for(;n<0;n++) x=std::nextafter(x,-INFINITY); return x; }
struct Cnt{ long n=0,wide=0,wrong=0,odd=0; };
int main(int ac,char**av){ long N=ac>1?atol(av[1]):1000000; int nt=ac>2?atoi(av[2]):4; std::vector<std::vector<Cnt>> T(nt,std::vector<Cnt>(31)); std::vector<std::thread> th;
  for(int t=0;t<nt;t++) th.emplace_back([&,t]{ G g(1000+t); alignas(64) double a[8],b[8],c[8],x[8],y[8];
    for(long n=0;n<N/8/nt;n++){ int kind=(int)(g()%8);
      for(int i=0;i<8;i++){ switch(kind){
        case 0: a[i]=num(g,3); b[i]=num(g,3); c[i]=num(g,6); break;                                  // similar size
        case 1: a[i]=num(g,60); b[i]=num(g,60); c[i]=num(g,120); break;                              // very different size
        case 2: a[i]=num(g,20); b[i]=step(g,-a[i]); c[i]=step(g,a[i]*a[i]); break;                   // sums and a*b+c nearly 0
        case 3: a[i]=num(g,20); b[i]=num(g,20); c[i]=step(g,-a[i]*b[i]); break;                      // a*b+c nearly 0
        case 4: a[i]=few(g,8); b[i]=few(g,8); c[i]=few(g,60); break;                                 // exact results, zeros, ties
        case 5: a[i]=few(g,2)+std::ldexp(1.0,40); b[i]=few(g,60); c[i]=few(g,60); break;             // ties
        case 6: a[i]=num(g,2); b[i]=num(g,2); c[i]=std::ldexp(std::rint(num(g,2)*8),(int)(g()%8)-60)*(1+(double)(g()%3)); break;
        default: a[i]=bits(g()); b[i]=bits(g()); c[i]=bits(g()); if(g()%8==0) a[i]=(double[]){0,-0.0,INFINITY,-INFINITY,NAN,1e-320,-1e-310,1e308}[g()%8]; } }  // any bit pattern
      if(kind==4&&g()%2) for(int i=0;i<8;i++) a[i]=a[i]*a[i];                                        // exact square roots
      int k=(int)(g()%256);
      for(int op=0;op<31;op++){ run_hardware(op,a,b,c,k,x); run_portable(op,a,b,c,k,y);
        for(int i=0;i<8;i++){ Cnt&r=T[t][op]; r.n++; if(x[i]==y[i]||(x[i]!=x[i]&&y[i]!=y[i])) continue;
          bool up=op<16?op%2==0:op!=29; bool wider=up?(y[i]==std::nextafter(x[i],INFINITY)):(y[i]==std::nextafter(x[i],-INFINITY));
          if(op>15&&op<27) wider=false; if(wider) r.wide++; else r.wrong++; if(kind!=7) r.odd++;
          if(!wider||kind!=7){ static std::atomic<int> shown(0); if(shown++<20) printf("%s kind %d: a=%a b=%a c=%a hardware %a portable %a\n",NAME[op],kind,a[i],b[i],c[i],x[i],y[i]); } } } } });
  for(auto&q:th) q.join(); long bad=0; printf("%-18s %14s %22s %14s %10s\n","operation","results","one step wider (*)","(*) not kind 7","wrong");
  for(int op=0;op<31;op++){ Cnt s; for(int t=0;t<nt;t++){ s.n+=T[t][op].n; s.wide+=T[t][op].wide; s.wrong+=T[t][op].wrong; s.odd+=T[t][op].odd; } printf("%-18s %14ld %22ld %14ld %10ld\n",NAME[op],s.n,s.wide,s.odd,s.wrong); bad+=s.wrong+s.odd; }
  puts("(*) operands, results or (for a*b+c) products a*b outside [2^-900,2^1000], where the portable version takes the next double without looking at the sign (kind 7: arbitrary bit patterns)");
  puts(bad?"DIFFERENCES FOUND":"OK: equal results, or one step wider where this is announced"); return bad!=0; }
#endif
