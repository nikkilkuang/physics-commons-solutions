"""Independent evaluation (explicit Cartesian components, truncated power series, exact angular averages) of
  <N sqrt(g) a_2>  at order m^3E^2 for the static 4D metric with background parameters possibly shifted off shell.
Used (i) to predict the 1/eps pole of the scalar loop for an off-shell background, (ii) to confirm <N sqrt(g) E4> = 0 on shell.
Everything at d=3.  E_ij = E*diag(-1,-1,2)/sqrt(6) (E_ijE_ij=E^2; rotational averages make the choice irrelevant)."""
import sympy as sp, itertools
from functools import lru_cache
m,E,t = sp.symbols('m E t'); X = sp.symbols('x1:4'); r = sp.Symbol('r', positive=True)
s6 = sp.sqrt(6)
def build(par):
    """returns U, gamma_ij as dict of (n,k)->expression in x and r (r=|x|); derivative d_i r = x_i/r"""
    Eij = sp.diag(-1,-1,2)/s6
    y = [sum(Eij[i,j]*X[j] for j in range(3)) for i in range(3)]; Exx = sum(X[i]*y[i] for i in range(3))
    U = {(1,0): -1/r, (0,1): Exx/2, (2,1): par['u21']*Exx/r**2, (1,2): par['u12']*r**3, (3,0): par.get('u30',-sp.Rational(1,12))/r**3}
    d_ = lambda i,j: 1 if i==j else 0
    G = {(0,0): sp.eye(3), (2,0): sp.Matrix(3,3,lambda i,j: par['h20']*d_(i,j)/r**2), (0,2): sp.Matrix(3,3,lambda i,j: par['h02']*r**4*d_(i,j)),
         (1,1): sp.Matrix(3,3,lambda i,j: (par['b']*(X[i]*y[j]+X[j]*y[i])+par['e']*r**2*Eij[i,j])/r),
         (2,2): sp.Matrix(3,3,lambda i,j: par['h22']*r**2*d_(i,j))}
    return U, G
def D(f,i): return sp.diff(f,X[i])+sp.diff(f,r)*X[i]/r
class S:
    """bigraded series truncated at (3,2)"""
    def __init__(s, c): s.c = {k: v for k,v in c.items() if k[0]<=3 and k[1]<=2 and v != 0}
    def __add__(a,b):
        b = b if isinstance(b,S) else S({(0,0): sp.sympify(b)}); o = dict(a.c)
        for k,v in b.c.items(): o[k] = o.get(k,0)+v
        return S(o)
    __radd__ = __add__
    def __neg__(a): return S({k:-v for k,v in a.c.items()})
    def __sub__(a,b): return a+(-b if isinstance(b,S) else -sp.sympify(b))
    def __mul__(a,b):
        if not isinstance(b,S): return S({k: v*b for k,v in a.c.items()})
        o = {}
        for k,v in a.c.items():
            for l,w in b.c.items():
                q = (k[0]+l[0],k[1]+l[1])
                if q[0]<=3 and q[1]<=2: o[q] = o.get(q,0)+v*w
        return S({k: sp.expand(v) for k,v in o.items()})
    __rmul__ = __mul__
    def d(a,i): return S({k: sp.expand(D(v,i)) for k,v in a.c.items()})
def sexp(U,n):
    P = S({(0,0): sp.Integer(1)}); tot = P
    for j in range(1,6): P = P*(U*sp.Rational(n,j)) if False else P*(U*sp.nsimplify(n))*sp.Rational(1,j); tot = tot+P
    return tot
