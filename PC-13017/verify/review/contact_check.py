"""Independent re-derivation of the critical path of the PC-013017 component theorem.

A. Bianchi inputs |W_13| = |x + K da|, |W_23| = |x - K db| on the divergence-free kernel (numerical, exact rank).
B. Direct second-order computation of y*Lap(H) at a critical point on the Bianchi kernel, by high-precision
   finite differences of the spectral function H(W) (no eigenvalue-perturbation formula used), compared with the
   run's reduced quadratic and checked PSD.
C. Symbolic minimisation over x of the reduced quadratic and positivity of P on the contact domain.
D. Sign of the Weitzenbock reaction from Euclidean Schwarzschild.
E. Comparison-width facts w_t(1) > w_* and the small-t gap.
"""
import itertools
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.linalg import null_space

rng = np.random.default_rng(20261226)

# ---------- self-dual basis (|omega|^2 = 2 convention, entries +-1) ----------
def E(i, j):
    m = np.zeros((4, 4)); m[i, j] = 1; m[j, i] = -1; return m
om = [E(0, 1) + E(2, 3), E(0, 2) - E(1, 3), E(0, 3) + E(1, 2)]
# self-duality check with eps_{0123}=+1
eps = np.zeros((4,)*4)
for p in itertools.permutations(range(4)):
    eps[p] = np.linalg.det(np.eye(4)[list(p)])
for w in om:
    star = 0.5*np.einsum('abcd,cd->ab', eps, w)
    assert np.allclose(star, w)
J = [w.T for w in om]           # (J xi)_b = sum_a w_ab xi_a  -> matrix w^T acting on column xi
for i in range(3):
    assert np.allclose(J[i] @ J[i], -np.eye(4))
K = J[0] @ J[1]
print("J1J2 = +J3?", np.allclose(K, J[2]), " = -J3?", np.allclose(K, -J[2]))

# basis of Sym^2_0(R^3), orthonormal in Frobenius norm
basis = [np.diag([1., -1., 0.])/np.sqrt(2), np.diag([1., 1., -2.])/np.sqrt(6)]
for i, j in itertools.combinations(range(3), 2):
    m = np.zeros((3, 3)); m[i, j] = m[j, i] = 1/np.sqrt(2); basis.append(m)
basis = np.array(basis)

# divergence of the 4-tensor W_abcd = 1/2 sum W_ij om_i_ab om_j_cd with nabla_e W_ij = M^e_ij
# (delta W)_bcd = sum_a nabla_a W_abcd ; unknowns: coefficients c[e, beta] (4 x 5)
rows = []
for b, c, d in itertools.product(range(4), repeat=3):
    row = np.zeros((4, 5))
    for e in range(4):
        for beta in range(5):
            Mb = basis[beta]
            val = 0.0
            for i in range(3):
                for j in range(3):
                    val += 0.5*Mb[i, j]*om[i][e, b]*om[j][c, d]
            row[e, beta] = val
    rows.append(row.ravel())
rows = np.array(rows)
rank = np.linalg.matrix_rank(rows, tol=1e-10)
ker = null_space(rows)
print("Bianchi constraint rank", rank, "kernel dim", ker.shape[1])
assert rank == 8 and ker.shape[1] == 12

def jets(cvec):
    co = cvec.reshape(4, 5)
    return np.einsum('eb,bij->eij', co, basis)     # M[e] = nabla_e W

# ---------- A: Bianchi norm identities ----------
worst = 0
for _ in range(2000):
    M = jets(ker @ rng.normal(size=12))
    cov = lambda i, j: M[:, i, j]
    da, db, x, w13, w23 = cov(0, 0), cov(1, 1), cov(0, 1), cov(0, 2), cov(1, 2)
    e1 = abs(np.linalg.norm(w13) - np.linalg.norm(x + K @ da))
    e2 = abs(np.linalg.norm(w23) - np.linalg.norm(x - K @ db))
    worst = max(worst, e1, e2)
print("A. Bianchi identities |W13|=|x+K da|, |W23|=|x-K db|: max abs error over 2000 random kernel jets %.2e" % worst)
assert worst < 1e-12
# and the opposite signs fail generically
M = jets(ker @ rng.normal(size=12))
alt = abs(np.linalg.norm(M[:, 0, 2]) - np.linalg.norm(M[:, 0, 1] - K @ M[:, 0, 0]))
print("   (control: with the sign flipped the identity fails by %.3f)" % alt)

# ---------- B: direct Laplacian of H at a critical point ----------
mp.mp.dps = 60
def Hfun(Wm, d):
    ev = mp.eigsy(Wm, eigvals_only=True)
    ev = sorted([ev[i] for i in range(3)])
    L = -ev[0]
    I = sum(e*e for e in ev)
    s = 2*I/L**2 - 3
    return mp.log(L) + d/(2*(3+d))*mp.log((3+s)/(s-d))

