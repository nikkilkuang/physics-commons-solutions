"""CHECK 5.  Completeness (section 5 of solution.md).
(a) substituting lam11=sL, lam12=sM, lam22=N, psi1=s Psi, psi2=Phi, p=-2+sP, '=-s(2-s)d/ds into the ODEs gives the regular-singular system (5.2);
(b) for random axis data (e,L0,N0,Phi0) the unique power-series solution of (5.2) at xi=1 coincides, to the order computed, with the explicit
    family member with Gp=2/(L0 N0), Gm=E^2(1+Phi0^2/N0)/Gp.   Exact rational arithmetic."""
import sympy as sp, random, time
from fractions import Fraction as Fr
t0=time.time()
s,xi,e=sp.symbols('s xi e')
L,M,N,Ps,Ph,P=[sp.Function(n)(s) for n in ('L','M','N','Psi','Phi','P')]
D=lambda f:-s*(2-s)*sp.diff(f,s)
l11,l12,l22,p1,p2,p=s*L,s*M,N,s*Ps,Ph,-2+s*P
R1=L*Ph-s*M*Ps; R2=M*Ph-N*Ps; tau=l11*l22-l12**2; om=l11*p2**2-2*l12*p1*p2+l22*p1**2
d1=2*xi*e*(l11*p2-l12*p1); d2=2*xi*e*(l12*p2-l22*p1)
eqs={'lam11':(D(l11)-((p-2)*l11/2-sp.Rational(3,2)*p1*d1), -s**2*((2-s)*sp.diff(L,s)-(L-P*L/2+3*xi*e*Ps*R1))),
 'lam22':(D(l22)-((p+2)*l22/2-sp.Rational(3,2)*p2*d2), -s*((2-s)*sp.diff(N,s)-(-P*N/2+3*xi*e*Ph*R2))),
 'psi1':(D(p1)-d1, -s*((2-s)*sp.diff(s*Ps,s)+2*xi*e*R1)),
 'psi2':(D(p2)-d2, -s*((2-s)*sp.diff(Ph,s)+2*xi*e*R2)),
 'p':(D(p)+2*e**2*(tau+2*xi**2*om), -s*((2-s)*sp.diff(s*P,s)-2*e**2*((L*N-s*M**2)+2*xi**2*(L*Ph**2-2*s*M*Ps*Ph+s*N*Ps**2)))),
 'lam12':(2*l12-3*xi*e*om, 2*s*(M-sp.Rational(3,2)*xi*e*(L*Ph**2-2*s*M*Ps*Ph+s*N*Ps**2)))}
v={k:sp.expand(a-b)==0 for k,(a,b) in eqs.items()}; V_=list(v.values()); print('(a)',v)
def series(e_,L0,N0,F0,K):
    """coefficients of the unique solution, xi=1"""
    mul=lambda a,b,n: sum(a[i]*b[n-i] for i in range(n+1) if i<len(a) and n-i<len(b))
    L=[L0];N=[N0];F=[F0];M=[];Ps=[];P=[]
    def prod(n,*fs):
        r=fs[0]
        for g in fs[1:]: r=[mul(r,g,k) for k in range(n+1)]
        return r[n] if n>=0 else 0
    for n in range(K):
        # order n of M: M=(3/2)e( L F^2 - 2 s M Ps F + s N Ps^2 )
        M.append(Fr(3,2)*e_*(prod(n,L,F,F)-2*(prod(n-1,M,Ps,F) if n>0 else 0)+(prod(n-1,N,Ps,Ps) if n>0 else 0)))
        # (2-s)(s Ps)' = -2e R1 : 2(n+1)Ps_n - n Ps_{n-1} = -2e R1_n
        R1=prod(n,L,F)-(prod(n-1,M,Ps) if n>0 else 0)
        Ps.append((-2*e_*R1+(n*Ps[n-1] if n>0 else 0))/(2*(n+1)))
        T=prod(n,L,N)-(prod(n-1,M,M) if n>0 else 0); O=prod(n,L,F,F)-2*(prod(n-1,M,Ps,F) if n>0 else 0)+(prod(n-1,N,Ps,Ps) if n>0 else 0)
        P.append((2*e_**2*(T+2*O)+(n*P[n-1] if n>0 else 0))/(2*(n+1)))
        R1l=[prod(k,L,F)-(prod(k-1,M,Ps) if k>0 else 0) for k in range(n+1)]; R2l=[prod(k,M,F)-prod(k,N,Ps) for k in range(n+1)]
        nx=lambda rhs,X: (rhs+n*X[n])/(2*(n+1))
        l=nx(L[n]-Fr(1,2)*prod(n,P,L)+3*e_*prod(n,Ps,R1l),L); m=nx(-Fr(1,2)*prod(n,P,N)+3*e_*prod(n,F,R2l),N); f=nx(-2*e_*R2l[n],F)
        L.append(l);N.append(m);F.append(f)
    return L[:K],M,N[:K],Ps,F[:K],P
