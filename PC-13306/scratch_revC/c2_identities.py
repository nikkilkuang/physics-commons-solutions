# Independent check of (3.6) and of the exact identity (3.12) with the explicit e_i.
# Two arbitrary smooth graphs on [-r,r], arbitrary smooth "external" field. No patch structure used.
import os
os.environ.setdefault("OMP_NUM_THREADS","4")
import numpy as np
from numpy.polynomial.legendre import leggauss
kap=1.0
r=0.5
gx,gw=leggauss(60)
sig=np.array([-1.0,1.0])
class Setup:
    def __init__(s,al,th,delta,c):
        s.al=al; s.th=np.array(th); s.d=delta; s.c=c
        dl=delta
        # f1: smooth; f2: f1 + gap ~ delta with slopes and curvature large at scale delta
        s.f=[lambda x: 0.10*np.sin(3*x)*x+0.02*x+0.2*dl**1.5*np.sin((x-c)/dl)*np.exp(-((x-c)/dl/6)**2),
             lambda x: 0.10*np.sin(3*x)*x+0.03*x+dl+0.5*(x-c)**2+0.3*dl**1.5*np.cos((x-c)/dl+0.4)*np.exp(-((x-c)/dl/5)**2)]
        s.build()
    def build(s):
        import sympy as sp
        x=sp.symbols('x'); dl=sp.Float(s.d,30); c=sp.Float(s.c,30)
        z=(x-c)/dl
        f1=sp.Rational(1,10)*sp.sin(3*x)*x+sp.Rational(2,100)*x+sp.Rational(2,10)*dl**sp.Rational(3,2)*sp.sin(z)*sp.exp(-(z/6)**2)
        f2=sp.Rational(1,10)*sp.sin(3*x)*x+sp.Rational(3,100)*x+dl+sp.Rational(1,2)*(x-c)**2+sp.Rational(3,10)*dl**sp.Rational(3,2)*sp.cos(z+sp.Rational(4,10))*sp.exp(-(z/5)**2)
        s.F=[[sp.lambdify(x,sp.diff(g,x,m),'numpy') for m in range(3)] for g in (f1,f2)]
        X,Y=sp.symbols('X Y')
        u1=sp.Rational(3,10)*sp.sin(2*X+Y)+sp.Rational(1,10)*Y+sp.Rational(1,5)
        u2=sp.Rational(1,5)*sp.cos(X-3*Y)+sp.Rational(1,2)*X*Y
        L=lambda e: sp.lambdify((X,Y),e+0*X,'numpy')
        s.u1=L(u1); s.u2=L(u2); s.u1x=L(sp.diff(u1,X)); s.u1y=L(sp.diff(u1,Y)); s.u2x=L(sp.diff(u2,X)); s.u2y=L(sp.diff(u2,Y))
    def K(s,X,Y): return kap*(X*X+Y*Y)**(-s.al)
    def KY(s,X,Y): return -2*s.al*kap*Y*(X*X+Y*Y)**(-s.al-1)
    def quad(s,x):
        """nodes x' in [-r,r] graded towards x, dyadic from the scale 1e-6 delta"""
        nodes=[];wts=[]
        for sgn,L in ((1,r-x),(-1,r+x)):
            ed=[0.0]
            h=1e-7*s.d
            while h<L: ed.append(h); h*=1.7
            ed.append(L)
            ed=np.array(ed)
            for a,b in zip(ed[:-1],ed[1:]):
                t=0.5*(b-a)*gx+0.5*(a+b); nodes.append(x+sgn*t); wts.append(0.5*(b-a)*gw)
        return np.concatenate(nodes),np.concatenate(wts)
    def v(s,i,x):
        xp,w=s.quad(x); fi=s.F[i][0](x); fip=s.F[i][1](x)
        t=0
        for k in range(2):
            t+=sig[k]*s.th[k]*np.sum(w*s.K(x-xp,fi-s.F[k][0](xp))*(s.F[k][1](xp)-fip))
        return t+s.u2(x,fi)-fip*s.u1(x,fi)
    def Bik(s,i,k,x):
        fi=s.F[i][0](x); fip=s.F[i][1](x)
        e=lambda xp: s.K(x-xp,fi-s.F[k][0](xp))*(s.F[k][1](xp)-fip)
        return -(e(r)-e(-r))
    def S(s,i,x):
        fi=s.F[i][0](x); p=s.F[i][1](x)
        return s.u2x(x,fi)+p*(s.u2y(x,fi)-s.u1x(x,fi))-p*p*s.u1y(x,fi)
    def dv(s,i,x):
        xp,w=s.quad(x); fi=s.F[i][0](x); fip=s.F[i][1](x); fipp=s.F[i][2](x)
        t=0
        for k in range(2):
            d=fi-s.F[k][0](xp); q=s.F[k][1](xp)-fip
            t+=sig[k]*s.th[k]*(np.sum(w*s.K(x-xp,d)*(s.F[k][2](xp)-fipp))-np.sum(w*s.KY(x-xp,d)*q*q)+s.Bik(i,k,x))
        return t-fipp*s.u1(x,fi)+s.S(i,x)
