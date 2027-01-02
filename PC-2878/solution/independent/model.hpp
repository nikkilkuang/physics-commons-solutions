// The functions of the problem, re-derived from the Hamiltonian (1.1); T = double, A (affine form), or Du<T> (forward derivatives)
#pragma once
#include "rnd.hpp"

// cube root ------------------------------------------------------------------
static inline I cbrtI(I a){ if(!(a.lo>0)) return I(QNAN,QNAN); double l=std::cbrt(a.lo),h=std::cbrt(a.hi);
  for(int i=0;i<60&&mulu(mulu(l,l),l)>a.lo;i++) l=std::nextafter(l,-DINF);
  for(int i=0;i<60&&muld(muld(h,h),h)<a.hi;i++) h=std::nextafter(h,DINF);
  if(!(mulu(mulu(l,l),l)<=a.lo&&muld(muld(h,h),h)>=a.hi)) return I(QNAN,QNAN); return I(l,h); }
static inline A cbrt(A x){ I R=range(x); if(!(R.lo>0)) return Abad(); I c(x.c()); I s=cbrtI(c), S=cbrtI(R);
  return taylor1(x,s,inv(I(3)*sqr(s)),-(I(2)*inv(I(9)*sqr(S)*R))); }

// forward derivatives in two directions ---------------------------------------
template<class T> struct Du{ T v,d1,d2; Du(){} Du(double c):v(c),d1(0.0),d2(0.0){} Du(T a):v(a),d1(0.0),d2(0.0){} Du(T a,T b,T c):v(a),d1(b),d2(c){} };
template<> struct Du<double>{ double v,d1,d2; Du(){} Du(double c):v(c),d1(0),d2(0){} Du(double a,double b,double c):v(a),d1(b),d2(c){} };
template<class T> Du<T> operator+(Du<T> a,Du<T> b){return Du<T>(a.v+b.v,a.d1+b.d1,a.d2+b.d2);}
template<class T> Du<T> operator-(Du<T> a,Du<T> b){return Du<T>(a.v-b.v,a.d1-b.d1,a.d2-b.d2);}
template<class T> Du<T> operator-(Du<T> a){return Du<T>(-a.v,-a.d1,-a.d2);}
template<class T> Du<T> operator*(Du<T> a,Du<T> b){return Du<T>(a.v*b.v,a.v*b.d1+b.v*a.d1,a.v*b.d2+b.v*a.d2);}
template<class T> Du<T> operator+(Du<T> a,double b){return Du<T>(a.v+b,a.d1,a.d2);}
template<class T> Du<T> operator+(double b,Du<T> a){return a+b;}
template<class T> Du<T> operator-(Du<T> a,double b){return a+(-b);}
template<class T> Du<T> operator-(double b,Du<T> a){return Du<T>(b-a.v,-a.d1,-a.d2);}
template<class T> Du<T> operator*(Du<T> a,double b){return Du<T>(a.v*b,a.d1*b,a.d2*b);}
template<class T> Du<T> operator*(double b,Du<T> a){return a*b;}
template<class T> Du<T> sqr(Du<T> a){ T t=2.0*a.v; return Du<T>(sqr(a.v),t*a.d1,t*a.d2);}
template<class T> Du<T> inv(Du<T> a){ T i=inv(a.v), t=-sqr(i); return Du<T>(i,t*a.d1,t*a.d2);}
template<class T> Du<T> sqrt(Du<T> a){ using std::sqrt; T s=sqrt(a.v), t=0.5*inv(s); return Du<T>(s,t*a.d1,t*a.d2);}
template<class T> Du<T> powmh(Du<T> a,int n){ T s=powmh(a.v,n), t=(-0.5*n)*powmh(a.v,n+2); return Du<T>(s,t*a.d1,t*a.d2);}

// parameters -------------------------------------------------------------------
template<class T> struct Par{ T D,p,p2,P,P2,g,c,RL,kap,GL,kp2,del,omd,gam4; };
template<class T> Par<T> makepar(T D,T p){ using std::sqrt; using std::cbrt; Par<T> q; q.D=D;q.p=p; q.p2=sqr(p); q.P=q.p2*p; q.P2=sqr(q.P);
  T D2=sqr(D), D3=D2*D; T iN=inv(1.0-2.0*D+D2+2.0*D3-sqr(D2));
  q.g=(3.0-3.0*D+D2)*iN; q.c=D3*q.g;
  T iRL=cbrt((1.0+D+D2)*iN); q.RL=inv(iRL); q.kap=(1.0-D)*iRL;          // 1/R_L^3=(1+D+D^2)/N, kappa=(1-D)/R_L
  q.GL=2.0*iRL+sqr(q.RL)*(1.0+2.0*(D2*q.g));                               // 2(1/R_L+R_L^2/2+c R_L^2/(1-d1)), c/D=D^2 g
  q.kp2=q.kap*q.p2;                                                      // r=kappa R=kp2*rho
  q.del=24.0*q.P2; q.omd=1.0-q.del; q.gam4=1.0-16.0*q.P-4.0*(q.p2*q.GL); // 4p^2(Gamma-Gamma_L)
  return q; }

