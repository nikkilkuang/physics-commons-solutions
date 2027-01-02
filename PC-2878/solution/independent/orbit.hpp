// The periodic orbit u_B=k P b_B(s).  b'=i nu b+P g(b,s), nu=2/(1+8P), phi=-2s.
// 1. floating point: Fourier collocation + Newton for  b~ = i[ beta e^{2is} + P sum_{n!=1} gam_n e^{2ins} ]  (real coefficients: symmetric, pi-periodic);
//    coefficients linear in (D,p) on a parameter box.
// 2. rigorous a-posteriori argument (defect + linearised solution + Gronwall + intermediate value theorem).
#pragma once
#include "model.hpp"
#include <vector>
#include <cstring>
static const int NM=16, N0=7;                   // modes n=-7..8
static inline int modn(int i){return i-N0;}

template<class T> void gfun(const Par<T>&q,const T&b1,const T&b2,const T&rho,const T&l,const Tide<T>&t,const T&nu,T&g1,T&g2){
  T w=sqr(b1)+sqr(b2), r2=sqr(rho), nb=nu*(2.0*(rho-4.0)-b2);
  T N1=nb*b2-(sqr(b1)-sqr(b2))+2.0*(rho*q.P*(l*w))-8.0*(r2*(t.b+l*t.a));
  T N2=-(nb*b1)-2.0*(b1*b2)-8.0*(r2*t.e);
  T iW=inv(1.0+2.0*(rho*q.P)-q.P*b2); g1=N1*iW; g2=N2*iW; }

struct OrbC{ double x[NM]; };                    // x[i]=beta (n=1) or gam_n
static inline void bD(const OrbC&o,double P,double s,double&b1,double&b2){ b1=b2=0; for(int i=0;i<NM;i++){ int n=modn(i); double a=(n==1)?o.x[i]:P*o.x[i]; b1-=a*std::sin(2*n*s); b2+=a*std::cos(2*n*s);} }
static inline void gD(const Par<double>&q,double s,double b1,double b2,double&g1,double&g2){ double C=std::cos(2*s),S=-std::sin(2*s),l; Tide<double> t;
  double rho=solverho(q,q.P*b2,q.P2*(b1*b1+b2*b2),C,S,t,l); gfun<double>(q,b1,b2,rho,l,t,2/(1+8*q.P),g1,g2); }
static inline bool orbitD(double kap,double p,OrbC&o){ Par<double> q=makeparK<double>(kap,p,0.5); double nu=2/(1+8*q.P); const int M=32;
  auto res=[&](const double*x,double*r){ OrbC c; memcpy(c.x,x,sizeof c.x); double gr[NM]={0};
    for(int j=0;j<M;j++){ double s=M_PI*j/M,b1,b2,g1,g2; bD(c,q.P,s,b1,b2); gD(q,s,b1,b2,g1,g2);
      // g = i*sum G_n e^{2ins}, G_n real:  G_n = mean( Im(g e^{-2ins}) )
      for(int i=0;i<NM;i++){ int n=modn(i); gr[i]+=(g2*std::cos(2*n*s)-g1*std::sin(2*n*s))/M; } }
    // (b'-i nu b)/P = i*( i*sum coef_n x_n e^{2ins} ) = i * sum (i coef_n x_n) ... = -sum coef x e : see below
    for(int i=0;i<NM;i++) r[i]=gr[i]; };
  // b = i sum X_n e^{2ins}; b'-i nu b = -sum (2n-nu) X_n e^{2ins}.  So -coef_n x_n = Fourier coefficient of g (which is real).
  auto resid=[&](const double*x,double*r){ OrbC c; memcpy(c.x,x,sizeof c.x); double gr[NM]={0};
    for(int j=0;j<M;j++){ double s=M_PI*j/M,b1,b2,g1,g2; bD(c,q.P,s,b1,b2); gD(q,s,b1,b2,g1,g2);
      for(int i=0;i<NM;i++){ int n=modn(i); gr[i]+=(g1*std::cos(2*n*s)+g2*std::sin(2*n*s))/M; } }
    for(int i=0;i<NM;i++){ int n=modn(i); double coef=(n==1)?16/(1+8*q.P):2*n-nu; r[i]=x[i]+gr[i]/coef; } };
  double x[NM],r[NM],r2[NM],J[NM][NM+1]; memcpy(x,o.x,sizeof x);
  for(int it=0;it<12;it++){ resid(x,r); double m=0; for(int i=0;i<NM;i++) m=std::max(m,std::fabs(r[i])); if(!(m<1e6)) return false; if(m<1e-13){ memcpy(o.x,x,sizeof x); return true; }
    for(int j=0;j<NM;j++){ double h=1e-6,sv=x[j]; x[j]=sv+h; resid(x,r2); x[j]=sv; for(int i=0;i<NM;i++) J[i][j]=(r2[i]-r[i])/h; } for(int i=0;i<NM;i++) J[i][NM]=r[i];
    for(int c=0;c<NM;c++){ int pv=c; for(int i=c;i<NM;i++) if(std::fabs(J[i][c])>std::fabs(J[pv][c])) pv=i; if(pv!=c) for(int k=0;k<=NM;k++) std::swap(J[c][k],J[pv][k]);
      for(int i=0;i<NM;i++) if(i!=c){ double f=J[i][c]/J[c][c]; for(int k=c;k<=NM;k++) J[i][k]-=f*J[c][k]; } }
    for(int i=0;i<NM;i++) x[i]-=J[i][NM]/J[i][i];
    if(m<1e-9){ memcpy(o.x,x,sizeof x); return true; } }
  memcpy(o.x,x,sizeof x); return false; }

