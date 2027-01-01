"""Checks for Remark 6 of Section 4.6 (exteriors with rule (b) and a small enclosing area). Usage: check_folded_slice.py [seed]

(i)   development:  -dt^2 + g_t.  A: G_tt, G_ti do not depend on the second t-derivative of g_t, and G_ij depends on it through
      (1/2)(g'' - (tr g'') g); B: with g'' chosen as in the text, G = (8 pi/mu) w x w, and the DEC holds on random causal vectors.
(ii)  folding.  C: the functions u_n of the text on a curved surface: |du_n| < 1, and the area of the graph is small;
      D: explicit folds in Minkowski space (flat analogue of X'): t = f(y) = chi(s) s G(theta), theta = angle from the y_3-axis:
      |df| < 1, area of the surface s = s_0 at most 4 rho^2; E: slices of Minkowski space satisfy R + (tr K)^2 - |K|^2 = 0, and R_g is
      very negative for short folds; F: area of the cap S_{s_0} n Z < 3.3 rho^2.
(iii) barrier.  G: (1+h)^2 - rho^2 < (1 - rho^2/8)^2 for h = rho^2/4, rho <= 1/4; H: the level surfaces of y_3 + |y'|^2/8 have mean
      curvature > 0.49 in flat space for |y'| <= 1/4.
"""
import sys, math
import numpy as np
import sympy as sp