// the same with kappa=mu^{1/3} as parameter (used for the orbit and the inner region): c=1-kappa^3.  RL: any lower bound of R_L on the box.
template<class T> Par<T> makeparK(T kap,T p,double RLlow){ Par<T> q; q.D=T(QNAN);q.g=T(QNAN);q.GL=T(QNAN);q.gam4=T(QNAN); q.kap=kap;q.p=p;q.p2=sqr(p);q.P=q.p2*p;q.P2=sqr(q.P);
  q.c=1.0-sqr(kap)*kap; q.RL=T(RLlow); q.kp2=kap*q.p2; q.del=24.0*q.P2; q.omd=1.0-q.del; return q; }
// critical point of b(R)=1/R+R^2/2+cR^2/(1-kappa R), c=1-kappa^3, for all kappa in K: bracket R_L by the sign of b' (b is strictly convex),
// lower bound of Gamma_L=2 b(R_L)
static inline I bprime(I R,I K){ I c=I(1)-K*K*K, m=I(1)-K*R; return R-inv(sqr(R))+c*((I(2)-K*R)*R)/sqr(m); }
static inline bool critR(I K,I&RL,double&GLlow){ double km=0.5*(K.lo+K.hi),lo=0.3,hi=std::min(1.2,0.999999/std::max(1e-9,K.hi));
  auto bp=[&](double R){ double c=1-km*km*km,m=1-km*R; return R-1/(R*R)+c*(2-km*R)*R/(m*m); };
  for(int i=0;i<80;i++){ double m=0.5*(lo+hi); if(!(1-km*m>0)||bp(m)>0) hi=m; else lo=m; } double r=0.5*(lo+hi),d=1e-12,a=-1,b=-1;
  for(int i=0;i<60;i++,d*=1.6){ if(a<0&&r-d>0&&bprime(I(r-d),K).hi<0) a=r-d; if(b<0&&K.hi*(r+d)<1&&bprime(I(r+d),K).lo>0) b=r+d; if(a>0&&b>0) break; }
  if(!(a>0)) return false; if(!(b>0)) b=1.0; /* R_L<=1 always, by (1.4) */ if(!(a<b)) return false; RL=I(a,b);
  GLlow=DINF; int n=64; for(int i=0;i<n;i++){ I R(a+(b-a)*i/n,i==n-1?b:a+(b-a)*(i+1)/n); R.lo=std::nextafter(R.lo,0.0);R.hi=std::nextafter(R.hi,2.0); I c=I(1)-K*K*K; c.lo=std::max(0.0,c.lo); I m=I(1)-K*R; double tid=0; if(m.lo>0) tid=muld(c.lo,muld(R.lo,R.lo)); 
    I v=inv(R)+I(0.5)*sqr(R); double gl=2*addd(v.lo,(m.lo>0)?divd(tid,std::min(1.0,m.hi)):0.0); if(!(gl>0&&gl<1e3)) return false; GLlow=std::min(GLlow,gl); } return GLlow<1e3; }

// tide: a=c h/R^2, b=c h_R/R, e=c h_phi/R^2, Q=c (R d_R)^2 h/R^2, E2=c R h_{R phi}/R^2 ------------------------------
template<class T> struct Tide{ T a,b,e,Q,E2; };
template<class T> Tide<T> tide(const T&c,const T&r,const T&C,const T&S,bool second){ using std::sqrt; Tide<T> t;
  T rC=r*C, r2=sqr(r); T Del=1.0+2.0*rC+r2;                    // |1+q|^2
  T s1=sqrt(Del), i1=powmh(Del,1), i3=powmh(Del,3);
  T C2=sqr(C), m=1.0-rC;
  // (1-rC)-Delta^{-1/2} = r^2 (1-3C^2-2rC(1-C^2)+r^2C^2)/( sqrt(Delta)(1+(1-rC)sqrt(Delta)) )
  t.a=c*((1.0-3.0*C2-2.0*(rC*(1.0-C2))+sqr(rC))*i1*inv(1.0+m*s1));
  T Pi=(2.0*C+r)*((Del+s1+1.0)*inv(1.0+s1)*i3);                 // (1-Delta^{-3/2})/r
  T CP=C*Pi;
  t.b=c*(i3-CP); t.e=c*(S*Pi);
  if(second){ T i5=powmh(Del,5);
    t.Q=c*(3.0*(sqr(S)*i5)-i3-CP); t.E2=c*(S*(Pi+3.0*((C+r)*i5))); }
  return t; }