// ---------------------------------------------------------------- rigorous part
static const int NS=64;                          // s-cells on [0,pi/2]
static const int ND=256;                         // finer cells for the defect
static const int DW=10;                          // degree of w'(s)
struct SCell{ A C,S,b1,b2,d1,d2; double e,ed; };   // cos phi, sin phi, b_B, b_B' (affine in D,p,s + error); e, ed: radius of the discs
struct Orbit{ bool ok; double umax; /* max |u_B|/k */ double dmax; /* max |u_B'|/k */ double idx; /* max |u_B|/k+|u_B'|/(2k), needed <1 in section 9 */ Par<A> q; Par<double> qm; double D0,D1,p0,p1;  /* D0,D1: range of kappa */ I RL; double GLlow; A X[NM]; A nu; double sig,E,eps,epsd,D_0,Lam,Dz; double w1[DW+2],w2[DW+2]; double zsup; A Tmean; SCell cell[NS]; const char*why; };

static inline A sA(double s0,double s1){ return var(3,s0,s1); }
static inline double sgrid(int j,int n){ return j==n? 1.5707963267948968 : 1.5707963267948966*j/n; }
// b~ and b~' and (b~'-i nu b~)/P at an s-cell
static inline void btilde(const Orbit&o,A s,A&b1,A&b2,A&d1,A&d2,A&f1,A&f2){ b1=b2=d1=d2=f1=f2=A(0.0); A i8=inv(1.0+8.0*o.q.P);
  for(int i=0;i<NM;i++){ int n=modn(i); A sn,cn; sincos(s*(2.0*n),sn,cn); A a=(n==1)?o.X[i]:o.q.P*o.X[i]; A cf=((n==1)?16.0*i8:2.0*n-o.nu)*o.X[i];
    b1=b1-a*sn; b2=b2+a*cn; A a2=a*(2.0*n); d1=d1-a2*cn; d2=d2-a2*sn; f1=f1-cf*cn; f2=f2-cf*sn; } }
static inline Par<Du<A>> dupar(const Par<A>&q){ Par<Du<A>> r; r.D=q.D;r.p=q.p;r.p2=q.p2;r.P=q.P;r.P2=q.P2;r.g=q.g;r.c=q.c;r.RL=q.RL;r.kap=q.kap;r.GL=q.GL;r.kp2=q.kp2;r.del=q.del;r.omd=q.omd;r.gam4=q.gam4; return r; }
// g and its derivative with respect to (b1,b2)
static inline bool gjac(const Orbit&o,A C,A S,A b1,A b2,A&g1,A&g2,A J[4]){ typedef Du<A> U; A P=o.q.P; A rho=solverho(o.q,o.qm,P*b2,o.q.P2*(sqr(b1)+sqr(b2)),C,S); if(!(rad(rho)<1)) return false;
  Par<U> q=dupar(o.q); U B1(b1,A(1.0),A(0.0)),B2(b2,A(0.0),A(1.0)); Tide<U> t; U l; U u2=q.P*B2, w2=q.P2*(sqr(B1)+sqr(B2));
  U f=Phi<U>(q,U(rho),u2,w2,U(C),U(S),t,l); Tide<A> ta; ta.a=t.a.v; ta.b=t.b.v; A L=PhiR<A>(o.q,rho,u2.v,w2.v,ta,l.v); A mi=-inv(L);
  U R(rho,f.d1*mi,f.d2*mi); Phi<U>(q,R,u2,w2,U(C),U(S),t,l); U G1,G2; gfun<U>(q,B1,B2,R,l,t,U(o.nu),G1,G2); g1=G1.v;g2=G2.v; J[0]=G1.d1;J[1]=G1.d2;J[2]=G2.d1;J[3]=G2.d2; return true; }
