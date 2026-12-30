"""Referee R1: independent verification of (4.5) and (4.6) for symbolic ell and general f = 1-2M/r (M symbolic)."""
import sympy as sp, sys, time
sys.path.insert(0, 'reviews/scratch_R1')
from lin_ein import *
t0 = time.time()
M, ell = sp.symbols('M ell', positive=True)
L = ell*(ell+1)
f = 1 - 2*M/r
g = sp.diag(f, 1/f, r**2, r**2*sp.sin(th)**2)
geo = Geometry(g)
assert geo.ricci() == sp.zeros(4, 4)
Y = sp.Function('Y')(th)
A, B, I, J, G, P, Q, a, b, p = [sp.Function(n)(r) for n in 'A B I J G P Q a b p'.split()]
Yp = sp.diff(Y, th)
# ODE of zonal harmonics
Y2 = -sp.cos(th)/sp.sin(th)*Yp - L*Y
def red(e):
    """replace Y'' , Y''' , Y'''' """
    e = sp.expand(e)
    Y3 = sp.diff(Y2, th)
    Y4 = sp.diff(Y3, th)
    e = e.subs(sp.Derivative(Y, (th, 4)), Y4)
    e = e.subs(sp.Derivative(Y, (th, 3)), Y3)
    e = e.subs(sp.Derivative(Y, (th, 2)), Y2).doit()
    e = e.subs(sp.Derivative(Y, (th, 3)), Y3).subs(sp.Derivative(Y, (th, 2)), Y2).doit()
    e = e.subs(sp.Derivative(Y, (th, 2)), Y2)
    return sp.simplify(e)
sth, cth = sp.sin(th), sp.cos(th)
# Hess_Omega Y for zonal Y ; the components
HY = sp.Matrix([[sp.diff(Y, th, 2), 0], [0, sth*cth*Yp]])
Om = sp.diag(1, sth**2)
# star dY = sin(th) Y' dphi   (orientation sign irrelevant)
sdY = [0, sth*Yp]
# L_{*dY} Omega : nabla_i w_j + nabla_j w_i on S^2, w = sin^1... compute with Christoffels of S^2
G2 = {(0,1,1): -sth*cth, (1,0,1): cth/sth, (1,1,0): cth/sth}
def cov2d(w):
    x2 = (th, ph)
    return sp.Matrix(2, 2, lambda i, j: sp.diff(w[j], x2[i]) - sum(G2.get((c, i, j), 0)*w[c] for c in range(2)))
D2 = cov2d(sdY); LsdY = (D2 + D2.T).applyfunc(sp.simplify)

def k_even(A, B, I, J, G):
    k = sp.zeros(4, 4)
    k[0, 0] = 2*A*Y*f
    k[1, 1] = B*Y/f
    k[1, 2] = k[2, 1] = I*Yp
    ang = r**2*(J*Y*Om + G*HY)
    k[2, 2], k[2, 3], k[3, 2], k[3, 3] = ang[0, 0], ang[0, 1], ang[1, 0], ang[1, 1]
    return k
def k_odd(P, Q):
    k = sp.zeros(4, 4)
    k[1, 3] = k[3, 1] = P*sdY[1]
    ang = r**2*Q*LsdY
    k[2, 2], k[2, 3], k[3, 2], k[3, 3] = ang[0, 0], ang[0, 1], ang[1, 0], ang[1, 1]
    return k

print('--- (4.5): gauge action')
xi = [0, a*Y, b*Yp, 0]
Lx = geo.lie(xi)
fp = sp.diff(f, r)
target = k_even(fp*a/2, 2*f*sp.diff(a, r) + fp*a, a + sp.diff(b, r) - 2*b/r, 2*f*a/r, 2*b/r**2)
print('even gauge residual:', (Lx - target).applyfunc(red))
xio = [0, 0, 0, p*r**2*sdY[1]]
Lxo = geo.lie(xio)
print('odd gauge residual :', (Lxo - k_odd(r**2*sp.diff(p, r), p)).applyfunc(red))

print('--- (4.6): even sector', time.time()-t0)
E = geo.DEin(k_even(A, B, I, J, G), Ric=sp.zeros(4, 4))
Ett = red(E[0, 0]/f/Y)
Err = red(E[1, 1]*f/Y)
Ert = red(E[1, 2]/Yp)
# angular trace-free part: E_ang = r^2( EJ Y Om + EG Hess Y) ; coefficient of HessY trace-free: use  E_thth - E_phph/sin^2 = r^2*EG*(Y''-cot Y')
Etf = red(sp.expand(E[2, 2] - E[3, 3]/sth**2))
Etf = sp.simplify(Etf/ (red(sp.diff(Y, th, 2) - cth/sth*Yp))/r**2)
others = [red(E[0, i]) for i in (1, 2, 3)] + [red(E[1, 3]), red(E[2, 3])]
print('components that must vanish:', others)
print('Y-dependence left in quotients:', [e.has(Y) for e in (Ett, Err, Ert, Etf)])
claim_tt = f*J.diff(r, 2) + (3*f/r + fp/2)*J.diff(r) - (L-2)/(2*r**2)*J - f/r*B.diff(r) - (f/r**2 + fp/r + L/(2*r**2))*B
claim_rr = 2*f/r*A.diff(r) - L/r**2*A + (f/r + fp/2)*J.diff(r) - (L-2)/(2*r**2)*J - (f/r**2 + fp/r)*B
claim_rt = -A.diff(r) + (1/r - fp/(2*f))*A + (1/(2*r) + fp/(4*f))*B - J.diff(r)/2
claim_tf = -(A + B/2)/r**2
zero = {I: 0, G: 0}
def noIG(e): return sp.simplify(e.subs(I, 0).subs(G, 0).doit())
for nm, e, c in (('tt', Ett, claim_tt), ('rr', Err, claim_rr), ('rtheta', Ert, claim_rt), ('tf', Etf, claim_tf)):
    e0 = noIG(e)
    print(nm, 'residual E - claim :', sp.simplify(e0 - c))
    print('    I,G terms:', sp.simplify(sp.expand(e - e0)))
print('--- (4.6): odd sector', time.time()-t0)
Eo = geo.DEin(k_odd(P, Q), Ric=sp.zeros(4, 4))
Ers = red(Eo[1, 3]/(sth*Yp))
print('E_r* =', sp.factor(Ers), ' residual:', sp.simplify(Ers - (L-2)/(2*r**2)*(P - r**2*Q.diff(r))))
Eang = sp.simplify(red(Eo[2, 3])/red(LsdY[0, 1]))
print('E_odd,ang =', sp.simplify(Eang))
print('remaining odd comps', [red(Eo[i, j]) for (i, j) in ((0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(2,2),(3,3))])
print('time', time.time()-t0)
