"""Traces over the vector and symmetric-tensor bundles needed for the evanescent shift: A = a_i J_0i (Killing connection), E = 2 R_{m r n s} on h_{mn} (Euclidean signature,
static vacuum: R_0i0j = -calE_ij, R_ijkl fixed by R_ij=0 in three space dimensions).  tr A^2, tr A^4, tr(A^2 E) in units a^2, a^4, a_i a_j calE_ij."""
import sympy as sp, itertools
a = sp.symbols('a1:4'); e = sp.symbols('e11 e12 e13 e22 e23'); calE = sp.Matrix([[e[0],e[1],e[2]],[e[1],e[3],e[4]],[e[2],e[4],-e[0]-e[3]]])
d3 = lambda i, j: 1 if i == j else 0
def Riem(m,n,r,s):          # Euclidean, sphere has R_{abab}>0
    if m == n or r == s: return 0
    z = [i for i in (m,n,r,s)].count(0)
    if z == 0:              # 3d: R_ijkl from Ricci3_ij = +calE_ij (R_ij = Ric3_ij + R_0i0j = 0)
        i,j,k,l = m-1,n-1,r-1,s-1; return d3(i,k)*calE[j,l]-d3(i,l)*calE[j,k]+d3(j,l)*calE[i,k]-d3(j,k)*calE[i,l]
    if z == 2:
        sg = 1
        if n == 0: m,n = n,m; sg = -sg
        if s == 0: r,s = s,r; sg = -sg
        if m == 0 and r == 0: return -sg*calE[n-1,s-1]
    return 0
Mg = sp.zeros(4)
for i in range(3): Mg[0,i+1] = a[i]; Mg[i+1,0] = -a[i]
pairs = [(i,j) for i in range(4) for j in range(i,4)]; nrm = {p: 1 if p[0] == p[1] else sp.sqrt(2) for p in pairs}
def basis(p): h = sp.zeros(4); h[p[0],p[1]] = h[p[1],p[0]] = 1/(1 if p[0] == p[1] else sp.sqrt(2)); return h
def matrix(op): return sp.Matrix(10, 10, lambda i, j: sum((basis(pairs[i])[m,n]*op(basis(pairs[j]))[m,n]) for m in range(4) for n in range(4)))
Ah = matrix(lambda h: Mg*h-h*Mg)
def Eop(h):
    o = sp.zeros(4)
    for m in range(4):
        for n in range(4): o[m,n] = sum(2*Riem(m,r,n,s)*h[r,s] for r in range(4) for s in range(4))
    return o
Eh = matrix(Eop); a2 = sum(v*v for v in a); aEa = sum(a[i]*a[j]*calE[i,j] for i in range(3) for j in range(3)); E2 = sum(calE[i,j]**2 for i in range(3) for j in range(3))
Ric = sp.Matrix(4,4,lambda m,n: sum(Riem(r,m,r,n) for r in range(4))); print('Ricci =', sp.simplify(Ric).norm())
print('vector: tr A^2 / a^2 =', sp.simplify((Mg*Mg).trace()/a2), '  tr A^4 / a^4 =', sp.simplify((Mg**4).trace()/a2**2))
A2 = Ah*Ah; print('h: tr A^2 / a^2 =', sp.simplify(sp.expand(A2.trace())/a2), '  tr A^4 / a^4 =', sp.factor(sp.expand((A2*A2).trace())/a2**2), ' tr E =', sp.simplify(Eh.trace()), '  tr(A^2E)/(a.calE.a) =', sp.simplify(sp.expand((A2*Eh).trace())/sp.expand(aEa)), '  tr E^2/calE^2 =', sp.simplify(sp.expand((Eh*Eh).trace())/sp.expand(E2)))
Om = lambda m,n: sp.Matrix(4,4,lambda p,q: Riem(p,q,m,n))
O2v = sum((Om(m,n)*Om(m,n)).trace() for m in range(4) for n in range(4)); O2h = 0
for m in range(4):
    for n in range(m+1,4): W = Om(m,n); H = matrix(lambda h: W*h-h*W); O2h += 2*(H*H).trace()
R2 = sum(Riem(*i)**2 for i in itertools.product(range(4), repeat=4)); print('Riem^2/calE^2 =', sp.simplify(sp.expand(R2)/sp.expand(E2)), ' tr Om^2 (vector)/Riem^2 =', sp.simplify(sp.expand(O2v)/sp.expand(R2)), ' (h) =', sp.simplify(sp.expand(O2h)/sp.expand(R2)))
al_h = sp.Rational(10,180)+sp.simplify(sp.expand((Eh*Eh).trace())/sp.expand(R2))/2+sp.simplify(sp.expand(O2h)/sp.expand(R2))/12; al_v = sp.Rational(4,180)+sp.simplify(sp.expand(O2v)/sp.expand(R2))/12
print('alpha_2 = h - 2 vector ghosts =', al_h-2*al_v, ' (212/180 =', sp.Rational(212,180), ');  alpha_1 =', al_v-2*sp.Rational(1,180), ' (-13/180)')
