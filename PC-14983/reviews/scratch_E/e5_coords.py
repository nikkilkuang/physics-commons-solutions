# Independent numerical test of the new coordinates (3.5)-(3.6), of Lemma 11, of the block structure in Prop. 3 (4)
# and of the paragraph "Free separatrices", for a family WITH terms of higher degree whose coefficients depend on alpha.
# Coordinates: X=x/d, Y=y/d^2 (rescaled), field F_beta = v*[c,l] + sum_{15} beta_m M_m + d*(R4 + beta-dependent change of degree 3 part) + d^2 R5.
import numpy as np, sys
from scipy.integrate import solve_ivp
from numpy.polynomial import polynomial as Po
rng = np.random.default_rng(11)
import os
c = np.array(eval(os.environ.get('CC', '[-1., .3, 1.4]'))); l = np.array(eval(os.environ.get('LL', '[3., 1., 4.]'))); d = float(sys.argv[1]) if len(sys.argv) > 1 else .05
NA, NB = 8, 5
def arr(): return np.zeros((NA, NB))
def pmul(p, q):
    r = arr()
    for a in range(NA):
        for b in range(NB):
            if p[a, b]:
                for a2 in range(NA - a):
                    for b2 in range(NB - b):
                        if q[a2, b2]: r[a + a2, b + b2] += p[a, b]*q[a2, b2]
    return r
def par(ci):
    r = arr(); r[0, 1] = 1; r[2, 0] = -ci; return r
def vstar(c, l):
    P, Q = arr(), arr(); x2 = arr(); x2[1, 0] = 2
    for i in range(3):
        j, k = [m for m in range(3) if m != i]
        t = l[i]*pmul(par(c[j]), par(c[k])); P += t; Q += c[i]*pmul(x2, t)
    return P, Q
P0, Q0 = vstar(c, l)
mons = [(0, a, b) for a in range(5) for b in range(3) if a + 2*b - 1 <= 2] + [(1, a, b) for a in range(5) for b in range(3) if a + 2*b - 2 <= 2]
R4 = [arr(), arr()]; R5 = [arr(), arr()]; C3 = {}
for a in range(NA):
    for b in range(NB):
        if a + 2*b == 5: R4[0][a, b] = rng.uniform(-2, 2)
        if a + 2*b == 6: R4[1][a, b] = rng.uniform(-2, 2); R5[0][a, b] = rng.uniform(-2, 2)
        if a + 2*b == 7: R5[1][a, b] = rng.uniform(-2, 2)
        if a + 2*b == 4: C3[(0, a, b)] = rng.uniform(-.3, .3, 15)
        if a + 2*b == 5: C3[(1, a, b)] = rng.uniform(-.3, .3, 15)
def field(beta):
    P, Q = P0 + d*R4[0] + d*d*R5[0], Q0 + d*R4[1] + d*d*R5[1]
    F = [P.copy(), Q.copy()]
    for (k, a, b), v in C3.items(): F[k][a, b] += d*np.dot(v, np.sin(.1*beta))
    for m, (k, a, b) in enumerate(mons): F[k][a, b] += beta[m]
    return F
def dx(p): r = arr(); r[:-1] = p[1:]*np.arange(1, NA)[:, None]; return r
def dy(p): r = arr(); r[:, :-1] = p[:, 1:]*np.arange(1, NB)[None, :]; return r
ev = Po.polyval2d
Gc = lambda t: sum(l[i]*np.prod([t - c[j] for j in range(3) if j != i]) for i in range(3))
AR = np.arange(NA)
def jets(F):          # 15 numbers: 1-jets at p=(0,0), q=(1,0) and e
    P, Q = F
    o = [P[1, 0], P[0, 1], Q[1, 0], Q[0, 1], P[0, 0], Q[0, 0],
         AR @ P[:, 0], P[:, 1].sum(), AR @ Q[:, 0], Q[:, 1].sum(), P[:, 0].sum(), Q[:, 0].sum()]
    s2, s1, s0 = Q[2, 0], -Q[1, 1], Q[0, 2]
    return np.array(o + [s2 + s1*ci + s0*ci**2 + ci*Gc(ci) for ci in c])