fails = 0
def report(name, ok, info=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    fails += (not ok)

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

# ------------------------------------------------------------------ (i)
def einstein(g, dg, ddg):
    """Einstein tensor from the 2-jet of a metric: dg[a] = d_a g, ddg[a][b] = d_a d_b g."""
    n = len(g)
    gi = np.linalg.inv(g)
    low = np.zeros((n, n, n))                    # low[e,b,c] = Gamma_{e,bc}
    for e in range(n):
        for b in range(n):
            for c in range(n):
                low[e, b, c] = 0.5*(dg[b][e, c]+dg[c][e, b]-dg[e][b, c])
    R = np.zeros((n,)*4)
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    R[a, b, c, d] = 0.5*(ddg[b][c][a, d]+ddg[a][d][b, c]-ddg[a][c][b, d]-ddg[b][d][a, c])
    up = np.einsum('ef,fbc->ebc', gi, low)
    R += np.einsum('ebc,ead->abcd', low, up)-np.einsum('ebd,eac->abcd', low, up)
    Ric = np.einsum('ac,abcd->bd', gi, R)
    return Ric-0.5*np.einsum('ab,ab', gi, Ric)*g, gi

# self-test of the routine: unit 3-sphere times line, -dt^2 + round metric in conformal coordinates 4|dx|^2/(1+|x|^2)^2 at x = 0
g4 = np.diag([-1., 4, 4, 4]); d1 = np.zeros((4, 4, 4)); d2 = np.zeros((4, 4, 4, 4))
for a in range(1, 4):
    d2[a, a] = np.diag([0., -16, -16, -16])
G, _ = einstein(g4, d1, d2)
report('(i) self-test on R x S^3: G_tt = 3, G_ij = -g_ij', np.allclose(G, np.diag([3., -4, -4, -4])))

def sym(scale=1.0, n=3):
    m = rng.normal(size=(n, n))*scale
    return (m+m.T)/2

worstA = worstB = 0.0
dec_ok = True
count = 0
while count < 200:
    g0 = np.eye(3)+0.2*sym()
    if np.linalg.eigvalsh(g0)[0] < 0.3:
        continue
    K = sym()
    dgs = [0.5*sym() for _ in range(3)]
    dK = [0.5*sym() for _ in range(3)]
    ddgs = [[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(i, 3):
            ddgs[i][j] = ddgs[j][i] = sym()
    def jets(gtt):
        g = np.zeros((4, 4)); g[0, 0] = -1; g[1:, 1:] = g0
        d = np.zeros((4, 4, 4)); dd = np.zeros((4, 4, 4, 4))
        d[0, 1:, 1:] = 2*K
        dd[0, 0, 1:, 1:] = gtt
        for i in range(3):
            d[i+1, 1:, 1:] = dgs[i]
            dd[0, i+1, 1:, 1:] = dd[i+1, 0, 1:, 1:] = 2*dK[i]
            for j in range(3):
                dd[i+1, j+1, 1:, 1:] = ddgs[i][j]
        return g, d, dd
    base, _ = einstein(*jets(np.zeros((3, 3))))
    m = sym(3.0)
    test, _ = einstein(*jets(m))
    g0i = np.linalg.inv(g0)
    tr = np.trace(g0i@m)
    pred = np.zeros((4, 4)); pred[1:, 1:] = 0.5*(m-tr*g0)
    scale = 1+np.abs(base).max()+np.abs(test).max()
    worstA = max(worstA, np.abs(test-base-pred).max()/scale)
    # constraints: 2 G_tt = R_g + (tr K)^2 - |K|^2 (R_g from the 3-dimensional jet)
    G3, g3i = einstein(g0, np.array(dgs), np.array(ddgs))
    R3 = -2*np.trace(g3i@G3)
    Ku = g0i@K
    worstA = max(worstA, abs(2*base[0, 0]-(R3+np.trace(Ku)**2-np.trace(Ku@Ku)))/scale)
    # strict DEC by adding a constant to G_tt: change the jet so that R_g becomes large (conformal second derivatives)
    j = base[0, 1:]
    need = 1.05*math.sqrt(j@g0i@j)+0.1
    shift = (need-base[0, 0])*2
    # R changes linearly under ddgs -> ddgs + c*(delta_ij)*g0 : find the slope numerically
    e0 = [[ddgs[i][k].copy() for k in range(3)] for i in range(3)]
    for i in range(3):
        ddgs[i][i] = e0[i][i]+g0
    slope = 2*(einstein(*jets(np.zeros((3, 3))))[0][0, 0]-base[0, 0])
    for i in range(3):
        ddgs[i][i] = e0[i][i]+(shift/slope)*g0
    base, _ = einstein(*jets(np.zeros((3, 3))))
    mu8, j8 = base[0, 0], base[0, 1:]            # 8 pi mu, +-8 pi J
    if not mu8 > math.sqrt(j8@g0i@j8):
        dec_ok = False
        break
    want = np.outer(j8, j8)/mu8
    rhs = want-base[1:, 1:]
    gtt = 2*(rhs-0.5*np.trace(g0i@rhs)*g0)       # inverse of m -> (m - (tr m) g)/2 in dimension 3
    G, gi = einstein(*jets(gtt))
    w = np.concatenate([[mu8], j8])
    worstB = max(worstB, np.abs(G-np.outer(w, w)/mu8).max()/(1+np.abs(G).max()))
    ch = np.linalg.cholesky(g0i)                 # columns: g0-orthonormal frame
    for _ in range(50):
        e = rng.normal(size=3); e = ch@(e/np.linalg.norm(e))*rng.choice([1.0, rng.random()])
        v = np.concatenate([[1.0], e])           # future causal
        q = -gi@(G@v)
        dec_ok &= bool(q[0] > 0 and -q[0]**2+q[1:]@g0@q[1:] < 1e-12*q[0]**2)
    count += 1
report('(i) A: only G_ij sees the second t-derivative, through (g\'\' - (tr g\'\') g)/2; 2 G_tt = R + (tr K)^2 - |K|^2', worstA < 1e-10, f'{worstA:.1e}')
report('(i) B: with the chosen g\'\', G = w x w/(8 pi mu)', worstB < 1e-10, f'{worstB:.1e}')
report('(i) B: DEC on 200 x 50 random causal vectors', dec_ok)

# ------------------------------------------------------------------ (ii)
def step(x):
    x = np.clip(np.asarray(x, float), 0, 1)
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        a = np.where(x > 0, np.exp(-1/np.where(x > 0, x, 1)), 0.0)
        b = np.where(x < 1, np.exp(-1/np.where(x < 1, 1-x, 1)), 0.0)
    return a/(a+b)

xs = np.linspace(0, 1, 400001)
STEP_SLOPE = np.max(np.diff(step(xs)))/(xs[1]-xs[0])          # sup of the derivative of the step (= 2)

def dT(v, kap):
    """T' on one period, v in [0,1): + on a quarter, - on a half, + on a quarter; transitions of length kap at 1/4 and 3/4."""
    v = np.asarray(v, float)
    return 1-2*step((v-(0.25-kap/2))/kap)+2*step((v-(0.75-kap/2))/kap)

def metric(x, y):
    """A curved metric on the unit square (coefficients E, F, G)."""
    return (1+0.3*np.sin(3*x+y), 0.2*np.cos(2*x-3*y), 1.2+0.3*np.cos(x*y+2*y))

for eta, nsq in [(0.05, 64), (0.002, 1600), (0.0002, 16000)]:
    N = 400000
    x, y = rng.random(N), rng.random(N)
    i, k = np.floor(x*nsq), np.floor(y*nsq)
    xc, yc = (i+0.5)/nsq, (k+0.5)/nsq
    E, F, Gm = metric(x, y)
    Ec, Fc, Gc = metric(xc, yc)
    # comparability of |.|_gamma and the constant norm on each small square, tested on random covectors
    p, q = rng.normal(size=N), rng.normal(size=N)
    n1 = np.sqrt((Gm*p*p-2*F*p*q+E*q*q)/(E*Gm-F*F))
    n2 = np.sqrt((Gc*p*p-2*Fc*p*q+Ec*q*q)/(Ec*Gc-Fc*Fc))
    comp = np.max(np.maximum(n1/n2, n2/n1))
    # l_j = c_j*(x - corner), |dl_j|_j = (1+eta)^-2
    cj = (1+eta)**-2/np.sqrt(Gc/(Ec*Gc-Fc*Fc))
    # cutoff beta_j: 1 except within eta/8 (relative) of the sides of the square
    m = eta/8
    def bump(u): return step(u/m)*step((1-u)/m)
    u, v = x*nsq-i, y*nsq-k
    beta = bump(u)*bump(v)
    e = 1e-7*m
    bu = (bump(u+e)-bump(u-e))/(2*e)*bump(v)*nsq
    bv = (bump(v+e)-bump(v-e))/(2*e)*bump(u)*nsq
    n = 1e3*nsq/(m*eta)                                 # large compared with |d beta_j|/eta
    kap = eta/4
    phase = np.mod(n*cj*u/nsq, 1.0)
    Tval = np.interp(phase, [0, 0.25, 0.75, 1], [0, 0.25, -0.25, 0])/n
    ux = beta*dT(phase, kap)*cj+bu*Tval
    uy = bv*Tval
    dA = np.sqrt(E*Gm-F*F)
    norm = np.sqrt((Gm*ux*ux-2*F*ux*uy+E*uy*uy)/(E*Gm-F*F))
    frac = np.mean(dA*np.sqrt(np.clip(1-norm**2, 0, None)))/np.mean(dA)
    bound = math.sqrt(1-(1+eta)**-6)+4*eta
    report(f'(ii) C, eta={eta}: squares small enough, |du_n| < 1, area fraction <= sqrt(1-(1+eta)^-6) + 4 eta',
           comp <= 1+eta and norm.max() < 1 and frac <= bound, f'comparability {comp:.5f}, max|du_n| = {norm.max():.5f}, fraction {frac:.4f} <= {bound:.4f}')

def fold(rho, a_defect, kap):
    """Explicit folds in Minkowski space with support in {1 < s < 1+h}, h = rho^2/4, G = 0 for theta <= arcsin(rho)."""
    th1 = math.asin(rho); th2 = th1/10
    h = rho**2/4
    h1, h2 = 0.1*h, 0.9*h
    s0 = 1+(h1+h2)/2
    a = 1-a_defect
    w = (h2-h1)/8                              # chi rises on [1+h1+w, 1+h1+3w], falls symmetrically, chi = 1 in between
    lin = STEP_SLOPE/(2*w)*(1+h2)+1            # bound for |(chi s)'|
    target = 0.5*math.sqrt(1-a*a)/lin          # |G| has to be below this
    L = math.pi-th1-th2
    n = math.ceil(L/(4*target/a)*1.01)
    p = L/n
    ampl = a*p/4*(1+4*kap)
    grad2 = a*a+(lin*ampl)**2
    v = (np.arange(200000)+0.5)/200000
    mean_root = np.sqrt(1-(a*dT(v, kap))**2).mean()
    cap = 2-math.cos(th1)-math.cos(th2)
    err = p*2+2*kap*p                          # error of averaging over periods, and the two end transitions
    area = 2*math.pi*s0**2*(cap+mean_root*(math.cos(th1)+math.cos(th2))+err)
    return grad2, area, (th1, th2, h1, h2, a, w, n, p)

ratios = []
for rho, d, kap in [(0.25, 1e-8, 1e-5), (0.1, 1e-10, 1e-5), (0.01, 1e-14, 1e-7)]:
    grad2, area, par = fold(rho, d, kap)
    report(f'(ii) D, rho={rho}: |df|^2 < 1 and area <= 4 rho^2', grad2 < 1 and area <= 4*rho**2,
           f'1-|df|^2 >= {1-grad2:.1e}, periods {par[6]}, area/rho^2 = {area/rho**2:.4f}')
# moderate example on random points (G integrated numerically)
rho, kap = 0.25, 0.02
_, _, (th1, th2, h1, h2, a, w, n, p) = fold(rho, 1e-2, kap)
vv = np.linspace(0, 1, 200001)
ps = dT(vv, kap)
G1 = np.concatenate([[0], np.cumsum((ps[1:]+ps[:-1])/2)*(vv[1]-vv[0])])
s = 1+h1+(h2-h1)*rng.random(400000)
v = rng.random(400000)
chi = lambda s: step((s-(1+h1+w))/(2*w))*step((1+h2-w-s)/(2*w))
e = 1e-9
chip = (chi(s+e)-chi(s-e))/(2*e)
df2 = (chi(s)*a*dT(v, kap))**2+((chip*s+chi(s))*a*p*np.interp(v, vv, G1))**2
report('(ii) D: |df| < 1 at 400000 random points', df2.max() < 1 and abs(G1[-1]) < 1e-9, f'max |df|^2 = {df2.max():.6f}')

# E: constraints for t = F(s,theta) in Minkowski space
S, T, P = sp.symbols('s theta phi', positive=True)
Fs = sp.Function('F')(S, T)
co = [S, T, P]
gE = sp.diag(1, S**2, S**2*sp.sin(T)**2)
dF = [sp.diff(Fs, c) for c in co]
g = sp.Matrix(3, 3, lambda i, j: gE[i, j]-dF[i]*dF[j])
def christoffel(m):
    mi = m.inv()
    return [[[sp.Rational(1, 2)*sum(mi[k, l]*(sp.diff(m[l, i], co[j])+sp.diff(m[l, j], co[i])-sp.diff(m[i, j], co[l])) for l in range(3))
              for j in range(3)] for i in range(3)] for k in range(3)]
GE = christoffel(gE)
hess = sp.Matrix(3, 3, lambda i, j: sp.diff(Fs, co[i], co[j])-sum(GE[k][i][j]*dF[k] for k in range(3)))
W2 = 1-sum(gE.inv()[i, i]*dF[i]**2 for i in range(3))
x_, y_ = S-1, T-1
coef = [sp.Rational(int(c), 97) for c in rng.integers(-20, 21, 10)]
mons = [1, x_, y_, x_*x_, x_*y_, y_*y_, x_**3, x_*x_*y_, x_*y_*y_, y_**3]
test = sum(c*m for c, m in zip(coef, mons))/3
gt = g.subs(Fs, test).doit()
Kt = (hess/sp.sqrt(W2)).subs(Fs, test).doit()
pt = {S: sp.Rational(21, 20), T: sp.Rational(11, 10), P: sp.Rational(1, 3)}
Gt = christoffel(gt)
def num(e): return float(sp.N(e.subs(pt), 30))
gi = gt.inv()
R = 0
for i in range(3):
    for j in range(3):
        r = 0
        for k in range(3):
            r += sp.diff(Gt[k][i][j], co[k])-sp.diff(Gt[k][i][k], co[j])
            for l in range(3):
                r += Gt[k][k][l]*Gt[l][i][j]-Gt[k][j][l]*Gt[l][i][k]
        R += gi[i, j]*r
Rnum = num(R)
Kup = gi*Kt
trK, K2 = num(Kup.trace()), num((Kup*Kup).trace())
report('(ii) E: R + (tr K)^2 - |K|^2 = 0 for a random axisymmetric slice', abs(Rnum+trK**2-K2) < 1e-9*(1+abs(Rnum)+trK**2+K2), f'R = {Rnum:.4f}')
def R_fold(G, Gp, Gpp, s, th):
    """R_g = |K|^2 - (tr K)^2 of t = s G(theta) at a point (Hess_st = 0 for this function)."""
    v = [G, s*Gp, 0.0]
    H = np.diag([0.0, s*Gpp+s*G, s*math.sin(th)**2*G+math.sin(th)*math.cos(th)*s*Gp])
    g_ = np.diag([1, s*s, (s*math.sin(th))**2])-np.outer(v, v)
    k = np.linalg.solve(g_, H/math.sqrt(1-G*G-Gp*Gp))
    return np.trace(k@k)-np.trace(k)**2
vals = [R_fold(0.0, 0.5, c, 1.01, 1.0) for c in (1e2, 1e4, 1e6)]
report('(ii) E: R_g -> -infinity for short folds', vals[0] < -1e1 and vals[1] < -1e3 and vals[2] < -1e5, ' '.join(f'{z:.2e}' for z in vals))
# F: the cap {|y'| <= rho, y_3 > 0} of the sphere of radius s_0
worst = max(2*math.pi*s0*(s0-math.sqrt(s0**2-r**2))/r**2 for r in np.linspace(0.01, 0.25, 200) for s0 in np.linspace(1, 1+r**2/4, 20))
report('(ii) F: cap area < 3.3 rho^2', worst < 3.3, f'max ratio {worst:.4f}')

# ------------------------------------------------------------------ (iii)
q = sp.symbols('q', positive=True)             # q = rho^2
diff = sp.expand((1-q/8)**2-((1+q/4)**2-q))
report('(iii) G: (1-rho^2/8)^2 - ((1+h)^2 - rho^2) = rho^2/4 - 3 rho^4/64 > 0', sp.simplify(diff-(q/4-3*q**2/64)) == 0 and float(diff.subs(q, sp.Rational(1, 16))) > 0)
X = sp.symbols('y1:4', real=True)
ph = X[2]+(X[0]**2+X[1]**2)/8
gr = [sp.diff(ph, c) for c in X]
nn = sp.sqrt(sum(c*c for c in gr))
Hlev = sp.simplify(sum(sp.diff(gr[i]/nn, X[i]) for i in range(3)))
t = sp.symbols('t', nonnegative=True)          # t = |y'|^2
Ht = sp.simplify(Hlev.subs({X[0]: sp.sqrt(t), X[1]: 0}))
mono = all(float(sp.diff(Ht, t).subs(t, sp.Rational(c, 320))) < 0 for c in range(0, 21))
report('(iii) H: mean curvature of the level surfaces > 0.49 for |y\'| <= 1/4', mono and float(Ht.subs(t, sp.Rational(1, 16))) > 0.49,
       f'H at |y\'| = 1/4: {float(Ht.subs(t, sp.Rational(1, 16))):.5f}, at 0: {float(Ht.subs(t, 0)):.3f}')
print('failures:', fails)
sys.exit(1 if fails else 0)
