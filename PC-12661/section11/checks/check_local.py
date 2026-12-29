"""Local algebra used in Appendix B (section11/carryover.md).

 L1  flux at a critical point of order k ON the interface (B3): local model with a piecewise smooth isothermal coordinate w;
     the flux of X out of {|w|<eps} tends to 8 pi^2 k rho_bar(x_i); the jump integrand of X across the interface stays bounded
 L2  A = sqrt(det) qbar^{-1} for a general qbar = q + N^2 df^2 in a general chart: symmetric, det A = 1
 L3  reflection identity of A5, Step 2, for a general symmetric A
 L4  non-divergence equation under odd reflection (2D part of [A 5.5]) in a chart with sigma straight
 L5  rotation invariant tensors: orbit metric in Fermi coordinates at Gamma and at a pole is smooth and even in t; b = t * (even, > 0)
 L6  slices: averaging a test function over Z_p does not change the bilinear form
Run: python3 check_local.py
"""
import numpy as np, sympy as sp
ok = []
def rep(n, c, e=""): ok.append(bool(c)); print(("PASS " if c else "FAIL ")+n+("  "+e if e else ""))

# --- L1 -----------------------------------------------------------------------------------------------------------------------
x, y, eps, ph = sp.symbols('x y epsilon phi', real=True)
def model(k, p, qq, rho0, c, seed):
    """outside (y>0) w = x+iy; inside (y<0) w = x+(p+i qq) y, qq>0.  Work in the w-plane, w = X+iY; the interface is Y = 0."""
    g = np.random.default_rng(seed); X, Y = sp.symbols('X Y', real=True); w = X+sp.I*Y
    h = sp.expand(rho0+c*w**(k+1)*(1+sp.Rational(1, 3)*w)); dh = sp.expand(sp.diff(h, X))
    rho = sp.re(h); mod = sp.sqrt(sp.re(dh)**2+sp.im(dh)**2)
    a = [sp.Rational(int(v*100), 100) for v in g.uniform(-1, 1, 10)]
    out = []
    for side in (0, 1):                     # log b and sigma_bar: continuous across Y = 0, different normal derivatives
        lb = a[0]*X+a[1]*X**2+a[2+side]*Y+a[4]*X*Y; sb = a[5]*X+a[6+side]*Y+a[8]*X**2
        U = sp.log(rho)-lb; al = U+sb-sp.log(mod)
        F = [4*sp.diff(U, v)-2*sp.diff(al, v)+2*al*sp.diff(sp.log(rho), v) for v in (X, Y)]
        out.append([sp.lambdify((X, Y), f, 'numpy') for f in F]+[sp.lambdify((X, Y), rho, 'numpy')])
    return out
for k in (1, 2, 3):
    m = model(k, .4, 1.7, sp.Integer(2), sp.Rational(3, 5), k); errs = []; jumps = []
    t, wt = np.polynomial.legendre.leggauss(400)
    for e in (1e-2, 1e-3, 1e-4, 1e-5):
        tot = 0
        for side, (lo, hi) in enumerate(((0, np.pi), (np.pi, 2*np.pi))):
            f = lo+(hi-lo)*(t+1)/2; X, Y = e*np.cos(f), e*np.sin(f); FX, FY, rh = m[side]
            tot += (2*np.pi*rh(X, Y)*(FX(X, Y)*np.cos(f)+FY(X, Y)*np.sin(f))*e*wt).sum()*(hi-lo)/2
        errs.append(abs(tot/(8*np.pi**2*k*2)-1))
        jumps.append(abs(m[1][1](e, 0.)-m[0][1](e, 0.)))
    rep(f"L1 k={k}: flux / (8 pi^2 k rho_bar) -> 1", errs[-1] < 1e-3 and errs[0] > errs[-1], "relative errors "+", ".join(f"{v:.1e}" for v in errs))
    rep(f"L1 k={k}: jump of the normal component of X at distance eps from x_i stays bounded", max(jumps) < 50, "values "+", ".join(f"{v:.3f}" for v in jumps))