def lapH_quadratic(W0, Mlist, d, h=mp.mpf('1e-18')):
    """sum_e D^2H(W0)[M_e,M_e] by central differences."""
    base = Hfun(W0, d)
    tot = mp.mpf(0)
    for Me in Mlist:
        Mm = mp.matrix(Me.tolist())
        tot += (Hfun(W0 + h*Mm, d) + Hfun(W0 - h*Mm, d) - 2*base)/h**2
    return tot

def lapH_reaction(W0, d, h=mp.mpf('1e-20')):
    R = -6*W0*W0 + 2*sum((W0*W0)[i, i] for i in range(3))*mp.eye(3)
    return (Hfun(W0 + h*R, d) - Hfun(W0 - h*R, d))/(2*h)

c = 0.45
minratio = np.inf
worst_formula = 0
cases = 0
for trial in range(40):
    t = rng.uniform(0.003, 0.97)
    s = t + (1 - t)*rng.uniform(0.0, 0.999)
    r = np.sqrt(s)
    d = t*(1 - c + c*t)
    y = 1 - d/s
    W0n = np.diag([(1 + r)/2, (1 - r)/2, -1.0])
    I0 = np.trace(W0n @ W0n)
    # critical point constraint: dlogL - (1-y) dlogN = 0 for each direction e
    # dL = -M_33, dlogN = <W,M>/I
    crit = []
    for e in range(4):
        row = np.zeros((4, 5))
        for beta in range(5):
            Mb = basis[beta]
            row[e, beta] = -Mb[2, 2] - (1 - y)*np.trace(W0n @ Mb)/I0
        crit.append(row.ravel())
    A = np.vstack([rows, np.array(crit)])
    sub = null_space(A)
    assert sub.shape[1] == 8
    W0 = mp.matrix(W0n.tolist())
    react = y*lapH_reaction(W0, mp.mpf(d))
    react_formula = (s*(9 - s) + 9*y*(1 - s))/(3 + s)
    assert abs(float(react) - react_formula) < 1e-12
    # quadratic form on the 8-dim subspace, via polarisation
    n = sub.shape[1]
    def Q(cv):
        return y*lapH_quadratic(W0, list(jets(sub @ cv)), mp.mpf(d))
    if trial < 12:
        G = np.zeros((n, n))
        diag = [float(Q(np.eye(n)[p])) for p in range(n)]
        for p in range(n):
            G[p, p] = diag[p]
            for q in range(p + 1, n):
                G[p, q] = G[q, p] = (float(Q(np.eye(n)[p] + np.eye(n)[q])) - diag[p] - diag[q])/2
        ev = np.linalg.eigvalsh(G)
        minratio = min(minratio, ev[0]/max(1e-300, ev[-1]))
        # compare with the run's reduced formula on a few random vectors
        for _ in range(3):
            cv = rng.normal(size=n)
            Mj = jets(sub @ cv)
            x = Mj[:, 0, 1]; u = K @ Mj[:, 0, 0]; v = K @ Mj[:, 1, 1]
            dw = np.array([np.trace(W0n @ Mj[e]) for e in range(4)])/I0
            hh = K @ dw
            Dn = u @ u + v @ v + (u + v) @ (u + v) + 2*(x @ x + (x + u) @ (x + u) + (x - v) @ (x - v))
            form = (4*((x + u) @ (x + u)/(3 + r) + (x - v) @ (x - v)/(3 - r)) - (1 - y)*Dn/(I0)
                    + (1 - y)*(1 + y + 2*(3 + s)*y/s)*(hh @ hh))
            direct = float(Q(cv))
            worst_formula = max(worst_formula, abs(direct - form)/max(1.0, abs(form)))
            # also check the linear relations u+v=(1-y)h, r(u-v)=(s+3y)h
            assert np.allclose(u + v, (1 - y)*hh, atol=1e-10)
            assert np.allclose(r*(u - v), (s + 3*y)*hh, atol=1e-10)
        cases += 1
print("B. direct y*Lap(H) reaction equals (s(9-s)+9y(1-s))/(3+s) on 40 random (t,s);")
print("   reduced quadratic matches direct finite-difference Hessian: max rel err %.2e;" % worst_formula)
print("   min eigenvalue / max eigenvalue of the quadratic on Bianchi∩critical (12 cases): %.4e" % minratio)
assert worst_formula < 1e-8 and minratio > -1e-9

