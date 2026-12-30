"""R2, independent exact checks of Section 5 (and of the lift of Section 2.1).
Brute force 4D curvature (Christoffels -> Ricci -> Einstein) evaluated on random rational 2-jets: all identities to be
tested are algebraic in the 2-jets of the metric functions, so agreement on several random rational jets is a proof up to
probability zero (Schwartz-Zippel).  Nothing is taken from the author's scripts."""
import sympy as sp, random, time
from fractions import Fraction as Q
random.seed(7); t0=time.time()
rq=lambda lo=-5,hi=5: Q(random.randint(lo*7,hi*7),random.randint(3,11))
# ---------- 4D curvature from arrays g, dg[k], ddg[k][l] (index 0=tau)
def matinv(A):
    M=sp.Matrix([[sp.Rational(a.numerator,a.denominator) for a in r] for r in A]).inv()
    return [[Q(int(M[i,j].p),int(M[i,j].q)) for j in range(4)] for i in range(4)]
def curvature(g,dg,ddg):
    n=4; gi=matinv(g)
    # first derivatives of inverse
    dgi=[[[ -sum(gi[i][a]*dg[k][a][b]*gi[b][j] for a in range(n) for b in range(n)) for j in range(n)] for i in range(n)] for k in range(n)]
    L=lambda l,j,k: (dg[k][l][j]+dg[j][l][k]-dg[l][j][k])/2
    dL=lambda m,l,j,k:(ddg[m][k][l][j]+ddg[m][j][l][k]-ddg[m][l][j][k])/2
    G=[[[sum(gi[i][l]*L(l,j,k) for l in range(n)) for k in range(n)] for j in range(n)] for i in range(n)]
    dG=[[[[sum(dgi[m][i][l]*L(l,j,k)+gi[i][l]*dL(m,l,j,k) for l in range(n)) for k in range(n)] for j in range(n)] for i in range(n)] for m in range(n)]
    Ric=[[sum(dG[i][i][j][k]-dG[k][i][j][i]+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n)) for k in range(n)] for j in range(n)]
    R=sum(gi[i][j]*Ric[i][j] for i in range(n) for j in range(n))
    return gi,Ric,R,[[Ric[i][j]-R*g[i][j]/2 for j in range(n)] for i in range(n)]
# ---------- rational 2-jets in 3 variables
class J:
    def __init__(s,f,g,h): s.f,s.g,s.h=Q(f),[Q(a) for a in g],[[Q(a) for a in r] for r in h]
    @staticmethod
    def c(a): return J(a,[0]*3,[[0]*3]*3)
    def __add__(s,o): o=o if isinstance(o,J) else J.c(o); return J(s.f+o.f,[a+b for a,b in zip(s.g,o.g)],[[s.h[i][j]+o.h[i][j] for j in range(3)] for i in range(3)])
    __radd__=__add__
    def __neg__(s): return s*(-1)
    def __sub__(s,o): return s+(o*(-1) if isinstance(o,J) else -o)
    def __rsub__(s,o): return (s*(-1))+o
    def __mul__(s,o):
        o=o if isinstance(o,J) else J.c(o)
        return J(s.f*o.f,[s.f*o.g[i]+o.f*s.g[i] for i in range(3)],[[s.f*o.h[i][j]+o.f*s.h[i][j]+s.g[i]*o.g[j]+s.g[j]*o.g[i] for j in range(3)] for i in range(3)])
    __rmul__=__mul__
    def inv(s): f=1/s.f; return J(f,[-f*f*a for a in s.g],[[-f*f*s.h[i][j]+2*f**3*s.g[i]*s.g[j] for j in range(3)] for i in range(3)])
    def __truediv__(s,o): return s*(o.inv() if isinstance(o,J) else 1/Q(o))
    def __pow__(s,n):
        r=J.c(1)
        for _ in range(abs(n)): r=r*s
        return r if n>=0 else r.inv()
def rj(pos=False): 
    h=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(i,3): h[i][j]=h[j][i]=rq()
    return J(Q(random.randint(5,25),7) if pos else rq(),[rq() for _ in range(3)],h)