J0inv = None
def solve_beta(target, beta):
    global J0inv
    if J0inv is None:
        J0inv = np.linalg.inv(np.array([(jets(field(beta + h)) - jets(field(beta - h)))/2e-4 for h in 1e-4*np.eye(15)]).T)
    for it in range(60):
        r = jets(field(beta)) - target
        st = J0inv @ r; beta = beta - st
        if np.abs(st).max() < 2e-14*(1 + np.abs(beta).max()): break
    return beta
def quad(F, X):       # quadratic part at (X,0): coefficients of XX, XY, YY
    return [np.array([.5*ev(X, 0., dx(dx(p))), ev(X, 0., dx(dy(p))), .5*ev(X, 0., dy(dy(p)))]) for p in F]
def base(F, X, side):  # the triangle of diameter 1 (metric of the original coordinates) in B_p; returns (A21,A22,b1,b2), vertices
    P2, Q2 = quad(F, X)
    # X Q2 - Y P2 = 0 on (1,m)
    cub = np.array([Q2[0], Q2[1] - P2[0], Q2[2] - P2[1], -P2[2]])
    m = np.sort(np.roots(cub[::-1]).real)
    if side == 'p': m = m[::-1]            # slopes -c_1 > -c_2 > -c_3 at p;  c_1<c_2<c_3 at q
    pv = lambda q, t: q[0] + q[1]*t + q[2]*t*t
    r = np.array([pv(P2, m[i])/np.prod([m[i] - m[j] for j in range(3) if j != i]) for i in range(3)])
    # lines Y - m_i X + h_i ;  linear part of first component: sum_i r_i (h_j ell_k + h_k ell_j) = 0
    M = np.zeros((2, 3))
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        M[:, j] += r[i]*np.array([-m[k], 1]); M[:, k] += r[i]*np.array([-m[j], 1])
    h = np.linalg.svd(M)[2][-1]
    def verts(h):
        v = {}
        for i, j in ((0, 1), (0, 2), (1, 2)):
            x = (h[i] - h[j])/(m[i] - m[j]); v[(i, j)] = np.array([x, m[i]*x - h[i]])
        return v
    v = verts(h)
    sgn = np.sign(v[(1, 2)][0] - v[(0, 1)][0])      # p: I=(2,3) right of M=(1,2);  q: I'=(1,2) left of M'=(2,3)
    dist = lambda a, b: np.hypot(a[0] - b[0], d*(a[1] - b[1]))
    L = [dist(v[(0, 1)], v[(1, 2)]), dist(v[(0, 1)], v[(0, 2)]), dist(v[(0, 2)], v[(1, 2)])]
    h = h*sgn/max(L); v = verts(h)
    A2 = np.zeros(2); b = np.zeros(2)
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        A2 += r[i]*m[i]*(h[j]*np.array([-m[k], 1]) + h[k]*np.array([-m[j], 1])); b += r[i]*h[j]*h[k]*np.array([1, m[i]])
    return np.array([A2[0], A2[1], b[0], b[1]]), v, r, np.array(L)/max(L)
class Param:
    def __init__(s, e0):
        s.b0 = solve_beta(np.concatenate([np.zeros(12), e0]), np.zeros(15))
        F = field(s.b0); s.W = {}
        for sd, X in (('p', 0.), ('q', 1.)):
            t, *_ = base(F, X, sd); tan = np.array([t[0], t[1], 2*t[2], 2*t[3]])
            s.W[sd] = np.linalg.svd(tan[None])[2][1:]
    def beta(s, ep, eq, wp, wq, e):
        b = s.b0.copy()
        for it in range(200):
            F = field(b); tg = np.zeros(15)
            for n, (sd, X, ep_, w) in enumerate((('p', 0., ep, wp), ('q', 1., eq, wq))):
                t = base(F, X, sd)[0] + w @ s.W[sd]
                tg[6*n:6*n + 6] = [0, 0, ep_*t[0], ep_*t[1], ep_**2*t[2], ep_**2*t[3]]
            tg[12:] = e
            nb = solve_beta(tg, b); s.tg = tg
            if np.abs(nb - b).max() < 1e-13*(1 + np.abs(nb).max()): return nb
            b = nb
        return b