static inline double hyp(I a,I b){ return sqrt(sqr(a)+sqr(b)).hi; }
// norm of the real matrix (J0 J1; J2 J3) = |A|+|B|, A=((J0+J3)+i(J2-J1))/2, B=((J0-J3)+i(J2+J1))/2
static inline double opnorm(A J[4]){ return mulu(0.5,addu(hyp(range(J[0]+J[3]),range(J[2]-J[1])),hyp(range(J[0]-J[3]),range(J[2]+J[1])))); }
static inline double expu(double x){ // upper bound of exp(x), 0<=x<=2
  if(!(x>=0&&x<=2)) return DINF; double t=1,s=1; for(int n=1;n<40;n++){ t=divu(mulu(t,x),n); s=addu(s,t);} return addu(s,1e-20); }
static inline A polyA(const double*c,int n,A s){ A r(c[n]); for(int i=n-1;i>=0;i--) r=r*s+c[i]; return r; }

static inline void fitw(Orbit&o,const OrbC&oc){ // w'=e^{-i nu s} Dg(b~) z~, z~=e^{i nu s}(i+P w), at the centre of the box; floating point only
  const Par<double>&q=o.qm; double nu=2/(1+8*q.P); int n=200; double h=M_PI/2/n; std::vector<double> W1(2*n+1),W2(2*n+1); double w[2]={0,0};
  auto rhs=[&](double s,const double*w,double*f){ double b1,b2; bD(oc,q.P,s,b1,b2); double z1=-0.0,z2; double c=std::cos(nu*s),sn=std::sin(nu*s); double y1=q.P*w[0],y2=1+q.P*w[1]; z1=c*y1-sn*y2; z2=c*y2+sn*y1;
    double e=1e-5,g1,g2,k1,k2; gD(q,s,b1+e*z1,b2+e*z2,g1,g2); gD(q,s,b1-e*z1,b2-e*z2,k1,k2); double G1=(g1-k1)/(2*e),G2=(g2-k2)/(2*e); f[0]=c*G1+sn*G2; f[1]=c*G2-sn*G1; };
  double k1[2],k2[2],k3[2],k4[2],y[2];
  std::vector<double> F1,F2,Sx; double nodes[DW+1]; for(int j=0;j<=DW;j++) nodes[j]=M_PI/4*(1-std::cos(M_PI*(2*j+1)/(2*DW+2))); int jn=0; double v1[DW+1],v2[DW+1];
  for(int i=0;i<n;i++){ double s=i*h; rhs(s,w,k1); while(jn<=DW&&nodes[jn]<s+h){ double dt=nodes[jn]-s,ww[2]={w[0]+dt*k1[0],w[1]+dt*k1[1]},f[2]; rhs(nodes[jn],ww,f); v1[jn]=f[0]; v2[jn]=f[1]; jn++; }
    y[0]=w[0]+h/2*k1[0];y[1]=w[1]+h/2*k1[1]; rhs(s+h/2,y,k2); y[0]=w[0]+h/2*k2[0];y[1]=w[1]+h/2*k2[1]; rhs(s+h/2,y,k3); y[0]=w[0]+h*k3[0];y[1]=w[1]+h*k3[1]; rhs(s+h,y,k4);
    for(int c=0;c<2;c++) w[c]+=h/6*(k1[c]+2*k2[c]+2*k3[c]+k4[c]); }
  auto fit=[&](double*v,double*out){ double a[DW+1]; for(int i=0;i<=DW;i++) a[i]=v[i]; for(int k=1;k<=DW;k++) for(int i=DW;i>=k;i--) a[i]=(a[i]-a[i-1])/(nodes[i]-nodes[i-k]);
    double c[DW+1]={0}; for(int i=DW;i>=0;i--){ for(int k=DW;k>0;k--) c[k]=c[k-1]-nodes[i]*c[k]; c[0]=a[i]-nodes[i]*c[0]; } for(int i=0;i<=DW;i++) out[i]=c[i]; };
  fit(v1,o.w1); fit(v2,o.w2); } // coefficients of w' ; w is its exact antiderivative (evaluated with intervals)