def metric_arrays(V,S):
    """V dtau^2 + S_ij dx^i dx^j, V jet, S 3x3 jets"""
    z=J.c(0); g=[[z]*4 for _ in range(4)]; g[0][0]=V
    for i in range(3):
        for j in range(3): g[i+1][j+1]=S[i][j]
    val=[[g[i][j].f for j in range(4)] for i in range(4)]
    dg=[[[Q(0)]*4 for _ in range(4)] for _ in range(4)]; ddg=[[[[Q(0)]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for k in range(3):
        for i in range(4):
            for j in range(4):
                dg[k+1][i][j]=g[i][j].g[k]
                for l in range(3): ddg[k+1][l+1][i][j]=g[i][j].h[k][l]
    return val,dg,ddg
def EinP(V,S):
    val,dg,ddg=metric_arrays(V,S); gi,Ric,R,Ein=curvature(val,dg,ddg)
    return [[Ein[i][j]+3*val[i][j] for j in range(4)] for i in range(4)],Ric,R
dl=lambda i,j:1 if i==j else 0
lap=lambda f:f.h[0][0]+f.h[1][1]+f.h[2][2]
dot=lambda a,b:sum(p*q for p,q in zip(a,b))
def conf(N,u): z=J.c(0); return EinP(N*N,[[u**4 if i==j else z for j in range(3)] for i in range(3)])
ok=True
for _ in range(6):
    N,u=rj(True),rj(True); E,_,_=conf(N,u); P=N*u
    a=[k/u.f for k in u.g]; b=[k/P.f for k in P.g]
    for i in range(3):
        for j in range(3):
            ok&= E[i+1][j+1]==-(u.h[i][j]/u.f+P.h[i][j]/P.f)+3*(a[i]*b[j]+a[j]*b[i])+dl(i,j)*(lap(u)/u.f+lap(P)/P.f-2*dot(a,b)+3*u.f**4)
        ok&= E[0][i+1]==0
    ok&= E[0][0]==N.f**2*(3+4*lap(u)/u.f**5)
print('general formula for (Ein+3g)_ij, (Ein+3g)_tautau, mixed=0:',ok)
# lift: Ric_tautau=-N Delta_h N etc. for a general 3-metric is standard; test through (1.1) trace: done below on g_0
# ---------- outer metric: psi=1+mu_+H, phi=1-mu_-H, H harmonic 2-jet, general point x
ok1=ok2=ok3=ok4=True
for _ in range(6):
    pt=[Q(random.randint(-9,9),13) for _ in range(3)]
    xs=[J(pt[i],[dl(i,k) for k in range(3)],[[0]*3]*3) for i in range(3)]
    r2=xs[0]*xs[0]+xs[1]*xs[1]+xs[2]*xs[2]; Phi=1+r2/4; N0=(1-r2/4)/Phi
    # u^4=psi^4/Phi^2, N=N0 phi/psi : rational
    H=rj(True); H.h[2][2]=-H.h[0][0]-H.h[1][1]; mu=Q(random.randint(1,9),100); c=Q(random.randint(1,9),4)
    mp=mu/(1-mu*c); mm=mu/(1+mu*c); psi=1+mp*H; ph=1-mm*H
    z=J.c(0); S=psi**4/(Phi*Phi); V=(N0*ph/psi)**2
    E,_,_=EinP(V,[[S if i==j else z for j in range(3)] for i in range(3)])
    E0,_,_=EinP(N0*N0,[[(Phi*Phi).inv() if i==j else z for j in range(3)] for i in range(3)]); ok3&=all(E0[i][j]==0 for i in range(4) for j in range(4))
    ap=[k/psi.f for k in psi.g]; bp=[k/ph.f for k in ph.g]
    a0=[-k/(2*Phi.f) for k in Phi.g]; b0=[N0.g[k]/N0.f+a0[k] for k in range(3)]
    F=[[2*mp*mm*((H.f-c)*H.h[i][j]-3*H.g[i]*H.g[j]+dl(i,j)*dot(H.g,H.g))/(ph.f*psi.f) for j in range(3)] for i in range(3)]
    # K: polarisation of -(a a+b b)+3(a b+b a)+delta(|a|^2+|b|^2-2ab) between (ap,bp) and (a0,b0)
    K=[[-(ap[i]*a0[j]+a0[i]*ap[j]+bp[i]*b0[j]+b0[i]*bp[j])+3*(ap[i]*b0[j]+ap[j]*b0[i]+a0[i]*bp[j]+a0[j]*bp[i])
        +dl(i,j)*(2*dot(ap,a0)+2*dot(bp,b0)-2*dot(ap,b0)-2*dot(a0,bp)) for j in range(3)] for i in range(3)]
    for i in range(3):
        for j in range(3): ok1&= E[i+1][j+1]==F[i][j]+K[i][j]+3*dl(i,j)*(psi.f**4-1)/Phi.f**2
    ok2&= E[0][0]==V.f*(3*(1-psi.f**-4)-4*psi.f**-5*Phi.f*dot(psi.g,Phi.g))
    ok4&= mp-mm==2*c*mp*mm
print('5.2(c): E_ij=F+K+3Phi^-2(psi^4-1)delta with the stated F and K bilinear:',ok1,'; E_tautau:',ok2,'; Ein(g0)+3g0=0:',ok3,'; mu_+-mu_-=2c mu_+mu_-:',ok4)
# ---------- purely algebraic identities
x1,x2,x3=x=sp.symbols('x1:4',real=True); r=sp.sqrt(x1**2+x2**2+x3**2); Ha=1/(2*r)
print('one-centre identity:',all(sp.simplify(Ha*sp.diff(Ha,x[i],x[j])-3*sp.diff(Ha,x[i])*sp.diff(Ha,x[j])+(sum(sp.diff(Ha,k)**2 for k in x) if i==j else 0))==0 for i in range(3) for j in range(3)))
mu,c,m,R_=sp.symbols('mu c m R',positive=True); Ha,dH=sp.symbols('H_a dH'); mp=mu/(1-mu*c); mm=mu/(1+mu*c)
A=1/((1-mu*c)**2*(1+R_**2/4)); B=(1-R_**2/4)/(1+R_**2/4)*(1-mu*c)/(1+mu*c)
print('(5.1) <=> A mu = m B:',sp.simplify((A*mu-m*B)*(1-mu*c)**2*(1+R_**2/4)-(mu-m*(1-R_**2/4)*(1-mu*c)**3/(1+mu*c)))==0)
HH=Ha+c+dH; Xp=mu*dH/(1+mu*Ha); Xm=mu*dH/(1-mu*Ha)
print('(5.3):',sp.simplify(1+mp*HH-(1+mu*Ha)*(1+Xp)/(1-mu*c))==0, sp.simplify(1-mm*HH-(1-mu*Ha)*(1-Xm)/(1+mu*c))==0,' X_+ + X_-:',sp.simplify(Xp+Xm-2*mu*dH/(1-mu**2*Ha**2))==0)
print('d_R log N0(R) = -R/(1-R^4/16):',sp.simplify(sp.diff(sp.log((1-R_**2/4)/(1+R_**2/4)),R_)+R_/(1-R_**4/16))==0)
Nq=(1-R_**2/4)/(1+R_**2/4); Pq=1+R_**2/4; N0x,Px=sp.symbols('N0x Phix',positive=True); Nin=B*(1-mu*Ha)/(1+mu*Ha)
print('exact e_tautau:',sp.simplify((N0x*(1-mm*HH)/(1+mp*HH))**2-Nin**2*(N0x/Nq)**2*((1-Xm)/(1+Xp))**2)==0,' exact e_ij:',sp.simplify((1+mp*HH)**4/Px**2-A**2*(1+mu*Ha)**4*(Pq/Px)**2*(1+Xp)**4)==0)
print('time %.1fs'%(time.time()-t0))