def code(p):
    out = []
    for b in range(NB):
        t = ''
        for a in range(NA - 1, -1, -1):
            if t: t = '(%s)*x' % t if p[a, b] == 0 else '((%s)*x+%r)' % (t, float(p[a, b]))
            elif p[a, b] != 0: t = repr(float(p[a, b]))
        out.append(t)
    r = ''
    for b in range(NB - 1, -1, -1):
        if r: r = '(%s)*y' % r + ('+' + out[b] if out[b] else '')
        elif out[b]: r = out[b]
    return r or '0.0'
def make(F):
    P, Q = F; D = [dx(P), dy(P), dx(Q), dy(Q)]
    g = {}
    exec('def f2(x,y): return (%s, %s)' % (code(P), code(Q)), g); exec('def j2(x,y): return ((%s, %s), (%s, %s))' % tuple(code(q) for q in D), g)
    f2, j2 = g['f2'], g['j2']
    f = lambda z: np.array(f2(float(z[0]), float(z[1]))); f.raw = f2
    J = lambda z: np.array(j2(float(z[0]), float(z[1])))
    return f, J
from math import comb
SH = np.array([[comb(a, k) for a in range(NA)] for k in range(NA)], float)     # coefficients of p(1+X')
def charts(F, tg):
    Fp = [p.copy() for p in F]; Fq = [SH @ p for p in F]
    for G_, t in ((Fp, tg[:6]), (Fq, tg[6:12])):
        G_[0][1, 0], G_[0][0, 1], G_[1][1, 0], G_[1][0, 1], G_[0][0, 0], G_[1][0, 0] = t
    return Fp, Fq
def saddle(f, J, z):
    for _ in range(50):
        s = np.linalg.solve(J(z), f(z)); z = z - s
        if np.abs(s).max() < 1e-16: break
    w, V = np.linalg.eig(J(z)); w = w.real; V = V.real
    assert w[0]*w[1] < 0
    iu = int(np.argmax(w)); return z, V[:, iu], V[:, 1 - iu], w[iu], w[1 - iu]
def shoot(f, z, dirv, toward, unstable, size, stop, tmax=1e4, rtol=1e-12, atol=1e-15):
    v = dirv/np.linalg.norm(dirv)
    if np.dot(v, toward - z) < 0: v = -v
    z0 = z + v*1e-6*size; sg = 1. if unstable else -1.
    f2 = f.raw
    def rhs(t, y): u, w = f2(float(y[0]), float(y[1])); n = sg/(u*u + w*w)**.5; return (u*n, w*n)
    stop.terminal = True
    s = solve_ivp(rhs, (0, tmax), z0, method='DOP853', rtol=rtol, atol=atol*size if size < 1 else atol, events=stop)
    return s
def all_gaps(F, ep, eq, tg):
    Fp, Fq = charts(F, tg); S = {}
    fp, Jp = make(Fp); fq, Jq = make(Fq)
    _, vp, *_ = base(F, 0., 'p'); _, vq, *_ = base(F, 1., 'q')
    for nm, k in (('M', (0, 1)), ('S1', (0, 2)), ('I', (1, 2))): S[nm] = saddle(fp, Jp, ep*vp[k])
    for nm, k in (("I'", (0, 1)), ('S2', (0, 2)), ("M'", (1, 2))): S[nm] = saddle(fq, Jq, eq*vq[k])     # chart at q
    def side(a, b, eps):
        f = fp if a in ('M', 'S1', 'I') else fq       # gap of a->b on the perpendicular bisector of the segment between the saddles, in the variable zeta
        A, B = S[a][0], S[b][0]; mid = (A + B)/2; t = (B - A)/np.linalg.norm(B - A); n = np.array([-t[1], t[0]])
        ev1 = lambda tt, y: np.dot(y - mid, t)
        u = shoot(f, A, S[a][1], B, True, eps, ev1, 50*eps).y_events[0][0]
        s = shoot(f, B, S[b][2], A, False, eps, ev1, 50*eps).y_events[0][0]
        return np.dot(u - s, n)/eps
    gp = [side('I', 'S1', ep), side('S1', 'M', ep), side('M', 'I', ep)]
    gq = [side("I'", "M'", eq), side("M'", 'S2', eq), side('S2', "I'", eq)]
    half = lambda t, y: y[0] - .5
    halfq = lambda t, y: y[0] + .5
    def D(nmp, nmq, k):        # Delta_k = c-coordinate of the separatrix of the saddle near p minus the one near q, on X=1/2
        far = np.array([.5, -.25*c[k]])
        up = nmp in ('S1', 'I') and k != 1
        z1 = shoot(fp, S[nmp][0], S[nmp][1] if up else S[nmp][2], S[nmp][0] + np.array([1., -c[k]]), up, ep, half).y_events[0][0]
        z2 = shoot(fq, S[nmq][0], S[nmq][2] if up else S[nmq][1], S[nmq][0] + np.array([-1., -c[k]]), not up, eq, halfq).y_events[0][0]
        return (z1[1] - z2[1])/(-.25)
    De = [D('S1', "I'", 0), D('I', "I'", 1), D('I', 'S2', 2)]
    return np.array(gp + gq + De), S, fp, fq
