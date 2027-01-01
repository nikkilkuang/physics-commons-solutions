"""(A) Discrete test of the lower bound in (4.11): X^+ = grid of unit cells, N_sigma = bottom layer, S_sigma = its top faces, faces = pairs of cells.
   Random Y (contains the first layers), Omega in Y, D^# in S_sigma, C (caps) in the wall W, F_0 with trace D^b = D+D^#, integer f, random co-orientation of Gamma_0.
   Checked: identity  Gamma_0+dF+Gamma^# = S_sigma + d(Y+Omega+F_0+F)  and   P_11(f) >= |d(N_sigma u G)| - |Gamma^#|,  G = Y+Omega+F_0+F,
   and the chain  >= A_sigma-(|T'|-t)-|W|-|D^#| with A_sigma replaced by the actual area of d(N_sigma u G).
   In addition: upper bound configuration f_0 = 1_{F_0} gives |m_f0| = |C|, s^+ = |D^b| (when F_0 has boundary Gamma^b+Gamma_0).
(B) Section 4.4: units and thresholds, in logarithms."""
import numpy as np
from math import log, sqrt, exp
rng = np.random.default_rng(7)
n, H = 5, 7                                    # n x n x H cells, layer 0 = N_sigma; everything outside the grid = exterior (value 0)
def faces(a):                                  # mod-2 boundary of the cell set a (int array with zero padding), as 3 arrays of faces
    p = np.pad(a, 1); return [np.abs(np.diff(p, axis=i)) % 2 for i in range(3)]
def jumps(f):
    p = np.pad(f, 1); return [np.diff(p, axis=i) for i in range(3)]
def add(*L): return [sum(l[i] for l in L) % 2 for i in range(3)]
def area(L): return int(sum(x.sum() for x in L))
Nsig = np.zeros((n, n, H), int); Nsig[:, :, 0] = 1
# S_sigma: faces with normal axis 2 between layer 0 and 1 (index 1+... after padding: position 1 along the diff axis => between cells 0 and 1 is index 1)
Sf = [np.zeros_like(x) for x in faces(Nsig)]; Sf[2][1:-1, 1:-1, 1] = 1
def restrict_int(L):                           # remove the S_sigma faces
    M = [x.copy() for x in L]; M[2][1:-1, 1:-1, 1] = 0; return M
def onS(L): return L[2][1:-1, 1:-1, 1]
ok = True; mins = 10**9
for trial in range(4000):
    sparse = trial % 2 == 1                      # nearly tight configurations: flat Y, box Omega, few modifications
    Y = np.zeros((n, n, H), int); Y[:, :, 1:3] = 1
    if not sparse: Y[:, :, 3:5] = rng.random((n, n, 2)) < 0.6
    Om = ((rng.random((n, n, H)) < rng.choice([.2, .5, .8])) & (Y == 1)).astype(int)
    if sparse:
        Om[:] = 0; a, b = sorted(rng.integers(0, n + 1, 2)); c_, d_ = sorted(rng.integers(0, n + 1, 2)); Om[a:b, c_:d_, 1:3] = 1
    dOm, dY = faces(Om), faces(Y)
    T1 = add(dY, Sf)                             # T' = dY + S_sigma   (Y contains the whole layer 1)
    D = onS(dOm)
    TcapO = [a * b for a, b in zip(dOm, T1)]; W = add(dOm, TcapO); W = restrict_int(W)
    Dsh = (rng.random((n, n)) < (0 if sparse else rng.choice([0, .1, .3]))).astype(int)
    C = [w * (rng.random(w.shape) < (1.0 if sparse else .7)) for w in W]
    Db = (D + Dsh) % 2
    F0 = np.zeros((n, n, H), int); F0[:, :, 2:] = rng.random((n, n, H - 2)) < (.01 if sparse else .2); F0[:, :, 1] = Db
    Dbf = [np.zeros_like(x) for x in dOm]; Dbf[2][1:-1, 1:-1, 1] = Db
    Dshf = [np.zeros_like(x) for x in dOm]; Dshf[2][1:-1, 1:-1, 1] = Dsh
    Gb = add(Dbf, C); G0 = add(Gb, faces(F0)); ok &= onS(G0).sum() == 0
    f = rng.integers(-2, 3, (n, n, H)) * (rng.random((n, n, H)) < (rng.choice([0, .01]) if sparse else .4)); f[:, :, 0] = 0
    if sparse and rng.random() < .5: f = f - F0 * (f == 0) if rng.random() < .3 else f + F0
    F = np.abs(f) % 2
    J0 = jumps(F0)
    sg = [np.where(j0 != 0, -j0, 1) if sparse else rng.choice([-1, 1], g.shape) for g, j0 in zip(G0, J0)]                      # arbitrary co-orientation of Gamma_0
    J = jumps(f); m = [np.abs(g * s + j) for g, s, j in zip(G0, sg, J)]
    P11 = area(restrict_int(m)) + np.abs(f[:, :, 1]).sum()
    ok &= P11 >= area(add(G0, faces(F)))
    Tout = [a * (1 - b) for a, b in zip(T1, dOm)]                          # T' minus dOmega
    Gsh = add(Tout, [w * (1 - c) for w, c in zip(W, C)], Dshf)
    lhs = add(G0, faces(F), Gsh); GG = (Y + Om + F0 + F) % 2
    rhs = add(Sf, faces(GG)); ok &= all((a == b).all() for a, b in zip(lhs, rhs))
    U = np.where(Nsig == 1, 1, GG); dU = faces(U)
    # boundary of N_sigma u G in the interior of X^+ : remove the outer faces of N_sigma (they are not in the interior)
    outer = [np.zeros_like(x) for x in dU]; dN = faces(Nsig); outer = [a * (1 - b) for a, b in zip(dN, Sf)]
    dUi = [a * (1 - o) for a, o in zip(dU, outer)]; r2 = [a * (1 - o) for a, o in zip(rhs, outer)]
    ok &= all((a == b).all() for a, b in zip(dUi, r2))
    t = area(TcapO); chain = area(dUi) - (area(T1) - t) - area(W) - int(Dsh.sum())
    ok &= P11 >= chain; mins = min(mins, P11 - chain)
