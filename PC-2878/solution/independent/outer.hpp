// (O): F_W>0, G_W>0 for |u|>=0.3k.  Noise symbols: 1 D, 2 p, 3 x (or xi), 4 phi, 5 psi, 6 position in [R,R_L].
#pragma once
#include "model.hpp"
#include <vector>
// ---- one-variable functions of D by interval 2-jets: value and slope at the centre, second derivative on the whole D-interval
struct J2{ I v,d,h; J2(){} J2(double c):v(c),d(0),h(0){} J2(I a,I b,I c):v(a),d(b),h(c){} };
static inline J2 operator+(J2 a,J2 b){return J2(a.v+b.v,a.d+b.d,a.h+b.h);} static inline J2 operator-(J2 a,J2 b){return J2(a.v-b.v,a.d-b.d,a.h-b.h);}
static inline J2 operator*(J2 a,J2 b){return J2(a.v*b.v,a.v*b.d+a.d*b.v,a.v*b.h+I(2)*(a.d*b.d)+a.h*b.v);}
static inline J2 inv(J2 a){ I i=inv(a.v),i2=i*i; return J2(i,-(i2*a.d),I(2)*(i2*i)*sqr(a.d)-i2*a.h); }
static inline J2 cbrt(J2 a){ I s=cbrtI(a.v); I f1=inv(I(3)*sqr(s)), f2=-(I(2)*inv(I(9)*sqr(s)*a.v)); return J2(s,f1*a.d,f1*a.h+f2*sqr(a.d)); }
static inline J2 sqrt(J2 a){ I s=sqrt(a.v); I f1=inv(I(2)*s), f2=-inv(I(4)*s*a.v); return J2(s,f1*a.d,f1*a.h+f2*sqr(a.d)); }
struct DF{ J2 g,c,RL,sRL,kap,GL; };
static inline DF dfun(J2 D){ DF f; J2 o(1.0),t(2.0),D2=D*D,D3=D2*D; J2 iN=inv(o-t*D+D2+t*D3-D2*D2); f.g=(J2(3.0)-J2(3.0)*D+D2)*iN; f.c=D3*f.g; J2 iR=cbrt((o+D+D2)*iN); f.RL=inv(iR); f.sRL=sqrt(f.RL); f.kap=(o-D)*iR; f.GL=t*iR+f.RL*f.RL*(o+t*(D2*f.g)); return f; }
struct DP{ A D,g,c,RL,sRL,kap,GL; double D0,D1; I gI,cI,RLI,kapI; };         // functions of D on [D0,D1]
static inline DP mkDP(double D0,double D1){ DP r; r.D0=D0;r.D1=D1; r.D=var(1,D0,D1); double m=r.D.c(); DF p=dfun(J2(I(m),I(1),I(0))), w=dfun(J2(I(D0,D1),I(1),I(0)));
  #define F1(n) r.n=taylor1(r.D,p.n.v,p.n.d,w.n.h);
  F1(g) F1(c) F1(RL) F1(sRL) F1(kap) F1(GL)
  #undef F1
  r.gI=range(r.g);r.cI=range(r.c);r.RLI=range(r.RL);r.kapI=range(r.kap); r.cI.lo=std::max(0.0,r.cI.lo); r.kapI.lo=std::max(0.0,r.kapI.lo); return r; }

// ---- minimax type linearisation f(x) in al*x+[m,M] of x^(-n/2), n>=1, and sqrt on [lo,hi]; valid for points with lo<=x<=hi
static inline A lin(A x,double al,double m,double M){ if(!(m<=M)) return Abad(); A r=x*al; double c=0.5*(m+M),e=std::max(subu(M,c),subu(c,m)); r=r+c; return adderr(r,e); }
static inline A powmc(A x,int n,double known){ I R=range(x); double lo=std::max(R.lo,known),hi=R.hi; if(!(lo>0&&hi<1e300)) return Abad(); if(!(hi>lo*(1+1e-6))) return (R.lo>0)?powmh(x,n):Abad();
  I fl=powi(inv(sqrt(I(lo))),n), fh=powi(inv(sqrt(I(hi))),n); double al=(0.5*(fh.lo+fh.hi)-0.5*(fl.lo+fl.hi))/(hi-lo); // chord slope (approximate, any value is admissible)
  double M=std::max(subu(fl.hi,muld(al,lo)),subu(fh.hi,muld(al,hi)));                                    // convex: maximum of f-al x at the ends
  double y0=std::pow(-al*2.0/n,-2.0/(n+2)); if(!(y0>=lo&&y0<=hi)) y0=0.5*(lo+hi); I s0=inv(sqrt(I(y0))); I f0=powi(s0,n), d0=-(I(0.5*n)*powi(s0,n+2)); // f>=f0+d0(x-y0)
  I mm=f0-d0*I(y0)+(d0-I(al))*I(lo,hi); return lin(x,al,mm.lo,M); }