def ser_family(e_,L0,N0,F0,K):
    E=e_**2; Gp=Fr(2)/(L0*N0); Gm=E**2*(1+F0**2/N0)/Gp; g2=Gp*Gm; a1sq=L0/(2*Gp); a12=1/(2*e_**3); a2sq=a12**2/a1sq
    # truncated polynomials in s ; x=1-s/2, y=s/2
    pm=lambda a,b:[sum(a[i]*b[n-i] for i in range(n+1)) for n in range(K+2)]
    c=lambda *q:[Fr(v) for v in q]+[Fr(0)]*(K+2-len(q))
    def inv(a):
        r=[1/a[0]]
        for n in range(1,K+2): r.append(-sum(a[k]*r[n-k] for k in range(1,n+1))/a[0])
        return r
    ad=lambda *ps:[sum(q) for q in zip(*ps)]; sc=lambda k,a:[k*v for v in a]
    x=c(1,-Fr(1,2)); y=c(0,Fr(1,2)); x2,y2,xy=pm(x,x),pm(y,y),pm(x,y)
    G=ad(sc(Gp,x2),sc(Gm,y2),sc(4*g2/E-2*E,xy)); iG=inv(G); iG2=pm(iG,iG)
    P1=ad(sc(Gp**3,pm(x2,x)),sc(3*E*Gp**2,pm(x2,y)),sc(3*Gp*(3*g2-2*E*E),pm(x,y2)),sc(E**3,pm(y2,y)))
    P2=ad(sc(Gm**3,pm(y2,y)),sc(3*E*Gm**2,pm(y2,x)),sc(3*Gm*(3*g2-2*E*E),pm(y,x2)),sc(E**3,pm(x2,x)))
    l11=sc(4*a1sq,pm(pm(y,P1),iG2)); l22=sc(4*a2sq,pm(pm(x,P2),iG2)); l12=sc(12*(g2-E*E)*a12,pm(pm(xy,ad(sc(Gp,x2),sc(Gm,y2),sc(-E,xy))),iG2))
    h1=pm(sc(2,pm(y,ad(sc(2*Gp,x),sc(-E,y)))),iG); h2=pm(sc(2,pm(x,ad(sc(2*Gm,y),sc(-E,x)))),iG)
    ps2=sc(F0/h2[0],h2); ps1=sc(F0/h2[0]*a1sq/a12,h1)
    return l11[1:K+1],l12[1:K+1],l22[:K],ps1[1:K+1],ps2[:K],None
rng=random.Random(3); K=14; out=[]
for t in range(5):
    q=lambda: Fr(rng.randint(1,9),rng.randint(1,6))
    e_,L0,N0,F0=q(),q(),q(),q()*rng.choice([1,-1])
    A=series(e_,L0,N0,F0,K); B=ser_family(e_,L0,N0,F0,K)
    out.append(all(A[i][n]==B[i][n] for i in range(5) for n in range(K)))
print('(b) power series to order',K,'equal for 5 random axis data:',out)
print('time %.1fs'%(time.time()-t0))
V_+=out; V_=[bool(v) for v in V_]; print('ALL OK (%d conditions)'%len(V_) if V_ and all(V_) else 'FAILED'); raise SystemExit(0 if V_ and all(V_) else 1)