def fd(fun,x,h):
    # 6th-order central difference
    c=[(-3,-1/60),(-2,3/20),(-1,-3/4),(1,3/4),(2,-3/20),(3,1/60)]
    return sum(co*fun(x+m*h) for m,co in c)/h
print("check of (3.6): finite difference of v_i vs formula")
for al in (0.05,0.1,1/6):
    S=Setup(al,(1.3,0.7),0.01,0.013)
    for i in (0,1):
        for x in (0.013,0.02,-0.05,0.11):
            a=fd(lambda y:S.v(i,y),x,4e-4); b=S.dv(i,x)
            print(f" al={al:.3f} i={i+1} x={x:+.3f} FD={a:+.9f} formula={b:+.9f} diff={a-b:+.1e}")
# --- (3.12)
import sympy as sp
Xs=sp.symbols('X'); R0=3.0
psi_e=sp.exp(-1/(1-(Xs/R0)**2))*(1+sp.Rational(3,10)*Xs)*sp.cos(Xs)
P=[sp.lambdify(Xs,sp.diff(psi_e,Xs,m),'numpy') for m in range(4)]
Xg=[];Wg=[]
ed=np.linspace(-R0,R0,25)
for a,b in zip(ed[:-1],ed[1:]):
    g2,w2=leggauss(24); Xg.append(0.5*(b-a)*g2+0.5*(a+b)); Wg.append(0.5*(b-a)*w2)
Xg=np.concatenate(Xg);Wg=np.concatenate(Wg)
print("check of (3.12): LHS from the definition of I_i (3 derivatives on zeta) vs RHS with explicit e_i")
for al in (0.05,0.1,1/6):
  for delta in (0.02,0.002):
    S=Setup(al,(1.3,0.7),delta,0.013); d=delta;c=S.c
    # c' = u1(c,f1(c)) by (3.4)
    xp,w=S.quad(c); f1c=S.F[0][0](c)
    cp=sum(sig[k]*S.th[k]*np.sum(w*S.K(c-xp,f1c-S.F[k][0](xp))) for k in range(2))+S.u1(c,f1c)
    for i in (0,1):
        x=c+d*Xg
        vi=np.array([S.v(i,y) for y in x])
        # zeta_xx = psi''/d^2, zeta_xxx=psi'''/d^3, dx = d dX
        dIdt=d**-0.5*(np.sum(Wg*d*vi*P[2](Xg)/d**2)-cp*np.sum(Wg*d*S.F[i][0](x)*P[3](Xg)/d**3))
        lhs=d**(2*al)*dIdt
        F=[lambda X,k=k:(S.F[k][0](c+d*X)-f1c)/d for k in range(2)]
        Fp=[lambda X,k=k:S.F[k][1](c+d*X) for k in range(2)]
        Wk=[lambda X,k=k:d**0.5*S.F[k][2](c+d*X) for k in range(2)]
        main=0; e=0
        brc=np.array([sum(sig[k]*S.th[k]*S.Bik(i,k,c+d*X) for k in range(2))+S.S(i,c+d*X) for X in Xg])
        for X,wX,psp,br in zip(Xg,Wg,P[1](Xg),brc):
            xq,wq=S.quad(c+d*X); Xq=(xq-c)/d; Wq=wq/d
            xq0,wq0=S.quad(c); X0=(xq0-c)/d; W0=wq0/d
            Fi=F[i](X); Fip=Fp[i](X)
            t=0;Lam=0
            for k in range(2):
                D=Fi-F[k](Xq)
                t+=sig[k]*S.th[k]*np.sum(Wq*S.K(X-Xq,D)*Wk[k](Xq))
                Lam+=sig[k]*S.th[k]*(np.sum(Wq*S.K(X-Xq,D))-np.sum(W0*S.K(X0,F[0](0.0)-F[k](X0))))
                t-=sig[k]*S.th[k]*d**-0.5*np.sum(Wq*S.KY(X-Xq,D)*(Fp[k](Xq)-Fip)**2)
            t-=Lam*Wk[i](X)
            main+=wX*psp*t
            e+=wX*psp*Wk[i](X)*d**(2*al-1)*(S.u1(c+d*X,S.F[i][0](c+d*X))-S.u1(c,f1c))-d**(2*al-0.5)*wX*psp*br
        rhs=-main+e
        print(f" al={al:.3f} delta={delta} i={i+1} LHS={lhs:+.10f} RHS={rhs:+.10f} diff={lhs-rhs:+.1e}   e_i={e:+.3e}  e_i/delta^(2al)={e/d**(2*al):+.3f}")
