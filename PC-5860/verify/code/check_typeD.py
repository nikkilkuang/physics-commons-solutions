"""Exact (rational arithmetic) checks of the geometric background facts quoted in solution.md:
 (a) extremal Kerr-(A)dS with r0=1, a^2=z, lam=3(1-z)/(3+z): Ric=lam g, double root of Delta_r at r=1, Delta_r''(1)/2=E=z-lam;
     Weyl scalars in the Carter frame: Psi0=Psi1=Psi3=Psi4=0, Psi2=-M/(r-i a x)^3 (up to conjugation), M=(1+z)^2/(3+z);
 (b) near-horizon metric g_NH=2B dv dr-E B r^2 dv^2+(j^2 p0/B)(dphi-k r dv)^2+B dx^2/p0: Ric=lam g; same Weyl scalars at r0=1."""
import sympy as sp
from sympy import Rational as Q, I
def curvature(g,X,pt):
    R4=range(4); ev=lambda e: sp.nsimplify(0) if e==0 else sp.Rational(sp.sympify(e).subs(pt)); d=lambda e,i: sp.diff(e,X[i])
    G=g.applyfunc(ev); Gi=G.inv(); dg=[[[ev(d(g[a,b],c)) for c in R4] for b in R4] for a in R4]
    dd=[[[[ev(d(d(g[a,b],c),e)) for e in R4] for c in R4] for b in R4] for a in R4]
    L=[[[(dg[a][b][c]+dg[a][c][b]-dg[b][c][a])/2 for c in R4] for b in R4] for a in R4]
    def Rm(a,b,c,e): return (dd[a][e][b][c]+dd[b][c][a][e]-dd[a][c][b][e]-dd[b][e][a][c])/2+sum(Gi[p,q]*(L[p][b][c]*L[q][a][e]-L[p][b][e]*L[q][a][c]) for p in R4 for q in R4)
    R=[[[[Rm(a,b,c,e) for e in R4] for c in R4] for b in R4] for a in R4]
    Ric=sp.Matrix(4,4,lambda b,e: sum(Gi[a,c]*R[a][b][c][e] for a in R4 for c in R4)); return G,R,Ric
def psis(G,R,lam,l,n,m):
    R4=range(4); mb=[sp.conjugate(u) for u in m]
    W=lambda a,b,c,e: R[a][b][c][e]-lam/3*(G[a,c]*G[b,e]-G[a,e]*G[b,c])
    C=lambda p,q,r,s: sp.expand(sum(p[a]*q[b]*r[c]*s[e]*W(a,b,c,e) for a in R4 for b in R4 for c in R4 for e in R4 if p[a]!=0 and q[b]!=0 and r[c]!=0 and s[e]!=0))
    dot=lambda p,q: sp.expand(sum(G[a,b]*p[a]*q[b] for a in R4 for b in R4)); N=dot(l,n); Mm=dot(m,mb)
    assert all(dot(p,q)==0 for p,q in ((l,l),(n,n),(m,m),(l,m),(n,m)))
    return [C(l,m,l,m),C(l,n,l,m),sp.simplify(C(l,m,mb,n)/(N*Mm)),C(l,n,mb,n),C(n,mb,n,mb)]      # Psi2 normalised by l.n and m.mbar
def go(w,x0,r_):
    z=w*w; lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; j=(3+z)/(3-z); k=2*w/j; M=(1+z)**2/(3+z); a=w
    t,r,x,f=sp.symbols('t r x f'); X=[t,r,x,f]; pt={r:r_,x:x0}
    S=r**2+z*x**2; Dr=(r**2+z)*(1-lam*r**2/3)-2*M*r; p0=(1-x**2)*(1+q*x**2); Xi=1+q
    assert Dr.subs(r,1)==0 and sp.diff(Dr,r).subs(r,1)==0 and sp.diff(Dr,r,2).subs(r,1)/2==E
    u=sp.Matrix([1,0,0,-a*(1-x**2)/Xi]); y=sp.Matrix([a,0,0,-(r**2+z)/Xi])
    g=-Dr/S*u*u.T+p0/S*y*y.T; g[1,1]+=S/Dr; g[2,2]+=S/p0
    G,R,Ric=curvature(g,X,pt); ok=(Ric==lam*G); D0=Dr.subs(pt); P0=p0.subs(pt)
    V=[r_**2+z,0,0,a*Xi]; l=[V[0]/D0,1,0,V[3]/D0]; n=[V[0]/D0,-1,0,V[3]/D0]; m=[I*a*(1-x0**2)/P0,0,1,I*Xi/P0]
    P=psis(G,R,lam,l,n,m); val=[M/(r_-I*s*w*x0)**3 for s in (1,-1)]; okW=all(P[i]==0 for i in (0,1,3,4)) and any(sp.simplify(P[2]-e*v)==0 for v in val for e in (1,-1))
    B=1+z*x**2; X0=j**2*p0/B; h=sp.Matrix([-k*r,0,0,1]); g=X0*h*h.T; g[0,0]-=E*B*r**2; g[0,1]+=B; g[1,0]+=B; g[2,2]+=B/p0
    G,R,Ric=curvature(g,X,pt); okN=(Ric==lam*G); B0=1+z*x0**2; p=P0/B0
    l=[0,1,0,0]; n=[1,E*r_**2/2,0,k*r_]; m=[0,0,p*j,I]; P=psis(G,R,lam,l,n,m); val=[M/(1-I*s*w*x0)**3 for s in (1,-1)]
    okNW=all(P[i]==0 for i in (0,1,3,4)) and any(sp.simplify(P[2]-e*v)==0 for v in val for e in (1,-1))
    return ok,okW,okN,okNW
if __name__=='__main__':
    for w,x0,r_ in ((Q(4,5),Q(1,3),Q(3,2)),(Q(13,10),Q(-2,5),Q(5,4)),(Q(3,2),Q(1,7),Q(2,3))): print('sqrt(z)=%s: Kerr-(A)dS Ric=lam g %s, type D & Psi2 %s ; near-horizon Ric=lam g %s, type D & Psi2 %s'%((w,)+go(w,x0,r_)),flush=True)