static inline A sqrtc(A x){ I R=range(x); double lo=std::max(R.lo,0.0),hi=R.hi; if(!(hi>=0&&hi<1e300)) return Abad(); if(hi==0) return A(0.0); if(lo>0&&!(hi>lo*(1+1e-6))) return sqrt(x);
  double a=sqrtd(lo),b=sqrtu(hi); double al=1/(a+b); double M=divu(1.0,4*al), m=std::min(subd(a,mulu(al,mulu(a,a))),subd(b,mulu(al,mulu(b,b)))); return lin(x,al,m,M); } // s-al s^2 concave, global maximum 1/(4 al)

struct OutC{ int kind; /*0 undecidable, 1 no admissible point, 2 ok*/ bool neck; DP d; A p,P,P2,k,om,beta,omd,x,x2,R,sR,l,il,C,S,a,b,e,hr,Y2,Y,F0,F1,G0,G1,xU,x5; double Yhi,x0;
  // neck
  A kb,y,y2,q,che; double th,yhi,qlo; };
static inline A pick(A aff,double bd){ double e=errof(aff); if(!(e<=bd)) return fromI(I(-bd,bd)); return aff; }   // both are enclosures
// lower bound of Q2=c(R d_R)^2 T/R^2 (T=-h), valid at all points with 1-r>=D:  Q2=cC/r+c Delta^{-3/2}(1-C/r-3S^2/Delta), c Delta^{-3/2}<=g tau^{3/2}, S^2/Delta<=(1-tau)/r, tau=(1-r)^2/Delta
static inline double Q2low(I C,I r,double chi,double ghi){ if(!(r.lo>0&&r.lo<=r.hi)) return -DINF; I ir=inv(r); I Cr=C*ir; double L=muld(chi,std::min(0.0,Cr.lo)); I w=I(1)-Cr-I(3)*ir; if(w.lo>=0) return L; // m=3/r: bracket>=w+m tau
  // for every r: min_{tau>0} tau^{3/2}(w+m tau)=0.4 w tau*^{3/2}, tau*=-0.6 w/m
  double ts=divu(mulu(0.6000000000000001,-w.lo),muld(3,ir.lo)); double t32=mulu(ts,sqrtu(ts)); return addd(L,-mulu(ghi,mulu(mulu(0.4000000000000001,-w.lo),t32))); }
