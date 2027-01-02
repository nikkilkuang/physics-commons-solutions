// output for test_funs.py: minimax linearisations, functions of D, Q2low, critR, cube root
#include "outer.hpp"
#include "orbit.hpp"
#include <random>
static std::mt19937_64 g(99); static double U(double a,double b){ return a+(b-a)*std::uniform_real_distribution<double>(0,1)(g); }
static void P(A a){ for(int i=0;i<8;i++) printf(" %a",a[i]); }
int main(){ for(int n=0;n<1500;n++){ alignas(64) double t[8]; double r=(double[]){1e-9,1e-3,0.05,0.3}[g()%4]; t[0]=U(0.05,3); for(int i=1;i<7;i++) t[i]=(g()%3==0)?0:U(-r,r); t[7]=(g()%3==0)?0:U(0,r*0.2); A x(_mm512_load_pd(t)); I R=range(x);
    double known=(g()%3==0)?U(1e-3,t[0]):0; int m=1+g()%5; printf("pow %d %a",m,known);P(x);P(powmc(x,m,known));puts(""); printf("sq 0 0x0p+0");P(x);P(sqrtc(x));puts(""); t[0]=U(-.2,.5); x=A(_mm512_load_pd(t)); printf("sq 0 0x0p+0");P(x);P(sqrtc(x));puts(""); t[0]=U(0.4,3); for(int i=1;i<8;i++) t[i]*=.1; x=A(_mm512_load_pd(t)); printf("cb 0 0x0p+0");P(x);P(cbrt(x));puts("");
    double w=(double[]){0,1e-4,0.01,0.03}[g()%4], D0=(g()%10==0)?0:U(0,1-w), D1=std::min(1.0,D0+w); DP d=mkDP(D0,D1); printf("D %a %a",D0,D1);P(d.D);P(d.g);P(d.c);P(d.RL);P(d.sRL);P(d.kap);P(d.GL);puts("");
    double k0=(g()%10==0)?0:U(0,.98),k1=std::min(1.0,k0+w*.6); I RL;double GL; bool ok=critR(I(k0,k1),RL,GL); printf("K %a %a %d %a %a %a\n",k0,k1,ok,RL.lo,RL.hi,GL);
    double r0=U(.31,1),r1=std::min(1.0,r0+w),c0=U(-1,1-w),c1=std::min(1.0,c0+w); double Dl=U(0,1-r1); DP e=mkDP(Dl,std::min(1.0,Dl+w)); printf("Q %a %a %a %a %a %a %a\n",r0,r1,c0,c1,e.D0,e.D1,Q2low(I(c0,c1),I(r0,r1),e.cI.hi,e.gI.hi));
    double q=U(0,1.9); printf("exp %a %a\n",q,expu(q)); } }