rng = range(3)
def geometry(par):
    Uc, Gc = build(par); U = S(Uc)
    g = [[S({k: M[i,j] for k,M in Gc.items()}) for j in rng] for i in rng]
    h = [[g[i][j]-(1 if i==j else 0) for j in rng] for i in rng]
    # inverse: 1 - h + h^2
    mm = lambda A,B: [[sum((A[i][k]*B[k][j] for k in rng), S({})) for j in rng] for i in rng]
    h2 = mm(h,h)
    gi = [[(h2[i][j]-h[i][j])+(1 if i==j else 0) for j in rng] for i in rng]
    tr = sum((h[i][i] for i in rng), S({})); tr2 = sum((h2[i][i] for i in rng), S({}))
    sg = tr*sp.Rational(1,2)+tr*tr*sp.Rational(1,8)-tr2*sp.Rational(1,4)+1
    Gam = [[[sum((gi[k][l]*(g[l][i].d(j)+g[l][j].d(i)-g[i][j].d(l)) for l in rng), S({}))*sp.Rational(1,2) for j in rng] for i in rng] for k in rng]
    dGam = lambda l,k,i,j: Gam[k][i][j].d(l)
    Ric = [[None]*3 for _ in rng]
    for i in rng:
        for j in range(i,3):
            e = S({})
            for k in rng:
                e = e+dGam(k,k,i,j)-dGam(j,k,i,k)
                for l in rng: e = e+Gam[k][k][l]*Gam[l][i][j]-Gam[k][j][l]*Gam[l][i][k]
            Ric[i][j] = Ric[j][i] = e
    dU = [U.d(i) for i in rng]
    ddU = [[dU[j].d(i)-sum((Gam[k][i][j]*dU[k] for k in rng), S({})) for j in rng] for i in rng]
    tr_ = lambda A: sum((gi[i][j]*A[i][j] for i in rng for j in rng), S({}))
    dU2 = tr_([[dU[i]*dU[j] for j in rng] for i in rng]); LU = tr_(ddU)
    return U, g, gi, sg, Ric, dU, ddU, dU2, LU, tr_
def avg(expr):
    """average over the sphere of a polynomial in x times powers of r"""
    p = sp.Poly(sp.expand(expr), *X); tot = 0
    df = lambda n: sp.factorial2(n-1) if n>0 else 1
    for (a,b,c), co in p.terms():
        if a%2 or b%2 or c%2: continue
        n = a+b+c; tot += co*r**n*df(a)*df(b)*df(c)/sp.factorial2(n+1)
    return sp.simplify(tot)
def invariants(par):
    U,g,gi,sg,Ric,dU,ddU,dU2,LU,tr_ = geometry(par)
    # spatial metric gs = e^{-2U} gamma ; N=e^U ; N sqrt(gs) = e^{-2U} sqrt(gamma)
    Rs = [[Ric[i][j]+ddU[i][j]+dU[i]*dU[j]+g[i][j]*(LU-dU2) for j in rng] for i in rng]
    # nabla_i nabla_j N / N in metric gs: ddU+dU dU - (conformal connection): Gamma(gs)^k_ij = Gamma - (d^k_i U_j + d^k_j U_i - g_ij U^k)
    NN = [[ddU[i][j]+dU[i]*dU[j]+dU[i]*dU[j]*2-g[i][j]*dU2 for j in rng] for i in rng]
    up = lambda A,B: sum((gi[i][k]*gi[j][l]*A[i][j]*B[k][l] for i in rng for j in rng for k in rng for l in rng), S({}))
    # all traces with gs^{-1} = e^{2U} gamma^{-1}
    trR = tr_(Rs); trN = tr_(NN); R2 = up(Rs,Rs); N2 = up(NN,NN); RN = up(Rs,NN)
    Riem2 = R2*4-trR*trR+N2*4                       # 3D: Riem^2 = 4 Ric^2 - R^2 ; plus 4 |ddN/N|^2
    Ric2 = R2-RN*2+N2+trN*trN
    R4 = trR-trN*2
    w = sexp(U,-2)*sexp(U,4)*sg                      # N sqrt(gs) * (e^{2U})^2
    out = {'Riem2': w*Riem2, 'Ric2': w*Ric2, 'R2': w*(R4*R4)}
    return {k: avg(v.c.get((3,2),0)) for k,v in out.items()}
if __name__ == '__main__':
    import sys
    R = sp.Rational
    def onshell(e): return dict(e=e, b=(e+4)/2, h20=-R(1,2), h02=-R(1,60), u21=(2*e+3)/4, u12=(20*e+27)/120, h22=-(5*e**2+80*e+72)/120)
    for e in (R(0), R(1)):
        print('on shell e =', e, invariants(onshell(e)))
    p = onshell(R(0)); p['b'] += R(1,3); print('b -> b+1/3 :', invariants(p))
    p = onshell(R(0)); p['b'] += R(2,3); print('b -> b+2/3 :', invariants(p))
    p = onshell(R(0)); p['h20'] += R(1,3); p['u12'] += R(1,5); print('h20+1/3, u12+1/5 :', invariants(p))
