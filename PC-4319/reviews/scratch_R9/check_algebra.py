"""Algebra used in review R9 (credits). Run: python -I check_algebra.py
(a) ODE for l>=2 even in the text  <=>  LR1 (B.5a)
(b) l=1 family in the text = LR1's A = C (R-2)^(-2)
(c) LR1 (6.5) d^3=(m_+ + m_-) with equal masses <=> R^3 = sigma m, sigma=1/4
(d) LR1 leading map D - D^-2 (total mass variables) = s - s^-2 for two equal holes
(e) LR1 equal-mass variables B(D)=D/2-D^-2 (2.13): same zero as in the text
(f) Dias et al. central configuration equation (equal masses, ell=1) => R^3 = sigma m
    for polygons and the five Platonic solids
(g) explicit regular solution of LR1 (B.5c): (u^2-1) P_l''(u) solves (B.5a)
(h) Ric(n,n) = 3 - K_S on a totally geodesic level set, R=6
"""
import itertools
import sympy as sp

r, L, s, m, u, R, D = sp.symbols('r L s m u R D', positive=True)
Bf = sp.Function('B')
f = 1 - 2/r

# (a)
text_ode = f/r**2*sp.diff(r**2*f*sp.diff(Bf(r), r), r) - (L*f/r**2 + sp.diff(f, r)**2)*Bf(r)
lr1_ode = sp.diff(r*(r-2)*sp.diff(Bf(r), r), r) - (L + 4/(r*(r-2)))*Bf(r)
print('(a) text ODE - (f/r^2)*LR1 ODE =', sp.simplify(sp.expand(text_ode - f/r**2*lr1_ode)))

# (b) gauge field b0=r^2/(r-2), a0=2b0/r-b0' of the text: A = f' a0/2, I=0, J=0
b0 = r**2/(r-2)
a0 = sp.simplify(2*b0/r - sp.diff(b0, r))
A = sp.simplify(sp.diff(f, r)*a0/2)
J = sp.simplify(2*f*a0/r - 2*b0/r**2)
print('(b) a0 =', sp.factor(a0), ' A =', sp.factor(A), ' J =', J)

# (c)
sigma2 = sp.Rational(1, 2)*1/sp.Integer(2)   # sum over the other hole of 1/(2|p_a-p_b|), |p_a-p_b|=2
sol = sp.solve(sp.Eq((2*R)**3, 2*m), R)
print('(c) sigma for two antipodal points =', sigma2, '; R^3 =', sp.simplify(sol[0]**3))

# (d) total mass m_tot = 2m, eps_tot = (2m)^(1/3); D_tot = d/eps_tot, d = 2 s (m/4)^(1/3)
Dtot = sp.simplify(2*s*(m/4)**sp.Rational(1, 3)/(2*m)**sp.Rational(1, 3))
print('(d) D_tot =', sp.simplify(Dtot))

# (e) equal mass variables: eps=(m)^(1/3), D=d/eps = 2 s 4^(-1/3); B(D)=D/2-D^-2
De = 2*s*sp.Rational(1, 4)**sp.Rational(1, 3)
Be = De/2 - De**-2
print('(e) B(D)/(s - s^-2) =', sp.simplify(Be/(s - s**-2)), '=', sp.N(sp.simplify(Be/(s - s**-2))))

# (f)
def check(points, name):
    """points: exact vectors of equal length, normalised to 1"""
    pts = [sp.Matrix(p) for p in points]
    nrm = sp.sqrt(sp.nsimplify(pts[0].dot(pts[0])))
    P = [p/nrm for p in pts]
    a = P[0]
    sig = 0
    force = sp.zeros(3, 1)
    for b in P[1:]:
        dvec = a - b
        dist = sp.sqrt(sp.expand(dvec.dot(dvec)))
        sig += 1/(2*dist)
        force += dvec/dist**3
    # x_a = sum m (x_a-x_b)/|..|^3 with x=R p: R p_a = m/R^2 force => R^3 p_a = m force
    diff = [sp.N(c, 30) for c in (force - sig*a)]
    print('(f)', name, 'n =', len(P), 'sigma =', sp.N(sig, 12), ' |force - sigma p_a| =',
          sp.N(sp.sqrt(sum(c**2 for c in diff)), 5))

for n in (3, 4, 5, 6, 7):
    check([(sp.cos(2*sp.pi*k/n), sp.sin(2*sp.pi*k/n), 0) for k in range(n)], f'{n}-gon')
ph = (1 + sp.sqrt(5))/2
tet = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
cube = list(itertools.product((1, -1), repeat=3))
ico = []
for e1 in (1, -1):
    for e2 in (1, -1):
        ico += [(0, e1, e2*ph), (e1, e2*ph, 0), (e2*ph, 0, e1)]
dod = list(cube)
for e1 in (1, -1):
    for e2 in (1, -1):
        dod += [(0, e1/ph, e2*ph), (e1/ph, e2*ph, 0), (e2*ph, 0, e1/ph)]
for nm, pts in (('tetrahedron', tet), ('octahedron', octa), ('cube', cube),
                ('icosahedron', ico), ('dodecahedron', dod)):
    check(pts, nm)

# (g)
ok = []
for l in range(2, 9):
    Pl = sp.legendre(l, u)
    H = (u**2 - 1)*sp.diff(Pl, u, 2)
    # R = u+1: R(R-2) = u^2-1
    ok.append(sp.simplify(sp.expand(sp.diff((u**2-1)*sp.diff(H, u), u)*(u**2-1)
                                    - (l*(l+1)*(u**2-1) + 4)*H)))
print('(g) residuals l=2..8:', ok)

# (h) Gauss equation, II=0: 2K_S = Rscal - 2 Ric(n,n); trace of (1.1) with Lambda=3: Rscal = 2*3
K, Ricnn = sp.symbols('K Ricnn')
print('(h) Ric(n,n) =', sp.solve(sp.Eq(2*K, 6 - 2*Ricnn), Ricnn)[0])