// left side minus right side of the level equation (5.4)=(3.1): rho(1-u2+l|u|^2/2+4P^2rho^2 l a)-4, u=\hat u
template<class T> T Phi(const Par<T>&q,const T&rho,const T&u2,const T&w2,const T&C,const T&S,Tide<T>&td,T&l){
  l=inv(1.0+2.0*(rho*q.P)); td=tide<T>(q.c,q.kp2*rho,C,S,false);
  return rho*(1.0-u2+0.5*(l*w2)+4.0*(q.P2*(sqr(rho)*(l*td.a))))-4.0; }
template<class T> T PhiR(const Par<T>&q,const T&rho,const T&u2,const T&w2,const Tide<T>&td,const T&l){
  return 1.0-u2+0.5*(sqr(l)*w2)+4.0*(q.P2*(sqr(rho)*(l*(td.a+td.b-2.0*(rho*q.P*l*td.a))))); }

static inline double solverho(const Par<double>&q,double u2,double w2,double C,double S,Tide<double>&td,double&l){
  double rho=4/(1-u2+0.5*w2); for(int i=0;i<60;i++){ double f=Phi<double>(q,rho,u2,w2,C,S,td,l); double L=PhiR<double>(q,rho,u2,w2,td,l); double d=f/L; rho-=d; if(std::fabs(d)<1e-15*rho) break; }
  Phi<double>(q,rho,u2,w2,C,S,td,l); return rho; }

static inline double mid(double x){return x;} static inline double mid(A x){return x.c();}
template<class T> Par<double> midpar(const Par<T>&q){ return makepar<double>(mid(q.D),mid(q.p)); }

// rigorous enclosure of the unique solution rho in (0,R_L/p^2) (Lemma 1(b)) of the level equation, for all points of the box.
// qm: parameters at the centre (floating point).  Abad() if the verification fails.
static inline A solverho(const Par<A>&q,const Par<double>&qm,const A&u2,const A&w2,const A&C,const A&S){
  Tide<double> t0; double l0; double Cm=C.c(),Sm=S.c(),nn=1/std::sqrt(Cm*Cm+Sm*Sm); double r0=solverho(qm,u2.c(),w2.c(),Cm*nn,Sm*nn,t0,l0);
  if(!(r0>0&&r0<100)) return Abad(); double L0=PhiR<double>(qm,r0,u2.c(),w2.c(),t0,l0); if(!(L0>0)) return Abad(); double iL=1/L0;
  Tide<A> t; A l; A f=Phi<A>(q,A(r0),u2,w2,C,S,t,l);
  A rt=(f*(-iL))+r0; rt=seterr(rt.v,0.0);                         // candidate: any affine function without error term
  A f1=Phi<A>(q,rt,u2,w2,C,S,t,l); double M=mag(range(f1)); double eta=1.25*M*iL+1e-14; if(!(eta<1)) return Abad();
  A rj=adderr(rt,eta); A lj=inv(1.0+2.0*(rj*q.P)); Tide<A> tj=tide<A>(q.c,q.kp2*rj,C,S,false);
  I L=range(PhiR<A>(q,rj,u2,w2,tj,lj)); if(!(L.lo>0)) return Abad();
  if(!(divu(M,L.lo)<=eta)) return Abad();                          // |rho*-rt| <= M/L.lo <= eta : zero exists in the tube
  if(!(lower(rj)>0) || !(lower(q.RL-q.p2*rj)>0)) return Abad();    // and lies in (0,R_L/p^2), hence is the point of the level
  I d=I(iL)-inv(L); return adderr(rt-f1*iL,mulu(M,mag(d))); }

// scaled forms.  Fh=F/(8p^2), Gh=(4/k)G.  com,gcom,J:  Fh=com-J/32, Gh=gcom+P J
template<class T> void commons(const Par<T>&q,const T&rho,const T&l,const T&w2,const Tide<T>&t,T&E,T&com,T&gcom){
  T r2=sqr(rho), r3=r2*rho, la=l*t.a; E=rho*(l*w2); T rE=rho*E, Prho=q.P*rho; T ab=2.0*t.a+t.b;
  com=0.5-0.75*q.P-1.5*(q.P*Prho)-rE*((1.0/128)*q.omd-0.25*q.P)
     +(q.P*r3)*((1.0/32)*(q.omd*t.b)-0.5*(q.P*ab)-((1.0/16)*q.omd-2.0*q.P)*(Prho*la));
  gcom=1.0+2.0*Prho-16.0*q.P-8.0*(q.P2*rE)-16.0*(q.P*q.P2*r3)*(4.0*(Prho*la)-ab); }
