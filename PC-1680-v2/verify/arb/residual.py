"""Residual of the trial packet u = chi_D phi_N p(y), y_i = sqrt(N w_i) z_i, for A = W_2/N at N = 4096 (Part 5, section 5.7).
e = phi^{-1} A(phi p) - lambda e0 is enclosed on every box by vector Taylor models; ||.||_{L^2(D)} is bounded by sum over boxes sup|e|^2 * (Gaussian mass)."""
import os, sys, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from run_interior import *
from interior import *; import slots
NN = 15
class TV:
    """vector-valued Taylor model: coefficient matrix (15 x NC) and one bound r for the Euclidean norm of the remainder"""
    __slots__ = ('m', 'r')
    def __init__(self, m, r): self.m, self.r = m, r
    def __add__(a, b): return TV(a.m+b.m, (a.r+b.r).upper())
    def left(a, C, normC): return TV(C*a.m, (a.r*normC).upper())
    def colnorms(a):
        m = a.m; return [sum((abs(m[i, q]).upper()**2 for i in range(NN)), arb(0)).sqrt().upper() for q in range(tm.NC)]
    def times(a, s):
        T = [[arb(0)]*tm.NC for _ in range(tm.NC)]
        for q, pr in enumerate(tm.PAIRS):
            for i, j in pr: T[j][q] = s.c[i]
        cn = a.colnorms(); nk = [arb(0)]*tm.NK
        for q, k in enumerate(tm.CLS): nk[k] = nk[k]+cn[q]
        ns = s.norms(); r = arb(0)
        for k, l in tm.HIGH: r = r+ns[k]*nk[l]
        r = r+s.r*(sum(nk, arb(0))+a.r)+a.r*sum(ns, arb(0)); return TV(a.m*arb_mat(T), r.upper())
    def sup(a): return (sum(a.colnorms(), arb(0))+a.r).upper()
CNORM = {k: opnorm(M) for k, M in slots.CONN.items()}; SNORM = {k: opnorm(M) for k, M in slots.SPIN.items()}
def tables(p):
    """p: {(j,k): [15 numbers]} -> coefficient tables (list over slots of arb_mat) of p, D_i p, D_i^2 p with D_i = d/dy_i - y_i"""
    d = max(j+k for j, k in p); n = d+3; T = [[[arb(0)]*n for _ in range(n)] for _ in range(NN)]
    for (j, k), v in p.items():
        for a in range(NN): T[a][j][k] = arb(v[a])
    def D(T, i):
        R = [[[arb(0)]*n for _ in range(n)] for _ in range(NN)]
        for a in range(NN):
            for j in range(n):
                for k in range(n):
                    c = T[a][j][k]
                    if c == 0: continue
                    if i == 0:
                        if j: R[a][j-1][k] += j*c
                        R[a][j+1][k] -= c
                    else:
                        if k: R[a][j][k-1] += k*c
                        R[a][j][k+1] -= c
        return R
    D1, D2 = D(T, 0), D(T, 1); return [[arb_mat(m) for m in Q] for Q in (T, D1, D2, D(D1, 0), D(D2, 1))]
def tv(tabs, yb, hy):
    rows = []; r2 = arb(0); z = arb_mat(1, 1)
    for M in tabs: t = from_table((shifted(M, yb[0], hy[0], yb[1], hy[1]), z)); rows.append(t.c); r2 = r2+t.r*t.r
    return TV(arb_mat(rows), r2.sqrt().upper())
def residual_vector(box, tabs, lam, ell=N):
    """TV of e = phi^{-1} A(phi p) - lambda e0 on the box, and the TVs p, D_i p"""
    s = [(ell*W_[i]).sqrt() for i in (0, 1)]; yb = [s[i]*box.z[i] for i in (0, 1)]; hy = [s[i]*box.h[i] for i in (0, 1)]
    p, d1, d2, d11, d22 = (tv(T, yb, hy) for T in tabs); out = p.times(box.P*arb(ell))
    for i, dd in ((0, d11), (1, d22)): out = out+dd.times(box.Hm[i]*(-W_[i]))
    for k, S in box.S.items(): out = out+p.left(slots.SPIN[k], SNORM[k]).times(S)
    for i, d in ((0, d1), (1, d2)):
        f = (W_[i]/ell).sqrt(); out = out+d.times(box.V[i]*f)
        for (q, a), g in box.Gam[i].items(): out = out+d.left(slots.CONN[a, q], CNORM[a, q]).times(box.Hm[i]*g*(2*f))
    dV, X = box.zeroth(); Z0 = slots.conj(slots.zeroth_sym(dV, X)); R = opnorm(arb_mat([[arb(0, Z0[i, j].rad()) for j in range(NN)] for i in range(NN)])); Zm = arb_mat([[arb(Z0[i, j].mid()) for j in range(NN)] for i in range(NN)])
    out = out+TV((Zm*p.m)*(1/arb(ell)), ((opnorm(Zm)*p.r+R*p.sup())/ell).upper())
    L0 = [[arb(0)]*tm.NC for _ in range(NN)]; L0[0][0] = -lam; return out+TV(arb_mat(L0), arb(0)), p, (d1, d2)
