"""Exact (CAS) check of the flat 'force' identity used in the balancing formula.

g_fl = V^2 dtau^2 + |dz|^2.  hhat = first-order Schwarzschild tensor (isotropic gauge) with lapse factor V:
   hhat = (2/r)(-V^2 dtau^2 + |dz|^2).
For k with affine coefficients and a radial cut-off chi (=1 near 0, compact support) the claim is
   I(k) := - int < DEin(chi k), d_3 hhat > V d^3z = -8 pi V^{-1} d_3 k_tautau(0)
for EVERY affine k (all components).  We verify this for a basis of affine k, with chi an unspecified function of r,
by angular integration followed by exact radial integration by parts."""
import sympy as sp, itertools, sys
x=sp.symbols('x1:4',real=True); V=sp.symbols('V',positive=True); r=sp.symbols('r',positive=True)
th,ph=sp.symbols('theta phi',real=True)
R=sp.sqrt(sum(c**2 for c in x)); chi=sp.Function('chi')
def lap(f): return sum(sp.diff(f,c,2) for c in x)
def DEin(kt,h):
    """linearised Einstein tensor at g_fl of k = kt dtau^2 + h_ij; returns (tt, 3x3)"""
    tr=sum(h[i][i] for i in range(3)); v=kt/(2*V)
    DR=sum(sp.diff(h[i][j],x[i],x[j]) for i in range(3) for j in range(3))-lap(tr)
    E=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            ric=sp.Rational(1,2)*(sum(sp.diff(h[k][j],x[k],x[i])+sp.diff(h[k][i],x[k],x[j]) for k in range(3))-lap(h[i][j])-sp.diff(tr,x[i],x[j]))
            E[i][j]=ric-(DR/2 if i==j else 0)-(sp.diff(v,x[i],x[j])-(lap(v) if i==j else 0))/V
    return -V**2*DR/2,E
hh_t=-2*V**2/R; hh=[[ (2/R if i==j else 0) for j in range(3)] for i in range(3)]
# sanity: hhat solves the linearised equations away from 0
a,b=DEin(hh_t,hh); assert sp.simplify(a)==0 and all(sp.simplify(b[i][j])==0 for i in range(3) for j in range(3))
T_t=sp.diff(hh_t,x[2]); T=[[sp.diff(hh[i][j],x[2]) for j in range(3)] for i in range(3)]
sph={x[0]:r*sp.sin(th)*sp.cos(ph),x[1]:r*sp.sin(th)*sp.sin(ph),x[2]:r*sp.cos(th)}
def pairing(kt,h):
    c=chi(R); Et,E=DEin(c*kt,[[c*h[i][j] for j in range(3)] for i in range(3)])
    dens=(Et*T_t/V**4+sum(E[i][j]*T[i][j] for i in range(3) for j in range(3)))*V
    dens=sp.simplify(dens.subs(sph,simultaneous=True).doit())
    ang=sp.integrate(sp.integrate(sp.expand(dens*r**2*sp.sin(th)),(ph,0,2*sp.pi)),(th,0,sp.pi))
    return sp.simplify(ang)
def radial(expr):
    """integrate a(r)chi''+b(r)chi'+c(r)chi over (0,oo), chi=1 near 0, 0 near infinity"""
    f=chi(r); expr=sp.expand(sp.simplify(expr))
    A=expr.coeff(sp.diff(f,r,2)); B=expr.coeff(sp.diff(f,r)); C=sp.simplify(expr-A*sp.diff(f,r,2)-B*sp.diff(f,r))
    A,B,C=map(sp.simplify,(A,B,C))
    # int A chi'' = -int A' chi' ; remaining int (B-A')chi' must have constant coefficient, int chi' = -1; C must vanish
    q=sp.simplify(B-sp.diff(A,r)); assert C==0 and sp.diff(q,r)==0, (A,B,C)
    return sp.simplify(-q)
res={}
mons=[sp.Integer(1),*x]
which=sys.argv[1] if len(sys.argv)>1 else 'all'
for mon in mons:
    if which in('all','tt'):
        res[('tt',mon)]=-radial(pairing(mon,[[0]*3 for _ in range(3)]))
    if which in('all','sp'):
        for i,j in itertools.combinations_with_replacement(range(3),2):
            h=[[0]*3 for _ in range(3)]; h[i][j]=mon; h[j][i]=mon
            res[(f'h{i+1}{j+1}',mon)]=-radial(pairing(0,h))
ok=True
for (c,mon),v in res.items():
    exp=-8*sp.pi/V if (c=='tt' and mon==x[2]) else 0
    good=sp.simplify(v-exp)==0; ok&=good
    print(f'{c:4s} * {str(mon):3s}: I = {v}   expected {exp}   {"OK" if good else "MISMATCH"}')
print('ALL OK' if ok else 'FAILED')
