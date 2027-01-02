#include "rnd.hpp"
#include <random>
static std::mt19937_64 g(12345);
static double U(double a,double b){ return a+(b-a)*std::uniform_real_distribution<double>(0,1)(g); }
static A rnd(double cmin,double cmax,double r){ alignas(64) double t[8]; t[0]=U(cmin,cmax); for(int i=1;i<7;i++) t[i]=(g()%4==0)?0:U(-r,r); t[7]=(g()%3==0)?0:U(0,r); return A(_mm512_load_pd(t)); }
static void P(A a){ for(int i=0;i<8;i++) printf(" %a",a[i]); }
static void PI2(I a){ printf(" %a %a",a.lo,a.hi); }
int main(int argc,char**argv){
  int N=argc>1?atoi(argv[1]):3000;
  // effectiveness of directed rounding, constants visible to the optimiser and volatile ones
  volatile double v1=1.0,vt=std::ldexp(1.0,-80),v3=3.0,v01=0.1,v2=2.0;
  bool good = addu(1.0,std::ldexp(1.0,-80))>1.0 && addd(1.0,std::ldexp(1.0,-80))==1.0 && subd(1.0,std::ldexp(1.0,-80))<1.0
    && addu(v1,vt)>1.0 && addd(v1,vt)==1.0 && subd(v1,vt)<1.0
    && divu(1.0,3.0)>divd(1.0,3.0) && divu(v1,v3)==divu(1.0,3.0) && divd(v1,v3)==divd(1.0,3.0)
    && mulu(0.1,0.1)>muld(0.1,0.1) && mulu(v01,v01)==mulu(0.1,0.1) && muld(v01,v01)==muld(0.1,0.1)
    && sqrtu(2.0)>sqrtd(2.0) && sqrtu(v2)==sqrtu(2.0) && sqrtd(v2)==sqrtd(2.0)
    && -mulu(-0.1,0.1)==muld(0.1,0.1) && mulu(-v01,v01)==-muld(v01,v01);
  { A a(_mm512_set1_pd(0.1)); A s=a+a*A(3.0); (void)s; __m512d x=_mm512_set1_pd(1.0), y=_mm512_set1_pd(std::ldexp(1.0,-80));
    good=good && _mm512_cvtsd_f64(_mm512_add_round_pd(x,y,R_UP))>1.0 && _mm512_cvtsd_f64(_mm512_add_round_pd(x,y,R_DN))==1.0
      && _mm512_cvtsd_f64(_mm512_fmadd_round_pd(x,x,y,R_UP))>1.0 && _mm512_cvtsd_f64(_mm512_fmadd_round_pd(x,x,y,R_DN))==1.0 && HU(y+x*0+y)>=0; }
  printf("ROUND %d\n",good?1:0);
  double sc[4]={1e-3,0.05,0.3,1.0};
  for(int n=0;n<N;n++){ double r=sc[g()%4];
    A a=rnd(-3,3,r), b=rnd(-3,3,r); printf("add");P(a);P(b);P(a+b);puts(""); printf("sub");P(a);P(b);P(a-b);puts(""); printf("mul");P(a);P(b);P(a*b);puts(""); printf("mul");P(a);P(a);P(a*a);puts("");
    double k=U(-5,5); printf("mul");P(a);P(A(k));P(a*k);puts(""); printf("add");P(a);P(A(k));P(a+k);puts("");
    A p=rnd(0.2,4,r*0.1); printf("inv");P(p);P(A(0.0));P(inv(p));puts(""); printf("sqrt");P(p);P(A(0.0));P(sqrt(p));puts("");
    int m=1+g()%5; printf("powm%d",m);P(p);P(A(0.0));P(powmh(p,m));puts("");
    A th=rnd(-7,7,r*0.3),s,c; sincos(th,s,c); printf("sin");P(th);P(A(0.0));P(s);puts(""); printf("cos");P(th);P(A(0.0));P(c);puts("");
    I x(U(-3,3)),y(U(-3,3)); x.hi+=U(0,r); y.hi+=U(0,r); double xx=U(-99,99); I s0,c0; sincosI(xx,s0,c0);
    printf("Iadd");PI2(x);PI2(y);PI2(x+y);puts(""); printf("Isub");PI2(x);PI2(y);PI2(x-y);puts(""); printf("Imul");PI2(x);PI2(y);PI2(x*y);puts("");
    printf("Idiv");PI2(x);PI2(I(4)+y);PI2(x/(I(4)+y));puts(""); printf("Isqr");PI2(x);PI2(y);PI2(sqr(x));puts(""); printf("Isqrt");PI2(I(4)+x);PI2(y);PI2(sqrt(I(4)+x));puts("");
    printf("Isin");PI2(I(xx));PI2(y);PI2(s0);puts(""); printf("Icos");PI2(I(xx));PI2(y);PI2(c0);puts("");
    printf("Irange");for(int i=0;i<8;i++) printf(" %a",a[i]);PI2(range(a));puts("");
    printf("AfromI");PI2(x);P(fromI(x));puts("");
  }
  printf("PI %a %a %a %a\n",PI_I().lo,PI_I().hi,HPI_I().lo,HPI_I().hi);
}