def load_packets(path):
    """archived integer packets: {side: (lambda, {(j,k): coefficients})}"""
    toks = [L.split() for L in open(path) if L.strip() and not L.startswith('#')]; out = {}
    for q in toks:
        if q[0] == 'side': side = int(q[1]); out[side] = (arb(int(q[2]))/arb(2)**40, {})
        else: out[side][1][int(q[0]), int(q[1])] = [arb(int(v))/arb(2)**44 for v in q[2:]]
    return out
SIG = {-1: "0.54", 1: "0.57"}
def res_task(a):
    path, side, row, n = a; lam, p = load_packets(path)[side]; sg = arb(SIG[side]); G = Geo((TSTAR[0]-sg/N).lower(), (TSTAR[1]-sg/N).upper()); T = tables(p); tot = arb(0); cut = arb(0)
    s = [(N*W_[i]).sqrt() for i in (0, 1)]; w0 = [arb("0.15")*L_[i] for i in (0, 1)]; h1, h2 = L_[0]/n, L_[1]/n; big = 1+arb(2)**-60
    for m in range(n):
        z = (-L_[0]+(2*row+1)*h1, -L_[1]+(2*m+1)*h2); b = G.box(z[0], z[1], h1*big, h2*big); e, pv, dv = residual_vector(b, T, lam); mass = arb(1)
        for i, hh in ((0, h1), (1, h2)): mass = mass*((s[i]*(z[i]+hh)).erf()-(s[i]*(z[i]-hh)).erf())/2
        tot = tot+e.sup()**2*mass; c = arb(0)
        for i, q in ((0, abs(2*row+1-n)+1), (1, abs(2*m+1-n)+1)):
            if 100*q > 85*n:                                                      # the box meets |z_i| > .85 l_i, where the cutoff chi_i(z_i) varies
                x1, x2 = arb("1.875")/w0[i], arb("5.7736")/(w0[i]*w0[i]); H = b.Hm[i].rng().upper(); f = s[i]
                Bn = (b.V[i].rng().abs_upper() if hasattr(arb, 'abs_upper') else abs(b.V[i].rng()).upper())+sum(((b.Hm[i]*g*arb(2)).norm()*CNORM[a_, q_] for (q_, a_), g in b.Gam[i].items()), arb(0))
                c = c+(H*(x2*pv.sup()+2*x1*f*dv[i].sup())+x1*Bn*pv.sup())/N
        cut = cut+c**2*mass
    return tot.upper().str(30), cut.upper().str(30)
def residual(path, side, n=48, procs=16):
    with Pool(procs) as pool: R = pool.map(res_task, [(path, side, r, n) for r in range(n)], chunksize=1)
    a, b = (sum((arb(r[q]) for r in R), arb(0)).sqrt().upper() for q in (0, 1)); lam, p = load_packets(path)[side]
    x = [N*W_[i]*(arb("0.48")*L_[i])**2 for i in (0, 1)]; eps = sum((1-z.sqrt().erf() for z in x), arb(0)).sqrt().upper()
    mom = lambda j: arb(0) if j % 2 else arb.fac_ui(j)/(arb(2)**j*arb.fac_ui(j//2))/arb(2)**0                   # E y^j for y ~ N(0,1/2) = (j)!/(4^{j/2} (j/2)!)
    ov = sum((v[0]*mom(j)*mom(k) for (j, k), v in p.items()), arb(0)); n0 = sum((v[0]*w_[0]*mom(j+q)*mom(k+r) for (j, k), v in p.items() for (q, r), w_ in p.items()), arb(0)).sqrt()
    return dict(lam=lam, poly=a, cutoff=b, eps=eps, E=(a+b+abs(lam)*eps).upper(), lcu=(ov-eps*n0).lower())
if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "ring_packets_4096.txt"); n = int(sys.argv[2]) if len(sys.argv) > 2 else 48
    for side in (-1, 1):
        t0 = time.time(); r = residual(path, side, n); print("sigma=%s:" % SIG[side], ", ".join("%s %s" % (k, (dn if k == "lcu" else up)(v, 8)) for k, v in r.items()), "time %.1f" % (time.time()-t0), flush=True)