// mode 1: x is the third variable; mode 2: xi, x=xi sqrt(R_L)/p, R=xi^2 R_L
static inline void mkOut(const DP&d,double p0,double p1,int mode,double x0,double x1,double f0,double f1,OutC&o){ o.kind=0; o.neck=false; o.d=d; o.p=var(2,p0,p1); A p2=sqr(o.p); o.P=p2*o.p; o.P2=sqr(o.P); A del=24.0*o.P2; o.omd=1.0-del;
  A X=var(3,x0,x1); if(mode==1){ o.x=X; o.sR=o.p*X; o.x0=x0; } else { A ip=inv(o.p); o.k=ip; o.sR=X*d.sRL; o.x=o.sR*ip; o.x0=std::max(0.0,lower(o.x)); } o.R=sqr(o.sR); o.x2=sqr(o.x);
  I RI=range(o.R); RI.lo=std::max(0.0,RI.lo); if(RI.lo>=d.RLI.hi){ o.kind=1; return; } if(mode==1&&lower(o.R-d.RL)>=0){ o.kind=1; return; }
  A gam=1.0-16.0*o.P-4.0*(p2*d.GL); if(upper(gam)<=0){ o.kind=1; return; }      // Gamma<=Gamma_L in the whole box
  A ph=var(4,f0,f1); sincos(ph,o.S,o.C); A r=d.kap*o.R; I rI=range(r); rI.lo=std::max(0.0,rI.lo); double m1=std::max(d.D0,subd(1.0,rI.hi)); // 1-r>D on L
  // a-priori bounds |a|<=c/(1-r), |b|,|e|<=c(1/(1-r)+1/(1-r)^2), 1-r>=D, c=D^3 g
  double ba,bb; { double c1=d.cI.hi,g1=d.gI.hi; double u1=std::min(mulu(g1,mulu(d.D1,d.D1)),m1>0?divu(c1,m1):DINF), u2=std::min(mulu(g1,d.D1),m1>0?divu(c1,muld(m1,m1)):DINF); ba=u1; bb=addu(u1,u2); }
  A rC=r*o.C,Del=1.0+2.0*rC+sqr(r); double kn=muld(m1,m1); A s1=sqrtc(Del); A i1=powmc(Del,1,kn),i3=powmc(Del,3,kn); // Delta>=(1-r)^2
  { A C2=sqr(o.C); A a=d.c*((1.0-3.0*C2-2.0*(rC*(1.0-C2))+sqr(rC))*i1*powmc(1.0+(1.0-rC)*s1,2,1.0)); A Pi=(2.0*o.C+r)*((Del+s1+1.0)*powmc(1.0+s1,2,1.0)*i3); A b=d.c*(i3-o.C*Pi),e=d.c*(o.S*Pi);
    if(rI.lo>0.3){ A ir=powmc(r,2,0.0); A c3=d.c*i3; A b2=(c3*(o.C+r)-d.c*o.C)*ir, e2=(d.c-c3)*o.S*ir, a2=(d.c*(1.0-rC)-d.c*i1)*sqr(ir); auto bet=[](A p,A q){ double x=errof(p),y=errof(q); if(!(y==y)) return p; if(!(x==x)) return q; return x<=y?p:q; }; a=bet(a,a2); b=bet(b,b2); e=bet(e,e2); }
    o.a=pick(a,ba);o.b=pick(b,bb);o.e=pick(e,bb); }
  A x2P=o.x2*o.P; o.il=1.0+2.0*x2P; o.l=powmc(o.il,2,1.0); o.hr=o.b+o.l*o.a; A R3=sqr(o.R)*o.R;         // x^6P^2=R^3
  // Y^2 (5.1) ; and Y^2<8+4R^3(1-2a)-4R Gamma_L because Gamma>Gamma_L
  o.Y2=8.0-o.x2+16.0*x2P+4.0*(R3*(1.0-2.0*o.a)); A Ym=8.0+4.0*(R3*(1.0-2.0*o.a))-4.0*(o.R*d.GL); double u=std::min(upper(o.Y2),upper(Ym)); if(u<0||lower(o.Y2)>u){ o.kind=1; return; } if(!(u<1e3)) return; o.Yhi=sqrtu(u);
  { I r2(std::max(0.0,lower(o.Y2)),u); o.Y=sqrtc(o.Y2); A Yi=fromI(I(sqrtd(r2.lo),o.Yhi)); if(!(rad(o.Y)<=rad(Yi))) o.Y=Yi; A Y2i=fromI(r2); if(rad(o.Y2)>rad(Y2i)) o.Y2=Y2i; } // admissible points have 0<=Y^2<=u: constant enclosures where they are narrower
  // F/(8p^2)=F0+Y sin(psi)F1+(x^5P/4) Im(h conj U)/|U|^2 , (4/k)G=G0-Y sin(psi) G1-8x^5P^2 Im(h conj U)/|U|^2
  A ab=1.0-0.5*o.b-o.a, x6P=sqr(o.x2)*x2P; o.F0=0.5-0.75*o.P+2.0*x2P-(1.0/32)*(o.omd*(x6P*(1.0-o.b)))+R3*ab; o.F1=o.x*((1.0/16)*o.l-(1.0/64)*(o.omd*o.x2)+0.5*x2P);
  o.G0=1.0-16.0*o.P-64.0*(o.P*x2P)-32.0*(o.P*(R3*ab)); o.G1=2.0*(o.x*o.P)*(o.l+8.0*x2P); o.xU=o.x*o.il; o.x5=sqr(o.x2)*o.x;
  o.kind=2;
  if(RI.lo>0.4*d.RLI.lo&&p0>0.12){ // quantities of the neck criterion
    if(mode==1) o.k=inv(o.p); A iR=powmc(o.R,2,0.0); o.q=iR-sqr(o.R)+o.b*sqr(o.R); o.qlo=std::max(0.0,lower(o.q)); o.kb=o.k+2.0*o.R; o.che=o.e*sqr(o.R); A isR=powmc(o.sR,2,0.0); o.y=o.Y*isR; o.y2=o.Y2*iR; o.yhi=mulu(o.Yhi,divu(1.0,std::max(1e-9,lower(o.sR)))); o.om=0.25*(o.k*o.omd); o.beta=2.0*p2;
    A lam=var(6,0,1); A rh=o.R+lam*(d.RL-o.R); if(mode==2){ A z=sqr(X); rh=d.RL*(z+lam*(1.0-z)); } I rhI=range(rh); double mg=-DINF; // min over [R,R_L] of 1/rho+2rho^2+rho^2 Q2
    if(rhI.lo>0){ A rr=d.kap*rh; { A rC=rr*o.C,Dl=1.0+2.0*rC+sqr(rr); double kd=muld(d.D0,d.D0); A j3=powmc(Dl,3,kd),j5=powmc(Dl,5,kd),t1=sqrtc(Dl); A rest=j3-3.0*(sqr(o.S)*j5), irh=powmc(rh,2,0.0);
        for(int v=0;v<2;v++){ if(v==1&&!(lower(rr)>0.2)) break; A Pi=(v==0)?(2.0*o.C+rr)*((Dl+t1+1.0)*powmc(1.0+t1,2,1.0)*j3):(1.0-j3)*powmc(rr,2,0.0); A gg=irh+sqr(rh)*(2.0+d.c*(o.C*Pi+rest)); double l1=lower(gg); if(l1==l1&&l1>mg) mg=l1; } }
      I rrI=range(rr); if(rrI.lo>0.3){ // the analytic bound is only meant for r away from 0
        I CI=range(o.C); double q2=Q2low(CI,rrI,d.cI.hi,d.gI.hi); double b0=addd(lower(powmc(rh,2,0.0)+2.0*sqr(rh)),q2>=0?0.0:-mulu(mulu(rhI.hi,rhI.hi),-q2)); if(b0>mg) mg=b0; } }
    if(mg>0){ o.neck=true; o.th=0.5*sqrtd(mg); if(o.qlo>0&&o.yhi>0) o.th=std::max(o.th,divd(o.qlo,o.yhi)); } } }