# ---------- C: symbolic minimisation ----------
S, Y, Xp, Hs = sp.symbols('s y x h', real=True)
R = sp.sqrt(S)
I = (3 + S)/2
u = (1 - Y + (S + 3*Y)/R)*Hs/2
v = (1 - Y - (S + 3*Y)/R)*Hs/2
# x = x_par * h_hat + x_perp; x_perp only enters via |x|^2 coefficient
Dn = u**2 + v**2 + (u + v)**2 + 2*(Xp**2 + (Xp + u)**2 + (Xp - v)**2)
form = 4*((Xp + u)**2/(3 + R) + (Xp - v)**2/(3 - R)) - (1 - Y)*Dn/I + (1 - Y)*(1 + Y + 2*(3 + S)*Y/S)*Hs**2
pol = sp.Poly(sp.expand(form), Xp)
a2, a1, a0 = pol.all_coeffs()
Kc = (9 - S)*Y - 3*(1 - S)
P = (5*S - 45)*Y**2 + (-3*S**2 - 4*S + 63)*Y + 7*S**2 + 11*S - 18
assert sp.simplify(a2 - 12*Kc/((9 - S)*(3 + S))) == 0
mn = sp.simplify(a0 - a1**2/(4*a2))
assert sp.simplify(mn - Hs**2*Y*(1 - Y)*P/(S*Kc)) == 0
cc = sp.Rational(9, 20)
assert sp.expand(P.subs(Y, 1) - 4*S*(3 + S)) == 0
end = sp.factor(P.subs(Y, cc*(1 - S)))
print("C. |x|^2 coefficient = 12K/((9-s)(3+s)); min over x = y(1-y)P h^2/(sK) [sympy exact];")
print("   P(y=c(1-s)) =", end, "; d2P/dy2 =", sp.diff(P, Y, 2))
assert sp.simplify(end - (1 - S)*(99 + 106*S - 189*S**2)/80) == 0
# K > 0 on domain: K(y=c(1-s)) = (1-s)(c(9-s)-3) > 0
assert sp.factor(Kc.subs(Y, cc*(1 - S))) == sp.factor((1 - S)*(cc*(9 - S) - 3))
# exact positivity of 99+106s-189s^2 on [0,1]: concave, endpoints 99 and 16
print("   99+106s-189s^2 at s=0,1:", 99, 99 + 106 - 189, "(concave) -> P>0 on c(1-s)<=y<=1, 0<s<1")
# brute-force grid sanity check of P>0 and K>0
sg = np.linspace(1e-4, 1 - 1e-4, 400)
Pf = sp.lambdify((S, Y), P); Kf = sp.lambdify((S, Y), Kc)
mnP = min(Pf(si, yi) for si in sg for yi in np.linspace(0.45*(1 - si), 1, 200))
mnK = min(Kf(si, 0.45*(1 - si)) for si in sg)
print("   grid min P = %.3e, min K = %.3e" % (mnP, mnK))
assert mnP > 0 and mnK > 0

# ---------- D: Weitzenbock sign from Euclidean Schwarzschild ----------
r_, m_ = sp.symbols('r m', positive=True)
f = 1 - 2*m_/r_
Iss = 6*m_**2/r_**6          # W = (m/r^3) diag(2,-1,-1) from sectional curvatures 2m/r^3, 2m/r^3, -m/r^3
Jss = 6*m_**3/r_**9
lapI = sp.simplify(sp.diff(r_**2*f*sp.diff(Iss, r_), r_)/r_**2)
for sgn in (+1, -1):
    grad2 = sp.factor((lapI + sgn*12*Jss)/2)
    print("D. Schwarzschild: with Lap I = 2|DW|^2 %s 12J, |DW|^2 = %s ; at bolt r=2m: %s"
          % ('-' if sgn > 0 else '+', grad2, sp.simplify(grad2.subs(r_, 2*m_))))
# the '-' sign (Weitzenbock Lap W = -6W^2+2I, reaction coefficient positive) gives |DW|^2 = 90 m^2 f/r^8 >= 0;
# the '+' sign would make |DW|^2 negative at the bolt.

# ---------- E: comparison width ----------
def wt1(t):
    d = t*(1 - c + c*t)
    return (3*mp.log(4/(3 + t)) + d*mp.log((1 - d)/(t - d)))/(2*(3 + d))
wstar = mp.log(mp.mpf(4)/3)/2
mn = min((wt1(mp.mpf(t)) - wstar)/t for t in np.r_[np.geomspace(1e-8, 0.1, 200), np.linspace(0.1, 0.999999, 400)])
print("E. min over t in (0,1) of (w_t(1)-w_*)/t = %s (claimed >= log(261/256)/8 = %s)"
      % (mp.nstr(mn, 8), mp.nstr(mp.log(mp.mpf(261)/256)/8, 8)))
assert mn > mp.log(mp.mpf(261)/256)/8 - 1e-12
# small-t gap uniformly on [m0,1]
for m0 in (0.01, 0.1, 0.5):
    for t in (1e-3, 1e-5, 1e-7):
        d = t*(1 - c + c*t)
        gap = min((3*np.log((3 + s)/(3 + t)) + d*np.log((s - d)/(t - d)))/(2*(3 + d)) - 0.5*np.log(1 + s/3)
                  for s in np.linspace(m0, 1, 200))
        assert gap > 0, (m0, t, gap)
print("   w_t(s) > w_0(s) on [m0,1] for small t (m0=0.01,0.1,0.5; t=1e-3..1e-7): ok")
print("ALL CHECKS PASSED")