def Delta0(F):                 # limit function Delta(d,e): strip field (2.11), separatrices of the saddles (0,rho_i),(1,sigma_i)
    P, Q = F; Z = np.array([0., -1., 1.]); Z2 = Po.polymul(Z, Z)
    def q(p):
        o = []
        for b in range(NB):
            a = p[:, b]
            if b == 0: a = Po.polydiv(a, Z2)[0]
            elif b == 1: a = Po.polydiv(a, Z)[0]
            else:
                for _ in range(b - 2): a = Po.polymul(a, Z)
            o.append(a)
        return o
    qp, qq = q(P), q(Q)
    e2 = lambda o, X, t: sum(Po.polyval(X, a)*t**b for b, a in enumerate(o))
    def g(y): X, t = y; pz = e2(qp, X, t); return np.array([X*(X - 1)*pz, e2(qq, X, t) - t*(2*X - 1)*pz])
    out = []
    for i in range(3):
        cc = []
        for X0 in (0., 1.):
            t = c[i]
            for _ in range(40):
                h = 1e-6; t -= g((X0, t))[1]*2*h/(g((X0, t + h))[1] - g((X0, t - h))[1])
            h = 1e-6; Jm = np.array([(g((X0 + h, t)) - g((X0 - h, t)))/(2*h), (g((X0, t + h)) - g((X0, t - h)))/(2*h)]).T
            w, V = np.linalg.eig(Jm); k = int(np.argmin(abs(V[1]/np.maximum(abs(V[0]), 1e-300))))   # eigenvector transversal to X=const
            k = int(np.argmax(abs(V[0]))); v = V[:, k]*np.sign(V[0, k])*(1 if X0 == 0 else -1)
            sg = np.sign(w[k]); half = lambda tt, y: y[0] - .5
            half.terminal = True
            def rhs(tt, y): u = g(y); return sg*u/np.linalg.norm(u)
            s = solve_ivp(rhs, (0, 50), np.array([X0, t]) + 1e-6*v, method='DOP853', rtol=1e-12, atol=1e-15, events=half)
            cc.append(s.y_events[0][0][1])
        out.append(cc[0] - cc[1])
    return np.array(out)