static inline bool orbit(double D0,double D1,double p0,double p1,Orbit&o){ o.ok=false; o.D0=D0;o.D1=D1;o.p0=p0;o.p1=p1; o.why="numerics";
  double Dm=0.5*(D0+D1),pm=0.5*(p0+p1),Dr=0.5*(D1-D0),pr=0.5*(p1-p0); OrbC c,a,b; memset(&c,0,sizeof c); if(!orbitD(Dm,pm,c)) return false;
  if(!critR(I(D0,D1),o.RL,o.GLlow)) return false; o.q=makeparK<A>(var(1,D0,D1),var(2,p0,p1),o.RL.lo); o.qm=makeparK<double>(Dm,pm,o.RL.lo); o.nu=2.0*inv(1.0+8.0*o.q.P);
  OrbC sD1=c,sD0=c,sp1=c,sp0=c; if(!orbitD(std::min(1.0,D1),pm,sD1)||!orbitD(D0,pm,sD0)||!orbitD(Dm,p1,sp1)||!orbitD(Dm,std::max(p0,1e-6),sp0)) return false;
  for(int i=0;i<NM;i++){ alignas(64) double t[8]={c.x[i],0.5*(sD1.x[i]-sD0.x[i]),0.5*(sp1.x[i]-sp0.x[i]),0,0,0,0,0}; o.X[i]=A(_mm512_load_pd(t)); } // exact definition of b~: these doubles
  fitw(o,c);
  // --- defect of b~, linearised defect, Lipschitz constant on the tube
  double sig=0,D_0=0; A nu=o.nu,P=o.q.P; double Pu=upper(P); if(!(Pu>0&&Pu<0.0157)) return false;   // P=p^3<=1/64=0.015625
  struct Pre{A C,S,s,b1,b2,f1,f2;}; static thread_local Pre pre[NS];
  o.why="defect";
  for(int j=0;j<NS;j++){ A s=sA(sgrid(j,NS),sgrid(j+1,NS)); Pre&r=pre[j]; r.s=s; A S2; sincos(s*2.0,S2,r.C); r.S=-S2; SCell&k=o.cell[j]; k.C=r.C;k.S=r.S; btilde(o,s,k.b1,k.b2,k.d1,k.d2,r.f1,r.f2); r.b1=k.b1;r.b2=k.b2; }
  for(int j=0;j<ND;j++){ A s=sA(sgrid(j,ND),sgrid(j+1,ND)); Pre r; A d1,d2,S2; sincos(s*2.0,S2,r.C); r.S=-S2; btilde(o,s,r.b1,r.b2,d1,d2,r.f1,r.f2);
    A rho=solverho(o.q,o.qm,P*r.b2,o.q.P2*(sqr(r.b1)+sqr(r.b2)),r.C,r.S); Tide<A> t; A l; Phi<A>(o.q,rho,P*r.b2,A(0.0),r.C,r.S,t,l); A g1,g2; gfun<A>(o.q,r.b1,r.b2,rho,l,t,nu,g1,g2);
    double d=hyp(range(r.f1-g1),range(r.f2-g2)); if(!(d<1e3)) return false; D_0=std::max(D_0,d); }
  o.D_0=D_0; I PH=HPI_I();
  // sin(eta)/P, eta=8 pi P/(1+8P)
  A i8=inv(1.0+8.0*P); A eta=(8.0*(P*i8))*PI_I(); A e2=sqr(eta); A sinc=1.0-e2*(I(1)/I(6))*(1.0-e2*(I(1)/I(20))*(1.0-e2*(I(1)/I(42)))); sinc=adderr(sinc,1e-9); // eta<0.36: eta^8/9! < 1e-9
  A sinP=(8.0*(i8*PI_I()))*sinc; A se,ce; sincos(eta,se,ce);
  double W1[DW+2],W2[DW+2]; // enclosures of the antiderivative coefficients as affine constants
  auto wA=[&](A s,A&w1,A&w2){ w1=A(0.0);w2=A(0.0); for(int i=DW;i>=0;i--){ w1=w1*s+fromI(I(o.w1[i])/I(i+1.0)); w2=w2*s+fromI(I(o.w2[i])/I(i+1.0)); } w1=w1*s; w2=w2*s; };
  A we1,we2; wA(fromI(HPI_I()),we1,we2); double rz=lower(sinP+we1*ce+we2*se); if(!(rz>0)){ o.why="closing"; return false; }    // -Re z~(pi/2)/P >= rz
  sig=std::max(0.12*D_0,1e-9); double Z=2.0*Pu*D_0+1e-9;
  for(int tr=0;tr<12;tr++){ double Lam=0,Dz=0,zs=0; bool good=true;
    for(int j=0;j<NS&&good;j++){ Pre&r=pre[j]; A w1,w2,ws1,ws2; wA(r.s,w1,w2); A sn,cn; sincos(nu*r.s,sn,cn); A y1=P*w1,y2=1.0+P*w2; A z1=cn*y1-sn*y2, z2=cn*y2+sn*y1; double zm=hyp(range(z1),range(z2)); zs=std::max(zs,zm);
      double rad1=addu(mulu(sig,zm),Z); A g1,g2,J[4]; if(!gjac(o,r.C,r.S,adderr(r.b1,rad1),adderr(r.b2,rad1),g1,g2,J)){good=false;break;}
      double op=opnorm(J); if(!(op<1e3&&zm<1e3)){good=false;break;} Lam=std::max(Lam,op); A v1=polyA(o.w1,DW,r.s),v2=polyA(o.w2,DW,r.s); A q1=cn*v1-sn*v2-(J[0]*z1+J[1]*z2), q2=cn*v2+sn*v1-(J[2]*z1+J[3]*z2); double dz=hyp(range(q1),range(q2)); if(!(dz<1e3)){good=false;break;} Dz=std::max(Dz,dz); }   // (std::max would lose a NaN: every value is tested)
    if(!good){ o.why="tube"; return false; }
    double Ds=addu(D_0,mulu(sig,Dz)); double E=mulu(mulu(Ds,PH.hi),expu(mulu(mulu(Pu,Lam),PH.hi)));
    bool c1=muld(sig,rz)>E, c2=mulu(Pu,E)<Z;
    if(c1&&c2){ o.sig=sig;o.E=E;o.Lam=Lam;o.Dz=Dz;o.zsup=zs; o.eps=addu(mulu(sig,zs),mulu(Pu,E)); o.epsd=addu(mulu(addu(upper(nu),mulu(Pu,Lam)),o.eps),mulu(Pu,D_0)); o.ok=true; break; }
    if(!c1) sig=std::max(1.3*sig,1.05*E/rz); if(!c2) Z=1.3*mulu(Pu,E)+1e-12; }
  if(!o.ok){ o.why="closing"; return false; }
  // enclosures of b_B, b_B' on the cells; (E): |u_B|<0.03 k, |u_B'|<0.1 k ; mean value in (T)
  o.Tmean=A(0.0); double um=0; o.dmax=0; o.idx=0;
  for(int j=0;j<NS;j++){ SCell&k=o.cell[j]; k.b1=adderr(k.b1,o.eps);k.b2=adderr(k.b2,o.eps);k.d1=adderr(k.d1,o.epsd);k.d2=adderr(k.d2,o.epsd); double uj=mulu(Pu,hyp(range(k.b1),range(k.b2))); if(!(uj<0.03)){ o.ok=false; o.why="|u_B|<0.03k"; return false; } um=std::max(um,uj); double dj=mulu(Pu,hyp(range(k.d1),range(k.d2))); if(!(dj<0.1)){ o.ok=false; o.why="|u_B'|<0.1k"; return false; } o.dmax=std::max(o.dmax,dj); double ij=addu(uj,mulu(0.5,dj)); if(!(ij<1)){ o.ok=false; o.why="index"; return false; } o.idx=std::max(o.idx,ij);
    A w=sqr(k.b1)+sqr(k.b2); A rho=solverho(o.q,o.qm,P*k.b2,o.q.P2*w,k.C,k.S); Tide<A> t; A l; Phi<A>(o.q,rho,P*k.b2,A(0.0),k.C,k.S,t,l);
    A la=l*t.a, r1=rho*(k.b2-0.5*(P*(l*w))-4.0*(P*(sqr(rho)*la)));           // (rho-4)/P
    A m=0.125*(rho*(l*w))+rho*(sqr(rho)*la)+0.125*(r1*k.d1);
    if(!(mag(range(m))<1e3)){ o.ok=false; o.why="(T)"; return false; }
    o.Tmean=o.Tmean+meanover(m,3)*(1.0/NS); }
  // The cells are equal only up to rounding: their lengths divided by pi/2 differ from 1/NS by less than 3e-15 in total, and the mean of the noise variable over a cell is less than
  // 1e-14 in absolute value instead of 0.  As |m|<1e3, and so also its coefficient at the noise variable, the error is below 1e3*(3e-15+1e-14)<1e-9.
  o.Tmean=adderr(o.Tmean,1e-9);
  o.umax=um; if(!(um<0.03)){ o.ok=false; o.why="|u_B|<0.03k"; return false; }
  if(!(lower(o.Tmean)>-24)){ o.ok=false; o.why="(T)"; return false; }
  return true; }
