"""Independent local test (reviewer G) of (B0.2) and of Lemma B.7 / 'the other uses' at a pole (exact rational power series).
g=dd^2+h on {d>=0} with a random smooth rotation invariant h, random smooth invariant f with f=T on d=0, N=1.
Formal solution of div(A grad rhobar)=0, odd in t, conormal derivative 0 on d=0.  Checks: polar components of h; f_t=0 and qbar_td=0 on d=0;
the odd formal solution exists; Y=rhobar/b is even in t and positive; alpha=log Y-log|grad rhobar|_qbar vanishes on t=0 and is O(t^2)."""
import random, sympy as sp
from sympy.polys.rings import ring
from sympy import QQ
random.seed(5); K, t, d = ring('t,d', QQ); Nn = 8
def q(): return QQ(random.randint(-9, 9), 10)
def tr(p, n=Nn): return K.from_dict({m: c for m, c in p.items() if m[0]+m[1] <= n})
def mul(a, b, n=Nn): return tr(a*b, n)
def inv(a):
    c = a.coeff(1); e = tr(1-a*(1/c)); s = K(1); p = K(1)
    for _ in range(Nn): p = mul(p, e); s += p
    return s*(1/c)
def sqrt1(a):                                              # a(0)=1
    s = K(1)
    for _ in range(5): s = tr((s+mul(a, inv(s)))*QQ(1, 2))
    return s
T2 = t**2; a = 1+(q()*T2+q()*d+q()*d*T2+q()*d**2)*QQ(1, 3); bb = (q()+q()*T2+q()*d+q()*d*T2)*QQ(1, 3); c = (q()+q()*T2+q()*d+q()*d**2)*QQ(1, 3)
X, Y_, tt, ph, A0, B0, C0 = sp.symbols('X Y tt ph A0 B0 C0'); x, y = tt*sp.cos(ph), tt*sp.sin(ph)
H = A0*sp.eye(2)+B0*sp.Matrix([[x*x, x*y], [x*y, y*y]])+C0*sp.Matrix([[-2*x*y, x*x-y*y], [x*x-y*y, 2*x*y]]); J = sp.Matrix([[sp.cos(ph), -tt*sp.sin(ph)], [sp.sin(ph), tt*sp.cos(ph)]])
P = sp.simplify(J.T*H*J); print('h_tt, h_tphi, h_phiphi =', P[0, 0], ',', P[0, 1], ',', P[1, 1])
Q = tr(a+bb*T2-mul(c*c*T2*T2, inv(a))); f = 1+2*d*(q()+q()*T2+q()*d+q()*d*T2); fd, ft = f.diff(d), f.diff(t)
print('f_t on d=0:', ft.evaluate(d, 0) if hasattr(ft, 'evaluate') else 0)
qdd, qdt, qtt = 1+fd**2, fd*ft, tr(Q+ft**2); det = tr(qdd*qtt-qdt**2); c0 = det.coeff(1); print('det qbar at the pole =', c0)
D = sqrt1(det*(1/c0)); iD = inv(D)                          # A up to the constant factor c0^(1/2)
Add, Adt, Att = mul(qtt, iD), mul(-qdt, iD), mul(qdd, iD)   # A = adj(qbar)/sqrt(det), up to a constant
names = [(i, j) for i in range(1, Nn+1, 2) for j in range(0, Nn+1-i) if (i, j) != (1, 0)]
def ops(p):
    ud, ut = p.diff(d), p.diff(t); F1 = tr(Add*ud+Adt*ut, Nn-1); F2 = tr(Adt*ud+Att*ut, Nn-1); e = tr(F1.diff(d)+F2.diff(t), Nn-2)
    return e, {m: v for m, v in F1.items() if m[1] == 0}
base = ops(t); cols = [ops(t**i*d**j) for i, j in names]; eqk = sorted({m for e, n in cols+[base] for m in e}); nk = sorted({m for e, n in cols+[base] for m in n})
M = sp.Matrix([[sp.Rational(*(lambda v: (v.numerator, v.denominator))(e.get(m, QQ(0)))) for e, n in cols] for m in eqk]+[[sp.Rational(*(lambda v: (v.numerator, v.denominator))(n.get(m, QQ(0)))) for e, n in cols] for m in nk])
b = sp.Matrix([-sp.Rational(base[0].get(m, QQ(0)).numerator, base[0].get(m, QQ(0)).denominator) for m in eqk]+[-sp.Rational(base[1].get(m, QQ(0)).numerator, base[1].get(m, QQ(0)).denominator) for m in nk])
from sympy.polys.matrices import DomainMatrix
aug = DomainMatrix.from_Matrix(M.row_join(b)).convert_to(QQ); rr, piv = aug.rref(); rr = rr.to_Matrix(); n = M.shape[1]
print('formal odd solution with conormal condition exists:', n not in piv, '; unknowns', n, 'rank', len(piv))
sol = [QQ(1, 7)]*n
for k, p in reversed(list(enumerate(piv))): sol[p] = QQ(rr[k, n].p, rr[k, n].q)-sum((QQ(rr[k, j].p, rr[k, j].q)*sol[j] for j in range(p+1, n) if rr[k, j] != 0), QQ(0))
u = t+sum((s*t**i*d**j for s, (i, j) in zip(sol, names)), K(0)); e, nn = ops(u); print('residuals:', [v for v in e.values() if v], [v for v in nn.values() if v])
h1 = K.from_dict({(m[0]-1, m[1]): v for m, v in u.items()}); print('rhobar = t h_1, h_1 even in t:', all(m[0] % 2 == 0 for m in h1), '; h_1(pole) =', h1.coeff(1))
ud, ut = u.diff(d), u.diff(t); gr2 = mul(tr(qtt*ud**2-2*qdt*ud*ut+qdd*ut**2, Nn-1), inv(det), Nn-1)
Y2 = mul(h1*h1, inv(a), Nn-1); ratio = mul(Y2, inv(gr2), Nn-1)      # e^{2 alpha} = Y^2/|grad rhobar|^2
r1 = ratio-1; bad = {m: v for m, v in r1.items() if m[0] == 0 and m[1] <= Nn-1}; odd = {m: v for m, v in r1.items() if m[0] % 2}
print('e^{2 alpha}-1 on t=0 (coefficients of d^j):', bad, '; odd powers of t:', odd, '; coefficient of t^2:', r1.get((2, 0)))