if __name__ == '__main__':
    # e_T(d): zero of Delta(d,.)
    e = np.zeros(3)
    fld = lambda e: field(solve_beta(np.concatenate([np.zeros(12), e]), np.zeros(15)))
    for it in range(12):
        r = Delta0(fld(e)); J = np.array([(Delta0(fld(e + h)) - Delta0(fld(e - h)))/2e-4 for h in 1e-4*np.eye(3)]).T
        e = e - np.linalg.solve(J, r)
        if abs(r).max() < 1e-12: break
    print('d=%g  e_T/d=%s  |Delta|=%.1e' % (d, e/d, abs(r).max())); print('dDelta/de =\n', J)
    pr = Param(e); F = field(pr.b0)
    for sd, X in (('p', 0.), ('q', 1.)):
        _, v, r_, L = base(F, X, sd); print(sd, 'residues/l2', r_/r_[1], ' side lengths (on line 2, 1, 3) relative to the longest:', L)
    E9 = np.eye(9); st = 1e-4
    def G(x, ep, eq): return all_gaps(field(pr.beta(ep, eq, x[:3], x[3:6], x[6:])), ep, eq, pr.tg)[0]
    for ep, eq in ((float(sys.argv[2]), float(sys.argv[3])),):
        x0 = np.concatenate([np.zeros(6), e])
        B = lambda x: pr.beta(ep, eq, x[:3], x[3:6], x[6:])
        dB = np.array([(B(x0 + st*h) - B(x0 - st*h))/(2*st) for h in E9]).T
        Jm = np.array([(G(x0 + st*h, ep, eq) - G(x0 - st*h, ep, eq))/(2*st) for h in E9]).T
        g0 = G(x0, ep, eq)
        print('eps=(%g,%g): |dalpha/dw_p|/eps_p=%.2f |dalpha/dw_q|/eps_q=%.2f | value at base: g %.1e Delta %.1e | dgp/dwq %.1e dgp/de %.1e dgq/dwp %.1e dgq/de %.1e | dD/dwp %.1e dD/dwq %.1e |dD/de-dDelta/de| %.1e | sv(dgp/dwp) %s sv(dgq/dwq) %s  sv_min(9x9) %.3f' % (
            ep, eq, abs(dB[:, :3]).max()/ep, abs(dB[:, 3:6]).max()/eq, abs(g0[:6]).max(), abs(g0[6:]).max(), abs(Jm[:3, 3:6]).max(), abs(Jm[:3, 6:]).max(), abs(Jm[3:6, :3]).max(), abs(Jm[3:6, 6:]).max(),
            abs(Jm[6:, :3]).max(), abs(Jm[6:, 3:6]).max(), abs(Jm[6:, 6:] - J).max(), np.round(np.linalg.svd(Jm[:3, :3])[1], 3), np.round(np.linalg.svd(Jm[3:6, 3:6])[1], 3), np.linalg.svd(Jm)[1].min()), flush=True)
        # Newton for the nine gaps = 0
        x = x0.copy()
        for it in range(6):
            g = G(x, ep, eq); x = x - np.linalg.solve(Jm, g)
            if abs(g).max() < 1e-11: break
        print('    point of T\': max gap %.1e, w_p %s w_q %s e-e_T %s' % (abs(G(x, ep, eq)).max(), np.round(x[:3], 5), np.round(x[3:6], 5), x[6:] - e), flush=True)
        # free separatrices: distance to the separatrices of p, q for alpha_T on a large circle
        F1 = field(B(x)); _, S, fp, fq = all_gaps(F1, ep, eq, pr.tg)
        far = lambda t, y: (y[0] - .5)**2 + y[1]**2 - 9.
        farq = lambda t, y: (y[0] + .5)**2 + y[1]**2 - 9.
        lst = [('M', 1, (-1, c[0])), ('M', 0, (-1, c[1])), ('S1', 1, (-1, c[2])), ('S2', 0, (1, c[0])), ("M'", 1, (1, c[1])), ("M'", 0, (1, c[2]))]
        res = []
        for nm, stab, dr in lst:
            z = S[nm][0]; atp = nm in ('M', 'S1')
            s = shoot(fp if atp else fq, z, S[nm][2] if stab else S[nm][1], z + np.array(dr, float), not stab, ep if atp else eq, far if atp else farq, 60.)
            res.append(s.y_events[0][0] + (0 if atp else np.array([1., 0.])) if len(s.y_events[0]) else np.array([np.nan, np.nan]))
        
        # reference: same family at eps=0 (six-saddles), start at distance 1e-3 in the invariant direction
        F0 = field(pr.b0); f0, _ = make(F0); rf = []
        for (nm, stab, dr) in lst:
            X0 = 0. if nm in ('M', 'S1') else 1.
            P2, Q2 = quad(F0, X0); cub = np.array([Q2[0], Q2[1] - P2[0], Q2[2] - P2[1], -P2[2]]); m = np.roots(cub[::-1]).real
            k = np.argmin(abs(m - dr[1]/dr[0])); z0 = np.array([X0, 0.]) + 1e-5*np.array([dr[0], dr[0]*m[k]])
            sg = -1. if stab else 1.; far.terminal = True
            s = solve_ivp(lambda t, y: sg*f0(y)/np.linalg.norm(f0(y)), (0, 60), z0, method='DOP853', rtol=1e-11, atol=1e-14, events=far)
            rf.append(s.y_events[0][0])
        print('    free separatrices, distance on the circle of radius 3 to the separatrices of p,q:', ['%.1e' % np.linalg.norm(a - b) for a, b in zip(res, rf)], flush=True)