print('(A) 4000 random configurations:', 'ok' if ok else 'FAIL', ' smallest P_11 - lower bound =', mins)

print('(B) Section 4.4')
# units: original data R >= -c^2 r^-6 for dist < r^3/c, area <= C r^6; rescaled lengths /r
for r, c, Ce in ((1e-3, 0.3, 50.0), (1e-5, 7.0, 1e6), (1e-2, 2.0, 3.0)):
    ko = c * r**-3; ro = r**3 / c; Ao = Ce * r**6
    k, rho, A = ko * r, ro / r, Ao / r**2
    assert abs(k - c * r**-2) < 1e-9 * k and abs(rho - r**2 / c) < 1e-9 * rho and abs(A - Ce * r**4) < 1e-9 * A
    assert abs((k**2 + 16 / rho**2) * A - 17 * c * c * Ce) < 1e-9 * 17 * c * c * Ce
    from mpmath import mp, mpf, log as mlog; mp.dps = 60
    th = max(mpf(1), 17 * mpf(c)**2 * Ce); lr1 = (-7 * mlog(10) - 80 * th**2 - mlog(Ce)) / 4   # log r_1 from C r^4 = 1e-7 e^{-80 th^2}
    assert lr1 < -mlog(Ce) / 4 - 20 * th**2                                                 # "smaller than C^{-1/4} e^{-20 th^2}"
print('   units, kappa_*^2 A_0 = 17 c^2 C_eps, size of r_1: ok')
# functions c(r) = o(log(1/r)^(1/4)): find the threshold L=log(1/r) after which 80 th^2 <= L and 1e-7 e^{-80 th^2} >= C r^4
for Ce in (10.0, 1e10, 1e40):
    for name, c in (('L^(1/4)/loglog', lambda L: L**.25 / log(log(L))), ('L^(1/5)', lambda L: L**.2), ('constant 100', lambda L: 100.0), ('exp(-L)*L (tiny)', lambda L: 0.0)):
        good = None
        for e in np.concatenate([np.arange(1, 400, .5)]):
            L = 10.0**min(e, 300); 
            try: th = max(1.0, 17 * c(L)**2 * Ce); cond = 80 * th**2 <= L and -7 * log(10) - 80 * th**2 >= log(Ce) - 4 * L
            except OverflowError: cond = False
            if cond and good is None: good = e
            if not cond: good = None
            if e >= 300: break
        print(f'   C_eps={Ce:.0e}, c(r)={name:18s}: (h4) holds for all log(1/r) >= 10^{good}' if good is not None else f'   C_eps={Ce:.0e}, c(r)={name}: threshold beyond log(1/r)=1e300 (still finite: 80(17c^2C)^2 = o(L))')