// margins at a psi interval: returns true if F_W>0 and G_W>0 at all admissible points; also true when |u|<0.3k throughout
struct OutV{ double F,G,NF,NG; bool out; };
static double MF=0,MG=0;   // required margins for the direct bounds (0: plain positivity)
static inline bool evPsi(const OutC&o,double s0,double s1,OutV&v){ v.F=v.G=v.NF=v.NG=-DINF; v.out=false; A sp,cp; sincos(var(5,s0,s1),sp,cp); A Ys=o.Y*sp, U2=Ys+o.xU, W=o.Y2+2.0*(o.xU*Ys)+sqr(o.xU); double wh=upper(W-0.09*o.x2); // |U|^2
  if(wh<-1e-12){ v.out=true; return true; } // 0.09 is rounded: tolerance far above the rounding error
  double kn=muld(0.0899999999,muld(o.x0,o.x0)); A iW=powmc(W,2,kn); A im=(o.e*(o.Y*cp)-o.hr*U2)*iW; A t=(o.x5*o.P)*im;
  A F=o.F0+Ys*o.F1+0.25*t, G=o.G0-Ys*o.G1-8.0*(o.P*t); v.F=lower(F);v.G=lower(G); if(!(v.F==v.F)) v.F=-DINF; if(!(v.G==v.G)) v.G=-DINF; if(v.F>MF&&v.G>MG) return true; if(!o.neck) return false;
  A v2=o.y*sp, u2=o.y2+2.0*(o.kb*v2)+sqr(o.kb); A Ru=o.R*u2, R2u=o.R*Ru, km=0.25*((o.k-6.0*o.R)*o.kb)-0.25*o.y2; A bRu=2.0*(o.beta*Ru);
  if(!(v.F>MF)){ A AF=(o.om-2.0*o.beta)*Ru-2.0*(o.kb+v2); if(lower(AF)>0){ A B1=(0.5*o.om-2.0*o.beta)*R2u+km; v.NF=lower(o.th*AF+2.0*(o.che*cp)-sp*B1); if(!(v.NF==v.NF)) v.NF=-DINF; } }
  if(!(v.G>MG)){ A AG=2.0*(o.kb+v2)+bRu; if(lower(AG)>0){ A B2=km-2.0*(o.beta*R2u); A ye=fromI(I(0,o.yhi)); if(errof(o.y)<errof(ye)) ye=o.y; A ex=o.R*(ye*(1.0+sqr(sp)))+0.25*(bRu*ye); v.NG=lower(o.th*AG-2.0*(o.che*cp)+sp*B2-ex); if(!(v.NG==v.NG)) v.NG=-DINF; } }
  return (v.F>MF||v.NF>0)&&(v.G>MG||v.NG>0); }
