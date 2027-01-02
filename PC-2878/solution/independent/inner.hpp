// (I) and (A): u^=u/k=P b_B+t e^{i chi}. Noise symbols: 1 kappa, 2 p, 3 s, 4 t, 5 chi, 6 position on the segment [u_B,u].
#pragma once
#include "orbit.hpp"
struct SC{ int st=0; A C,S,b1,b2,d1,d2,U1,U2,rho,E,M1,M2; double bmax; };   // data depending on (kappa,p,s) only
static inline void fillSC(const Orbit&o,SC&k){ const Par<A>&q=o.q; k.U1=q.P*k.b1;k.U2=q.P*k.b2; A w2=sqr(k.U1)+sqr(k.U2);
  k.rho=solverho(q,o.qm,k.U2,w2,k.C,k.S); A l; Tide<A> t; Phi<A>(q,k.rho,k.U2,w2,k.C,k.S,t,l); A r2=sqr(k.rho); k.E=k.rho*(l*w2); k.M1=r2*(t.b+l*t.a); k.M2=r2*t.e;
  double bb=upper(sqr(k.b1)+sqr(k.b2)); k.bmax=bb>=0?sqrtu(bb):DINF; k.st=(rad(k.rho)<5&&k.bmax<1e3)?1:-1; }
static inline void mkSC(const Orbit&o,double s0,double s1,SC&k){ A s=sA(s0,s1),S2,f1,f2; sincos(2.0*s,S2,k.C); k.S=-S2; btilde(o,s,k.b1,k.b2,k.d1,k.d2,f1,f2);
  k.b1=adderr(k.b1,o.eps);k.b2=adderr(k.b2,o.eps);k.d1=adderr(k.d1,o.epsd);k.d2=adderr(k.d2,o.epsd); fillSC(o,k); }
struct InV{ int kind; /*0 fail, 1 outside |u^|>0.6, 2 core, 3 annulus or mixed*/ A FW,GW,FG,GG,X1,M,w2; double wid; };
// mean over the segment of the derivatives of rho, E=rho l|u|^2, rho^2(b+l a), rho^2 e in direction e^{i chi}
static inline bool dqder(const Par<A>&q,const Par<double>&qm,const SC&k,A t,A cx,A sx,int n,A&R,A&E,A&M1,A&M2){ R=E=M1=M2=A(0.0);
  for(int j=0;j<n;j++){ A lam=var(6,(double)j/n,(double)(j+1)/n), tt=t*lam; A u1=k.U1+tt*cx,u2=k.U2+tt*sx,w2=sqr(u1)+sqr(u2); A rho=solverho(q,qm,u2,w2,k.C,k.S);
    A l=inv(1.0+2.0*(rho*q.P)); Tide<A> td=tide<A>(q.c,q.kp2*rho,k.C,k.S,true); A L=PhiR<A>(q,rho,u2,w2,td,l); A ln=l*(u1*cx+u2*sx); A rt=rho*(sx-ln)*inv(L); A rr=rho*rt, la=l*td.a;
    R=R+meanover(rt,6); E=E+meanover((sqr(l)*w2)*rt+2.0*(rho*ln),6); M1=M1+meanover(rr*(td.Q+l*td.b-2.0*((rho*q.P)*(l*la))),6); M2=M2+meanover(rr*td.E2,6); }
  if(n>1){ double f=1.0/n; R=R*f;E=E*f;M1=M1*f;M2=M2*f; } return true; }
static inline int DQMODE=0;
static inline A better(A a,A b){ double x=errof(a),y=errof(b); if(!(y==y)) return a; if(!(x==x)) return b; return x<=y?a:b; }
static inline void evalIn(const Orbit&o,const SC&k,A t,A chi,InV&v){ const Par<A>&q=o.q; v.kind=0; if(k.st!=1) return; A sx,cx; sincos(chi,sx,cx);
  A u1=k.U1+t*cx,u2=k.U2+t*sx,w2=sqr(u1)+sqr(u2); v.w2=w2; I W=range(w2); if(W.lo>0.3600000001){ v.kind=1; return; }            // safely above 0.6^2
  A rho=solverho(q,o.qm,u2,w2,k.C,k.S); if(!(rad(rho)<20)) return; A l; Tide<A> td; Phi<A>(q,rho,u2,w2,k.C,k.S,td,l); A E,com,gcom; commons<A>(q,rho,l,w2,td,E,com,gcom);
  A r2=sqr(rho), hr=td.b+l*td.a, m1=r2*hr, m2=r2*td.e;
  double t0=lower(t),t1=upper(t); A dR,dE,d1,d2; bool dir=(t0>0.12)&&DQMODE!=1, der=!dir||(DQMODE==2);
  if(der) dqder(q,o.qm,k,t,cx,sx,t1>0.25?2:1,dR,dE,d1,d2);
  if(dir){ A it=inv(t); A R=(rho-k.rho)*it,e=(E-k.E)*it,a=(m1-k.M1)*it,b=(m2-k.M2)*it; if(der){ dR=better(dR,R);dE=better(dE,e);d1=better(d1,a);d2=better(d2,b);} else {dR=R;dE=e;d1=a;d2=b;} }
  // J_g = -b2 - 2 sin(chi) DQ[E] - 8P Im(e^{-i chi} DQ[rho^2 h]) - Im(e^{-i chi} b_B')(2P DQ[rho]-sin(chi))
  A Jg=-k.b2-2.0*(sx*dE)-8.0*(q.P*(d2*cx-d1*sx))-(k.d2*cx-k.d1*sx)*(2.0*(q.P*dR)-sx);
  v.FG=com-Jg*(1.0/32); v.GG=gcom+q.P*Jg; v.wid=0.75*mag(range(q.c*q.P*r2));
  if(W.hi<0.09){ v.kind=2; return; }
  A iw=inv(w2); A JW=-2.0*(rho*(l*u2))-8.0*(q.P*((m2*u1-m1*u2)*iw)); v.FW=com-JW*(1.0/32); v.GW=gcom+q.P*JW;
  v.X1=u1*(0.5*(rho*(q.P*l))-0.25)-2.0*(q.P2*((m1*u1+m2*u2)*iw));
  A z=w2-sqr(k.U1)-sqr(k.U2); A cst=fromI(I(1.5149000000000002)*I(k.bmax)*I(0.125)); v.M=cst*powmh(z,1); v.kind=3; }
// lower bound of the smallest margin; >0 means that the box is proved
static inline double marginF(const InV&v){ if(v.kind==1) return DINF; if(v.kind==0) return -DINF; if(v.kind==2) return lower(v.FG);
  A c=v.M*v.X1; double m=DINF; double a[4]={lower(v.FW+c),lower(v.FW-c),lower(v.FG+c),lower(v.FG-c)}; for(double x:a){ if(!(x==x)) return -DINF; m=std::min(m,x);} return m; }
static inline double marginG(const InV&v,const Par<A>&q){ if(v.kind==1) return DINF; if(v.kind==0) return -DINF; if(v.kind==2) return lower(v.GG);
  A c=(32.0*q.P)*(v.M*v.X1); double m=DINF; double a[4]={lower(v.GW+c),lower(v.GW-c),lower(v.GG+c),lower(v.GG-c)}; for(double x:a){ if(!(x==x)) return -DINF; m=std::min(m,x);} return m; }
