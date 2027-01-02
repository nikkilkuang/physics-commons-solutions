// input lines: kap p s b1 b2 t chi r : b_B(s)=b1+i b2 prescribed at this s (b_B' from the differential equation); boxes of half width r in kap,p,s,t,chi
// output: centre and error radius of FW GW FG GG X1 M , for direct difference quotients and for the derivative method; b_B'
#include "inner.hpp"
int main(){ double K,p,s,b1,b2,t,chi,r; static Orbit o; while(scanf("%lf %lf %lf %lf %lf %lf %lf %lf",&K,&p,&s,&b1,&b2,&t,&chi,&r)==8){
  o.q=makeparK<A>(var(1,K-r,K+r),var(2,p-r,p+r),0.5); o.qm=makeparK<double>(K,p,0.5); o.nu=2.0*inv(1.0+8.0*o.q.P); SC k; A S2; sincos(2.0*sA(s-r,s+r),S2,k.C); k.S=-S2; k.b1=A(b1);k.b2=A(b2);
  A w2=o.q.P2*(sqr(k.b1)+sqr(k.b2)); A rho=solverho(o.q,o.qm,o.q.P*k.b2,w2,k.C,k.S),l; Tide<A> td; Phi<A>(o.q,rho,o.q.P*k.b2,w2,k.C,k.S,td,l); A g1,g2; gfun<A>(o.q,k.b1,k.b2,rho,l,td,o.nu,g1,g2);
  k.d1=o.q.P*g1-o.nu*k.b2; k.d2=o.q.P*g2+o.nu*k.b1; fillSC(o,k); 
  for(int m=0;m<2;m++){ DQMODE=m; InV v; evalIn(o,k,var(4,t-r,t+r),var(5,chi-r,chi+r),v); if(v.kind<=1){ printf("kind %d ",v.kind); continue; } if(v.kind==2) v.FW=v.GW=v.X1=v.M=A(QNAN);
    A L[6]={v.FW,v.GW,v.FG,v.GG,v.X1,v.M}; for(A&x:L) printf("%.17g %.17g ",x.c(),rad(x)); }
  printf("%.15g %.15g %.15g\n",k.d1.c(),k.d2.c(),rho.c()); } }