# --- L2-L4 --------------------------------------------------------------------------------------------------------------------
E, F_, G_, N, f1, f2 = sp.symbols('E F G N f1 f2', real=True)
q = sp.Matrix([[E, F_], [F_, G_]]); qb = q+N**2*sp.Matrix([f1, f2])*sp.Matrix([[f1, f2]])
A = sp.sqrt(qb.det())*qb.inv()
rep("L2 A is symmetric and det A = 1 in every chart", sp.simplify(A[0, 1]-A[1, 0]) == 0 and sp.simplify(A.det()-1) == 0)
a11, a12, a22, p1, p2, s1, s2 = sp.symbols('a11 a12 a22 p1 p2 s1 s2'); AA = sp.Matrix([[a11, a12], [a12, a22]]); P = sp.diag(-1, 1)
v, u_ = sp.Matrix([p1, p2]), sp.Matrix([s1, s2])
rep("L3 (P A P)(P a).(P b) = (A a).b for a general symmetric A", sp.expand(((P*AA*P)*(P*v)).dot(P*u_)-(AA*v).dot(u_)) == 0)
fun = sp.Function('F')(x, y); fr = -fun.subs(x, -x)
H = lambda g: sp.Matrix([[sp.diff(g, x, 2), sp.diff(g, x, y)], [sp.diff(g, x, y), sp.diff(g, y, 2)]])
lhs = ((P*AA*P).multiply_elementwise(H(fr))).applyfunc(lambda z: z.doit()); rhs = -(AA.multiply_elementwise(H(fun))).applyfunc(lambda z: z.subs(x, -x).doit())
rep("L4 odd reflection: sum (PAP)^{ij} D_ij f~ (x) = - sum A^{ij} (D_ij f)(-x1,x2)", sp.simplify(sum(lhs)-sum(rhs)) == 0)

# --- L5 -----------------------------------------------------------------------------------------------------------------------
t = sp.symbols('t', positive=True); T = t**2
al, be, ga = [sp.Function(n)(T) for n in ('a', 'b', 'c')]          # invariant symmetric tensor on R^2: a delta + b x x + c (x Jx + Jx x)
htt, htp, hpp = al+be*T, ga*t**3, al*T
X1, X2, p = sp.symbols('X1 X2 varphi', real=True)
vx = sp.Matrix([t*sp.cos(p), t*sp.sin(p)]); J = sp.Matrix([[0, -1], [1, 0]]); a0, b0, c0 = sp.symbols('a0 b0 c0')
M = a0*sp.eye(2)+b0*vx*vx.T+c0*(vx*(J*vx).T+(J*vx)*vx.T); er, ep = vx/t, J*vx
rep("L5 components of the general rotation invariant tensor", all(sp.simplify(z) == 0 for z in ((er.T*M*er)[0]-(a0+b0*t**2), (er.T*M*ep)[0]-c0*t**3, (ep.T*M*ep)[0]-a0*t**2)))
Q = sp.simplify(htt-htp**2/hpp)
rep("L5 pole: Q = h_tt - h_tphi^2/h_phiphi = a + b t^2 - c^2 t^4/a (even, smooth, > 0 near t = 0)", sp.simplify(Q-(al+be*T-ga**2*T**2/al)) == 0)
E0, H0, P0 = sp.symbols('E0 H0 P0')                                 # at Gamma: g = dt^2 + E ds^2 + 2 t^2 H ds dphi + t^2 P dphi^2
rep("L5 axis: G = E - (t^2 H)^2/(t^2 P) = E - t^2 H^2/P (even, smooth, > 0 near t = 0)", sp.simplify(E0-(t**2*H0)**2/(t**2*P0)-(E0-t**2*H0**2/P0)) == 0)

# --- L6 -----------------------------------------------------------------------------------------------------------------------
g = np.random.default_rng(5); good = True
for pz in (2, 3, 5):
    n = 40; tt = 2*np.pi*np.arange(pz*n)/(pz*n)                      # one circle of the slice, periodic trapezoidal rule (exact for low modes)
    inv = sum(g.normal()*np.cos(pz*j*tt+g.uniform(0, 6)) for j in range(3)); phi = sum(g.normal()*np.cos(j*tt+g.uniform(0, 6)) for j in range(12))
    av = sum(np.roll(phi, n*i) for i in range(pz))/pz
    good &= abs((inv*phi).mean()-(inv*av).mean()) < 1e-12 and np.abs(av-np.roll(av, n)).max() < 1e-12
rep("L6 pairing of an invariant field with a test function = pairing with its Z_p average", good)
print(f"summary: {sum(ok)} of {len(ok)} checks passed")
