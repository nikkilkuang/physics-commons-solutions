"""Section 14 (triples with infinitely many isometries).      usage: python3 check_axisymmetric.py      (about 90 s)
A  exact arithmetic: power-series solutions of the equations (14.1) on the orbit space, h = e^{2f}(dx^2+dy^2), u = e^a, v = e^c, without further symmetry.  Unknowns are determined by
   Lap a = -|da|^2-da.dc-Lam e^{2f}, the same for c, Lap f = da.dc (flat Laplacians), and by the trace-free equation of (14.1) on the line y = 0; it must then hold everywhere (checked).
   Checked: (14.1), (14.3)-(14.7), (14.7') as identities of power series up to order 3 for 6 random solutions; two deliberately wrong versions must fail.
B  Schwarzschild-de Sitter: Pi and its derivative (sympy).
C  the 15 numerical lens-space solutions of Section 10.4 (Lam = 1): e > 0, rho <= 1, (14.7), (14.8), Pi >= max u^2, Pi2 >= Pi2(o) for the dual function Pi2 = Pi' of (14.7'), the only critical point of u and of v = |J| in the interior is the
   centre o, all critical points of v on horizon sides and of u on axis sides are of type - (K < 0 there), kappa_i > max u, and K < 0 everywhere except at o (Proposition 14.1).
D  Proposition 14.2, (K4) => (K3): the two formulas (14.14) for a conformal Killing field on generic metrics that are not conformally flat; the restriction of L_Y P to a horizon with arbitrary metric, which gives (14.14'); Y = r sqrt(V) d_r on Schwarzschild-de Sitter (exact; uses check_horizon.py).
E  Corollary 9.3: the expansions (14.15), (14.16) at a horizon with arbitrary metric (exact, four random 4-jets; a wrong coefficient must fail), and the C-metrics (exact, two examples): double Ricci eigenvalue, (Hess r)_0 = 0 on the horizon, curvature of the optical metric g/u^2 (at one rational point).
   (The orders of the error terms in (14.15) and |grad u|^2 are tested by check_horizon.py.)
   Part E tests the expansions which are used in the proof of (b) and (c); the C-metrics only illustrate Remark (1) after the proof.
F  Corollary 9.3 (b): the algebra of the integrability condition for conformal Killing-Yano 2-forms (100 random cases, floating point), and the Killing-Yano 2-form of Schwarzschild-de Sitter (sympy).
G  Corollary 9.3 (e): the Codazzi and Gauss equations for an umbilic surface on which u and its normal derivative are constant (arbitrary metric), the spheres r = const of Schwarzschild-de Sitter, the hemisphere (sympy).
H  Proposition 14.2, last statement (conformal Killing fields that are not Killing fields): the equations on a horizon in both cases; Corollary 14.3: the field r d_l on the double of Schwarzschild-de Sitter (sympy)."""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
from fractions import Fraction as Fr
import random, sys, numpy as np
D = 7
class S:                                                                                      # power series in x, y, truncated at total degree D
    __slots__ = ('c',)
    def __init__(s, c=None): s.c = {k: v for k, v in (c or {}).items() if v != 0 and k[0]+k[1] <= D}
    def __add__(s, o):
        o = o if isinstance(o, S) else S({(0, 0): Fr(o)}); r = dict(s.c)
        for k, v in o.c.items(): r[k] = r.get(k, 0)+v
        return S(r)
    __radd__ = __add__
    def __neg__(s): return S({k: -v for k, v in s.c.items()})
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, S): return S({k: v*Fr(o) for k, v in s.c.items()})
        r = {}
        for (i, j), v in s.c.items():
            for (k, l), w in o.c.items():
                if i+j+k+l <= D: r[(i+k, j+l)] = r.get((i+k, j+l), 0)+v*w
        return S(r)
    __rmul__ = __mul__
    def inv(s):
        a0 = s.c[(0, 0)]; t = -(s*(1/a0))+1; r = p = S({(0, 0): Fr(1)})
        for _ in range(D): p = p*t; r = r+p
        return r*(1/a0)
    def dx(s): return S({(i-1, j): i*v for (i, j), v in s.c.items() if i})
    def dy(s): return S({(i, j-1): j*v for (i, j), v in s.c.items() if j})
    def zero(s, d): return all(k[0]+k[1] > d for k in s.c)
def exp0(s):
    r = p = S({(0, 0): Fr(1)})
    for n in range(1, D+1): p = p*s*Fr(1, n); r = r+p
    return r
def solution(seed, Lam):
    rg = random.Random(seed); rnd = lambda: Fr(rg.randint(-9, 9), rg.randint(3, 9)); X = lambda k: S({(i, 0): rnd() for i in range(k, 6)})
    a0, a1, c0, c1 = X(1), X(0), X(1), X(0); f0 = f1 = S(); H = Fr(1, 2)                         # a, a_y, c, c_y on y = 0
    ax, cx = a0.dx(), c0.dx()
    for _ in range(D+2):                                                                      # the equation 2 f_z (a_z+c_z) = a_zz+a_z^2+c_zz+c_z^2 on y = 0: an ODE for f
        ex = exp0(f0+f0)*Lam; m = ax*cx+a1*c1; ayy = -ax.dx()-ax*ax-a1*a1-m-ex; cyy = -cx.dx()-cx*cx-c1*c1-m-ex
        R = (ax.dx()-ayy+cx.dx()-cyy+ax*ax-a1*a1+cx*cx-c1*c1)*Fr(1, 4); I = -(a1.dx()+c1.dx()+ax*a1+cx*c1)*H; P, Q = ax+cx, -(a1+c1); N = (P*P+Q*Q).inv()
        fx = (R*P+I*Q)*N*2; f1 = (I*P-R*Q)*N*(-2); f0 = S({(i+1, 0): v/(i+1) for (i, _), v in fx.c.items()})
    up = lambda s: S({(i, 1): v for (i, _), v in s.c.items()}); a, c, f = a0+up(a1), c0+up(c1), f0+up(f1)
    for j in range(D-1):                                                                      # evolution in y
        ax, ay, cx, cy = a.dx(), a.dy(), c.dx(), c.dy(); m = ax*cx+ay*cy; ex = exp0(f+f)*Lam
        g = lambda r: S({(i, j+2): v/((j+1)*(j+2)) for (i, l), v in r.c.items() if l == j})
        a, c, f = a+g(-a.dx().dx()-ax*ax-ay*ay-m-ex), c+g(-c.dx().dx()-cx*cx-cy*cy-m-ex), f+g(-f.dx().dx()+m)
    return a, c, f
def identities(a, c, f, Lam, wrong=0):
    d = lambda s: (s.dx(), s.dy()); e2 = exp0(-(f+f)); p, q, df = d(a), d(c), d(f); dot = lambda s, t: e2*(s[0]*t[0]+s[1]*t[1]); lap = lambda s: e2*(s.dx().dx()+s.dy().dy()); H = Fr(1, 2)
    def ten(s):                                                                               # Hess(e^s)/e^s, components xx, xy, yy
        x, y = d(s); return x.dx()-df[0]*x+df[1]*y+x*x, x.dy()-df[0]*y-df[1]*x+x*y, y.dy()+df[0]*x-df[1]*y+y*y
    A, C = ten(a), ten(c); K = -dot(p, q); B = ((A[0]-A[2])*H, A[1]); e = Fr(Lam)/3-K; P, Q = (p[0]+q[0], p[1]+q[1]), (q[0]-p[0], q[1]-p[1]); app = lambda w: (e2*(B[0]*w[0]+B[1]*w[1]), e2*(B[1]*w[0]-B[0]*w[1]))
    BQ, BP, de = app(Q), app(P), d(e); r = {}
    r['(14.1)'] = [A[0]-A[2]+C[0]-C[2], A[1]+C[1], K+lap(f), e2*(A[0]+A[2])-K+Lam, e2*(C[0]+C[2])-K+Lam]
    r['(14.3)'] = [de[i]+e*P[i]*Fr(3, 2)-BQ[i] for i in (0, 1)]+[e2*(B[0].dx()+B[1].dy())-e*Q[0]*Fr(3, 4)+BP[0]*H, e2*(B[1].dx()-B[0].dy())-e*Q[1]*Fr(3, 4)+BP[1]*H]
    b2 = e2*e2*(B[0]*B[0]+B[1]*B[1]); r['(14.4)'] = [lap(e)+3*dot(P, de)-(4+(wrong == 1))*Lam*e+3*e*e+4*b2]
    r2 = 4*b2*(9*e*e).inv(); Y = Fr(3, 4)*dot(P, P)+Lam; ei = e.inv(); dl = (de[0]*ei, de[1]*ei); r['(14.5)'] = [lap(e)*ei-dot(dl, dl)-3*K-3*(1-r2)*Y]
    ri = r2.inv(); dr = d(r2); lr = (dr[0]*ri*H, dr[1]*ri*H); r['(14.6)'] = [(lap(r2)*ri-dot(dr, dr)*ri*ri)*H+Fr(3, 2)*e*b2.inv()*dot(BQ, lr)-(1-ri)*(e+(9*r2-1)*Y*Fr(1, 3))]
    u2 = exp0(a+a); Pi = u2*(dot(p, p)+Lam-(2+(wrong == 2))*K); dP = d(Pi); Aq = (e2*(A[0]*q[0]+A[1]*q[1]), e2*(A[1]*q[0]+A[2]*q[1])); r['(14.7)'] = [dP[i]-2*u2*(Aq[i]+K*q[i]) for i in (0, 1)]
    v2 = exp0(c+c); dP2 = d(v2*(dot(q, q)+Lam-2*K)); Cp = (e2*(C[0]*p[0]+C[1]*p[1]), e2*(C[1]*p[0]+C[2]*p[1])); r["(14.7')"] = [dP2[i]-2*v2*(Cp[i]+K*p[i]) for i in (0, 1)]
    return [k for k, v in r.items() if not all(t.zero(3) for t in v)], float(r2.c[(0, 0)]), float(e.c[(0, 0)])
def part_A():
    ok = True
    for seed in range(1, 7):
        Lam = Fr(1+seed % 3); s = solution(seed, Lam); bad, r2, e = identities(*s, Lam); w1, w2 = identities(*s, Lam, 1)[0], identities(*s, Lam, 2)[0]; ok &= not bad and w1 == ['(14.4)'] and w2 == ['(14.7)']
        print('A  solution %d: Lam=%s, rho(0)^2=%.3f, e(0)=%.3f; identities that fail: %s; wrong versions detected: %s' % (seed, Lam, r2, e, bad or 'none', w1 == ['(14.4)'] and w2 == ['(14.7)']))
    return ok
def part_B():
    import sympy as sp
    r, m, L = sp.symbols('r m Lam', positive=True); V = 1-2*m/r-L*r**2/3; u = sp.sqrt(V); K = -sp.diff(V, r)/(2*r); Pi = V*sp.diff(u, r)**2+(L-2*K)*V
    ok = sp.simplify(Pi-(L/3+2*m/r**3-2*m*L/r-3*m**2/r**4)) == 0 and sp.simplify(sp.diff(Pi, r)+6*m/r**4*V) == 0; print('B  SdS: Pi = Lam/3+2m/r^3-2mLam/r-3m^2/r^4, dPi/dr = -(6m/r^4)V:', ok); return ok
def fields(i, z):
    import check_index as c
    P, u, v, f = c.jets(i, z); e2 = np.exp(-2*f(0, 0)); U, V = u(0, 0), v(0, 0); ux, uy, vx, vy, fx, fy = u(1, 0), u(0, 1), v(1, 0), v(0, 1), f(1, 0), f(0, 1); K = -e2*(f(2, 0)+f(0, 2)); e = 1/3-K
    Axx, Axy, Ayy = (u(2, 0)-fx*ux+fy*uy)/U, (u(1, 1)-fx*uy-fy*ux)/U, (u(0, 2)+fx*ux-fy*uy)/U; b = e2*np.hypot((Axx-Ayy)/2, Axy); qx, qy = vx/V, vy/V
    # grad Pi by direct differentiation (third derivatives of f), compared with (14.7)
    lf = lambda k: f(2+k[0], k[1])+f(k[0], 2+k[1]); Kx, Ky = [-e2*(lf(k)-2*fk*lf((0, 0))) for k, fk in (((1, 0), fx), ((0, 1), fy))]
    dux, duy = 2*U*(Axx*ux+Axy*uy)*e2, 2*U*(Axy*ux+Ayy*uy)*e2; Px, Py = dux+2*(1-2*K)*U*ux-2*Kx*U*U, duy+2*(1-2*K)*U*uy-2*Ky*U*U; Rx, Ry = 2*U*U*(e2*(Axx*qx+Axy*qy)+K*qx), 2*U*U*(e2*(Axy*qx+Ayy*qy)+K*qy)
    return dict(P=P, U=U, V=V, K=K, e=e, rho=2*b/(3*e), Pi=e2*(ux*ux+uy*uy)+(1-2*K)*U*U, Pi2=e2*(vx*vx+vy*vy)+(1-2*K)*V*V, res=np.hypot(Px-Rx, Py-Ry)/(np.hypot(dux, duy)+np.hypot(2*(1-2*K)*U*ux, 2*(1-2*K)*U*uy)+2*U*U*np.hypot(Kx, Ky)+U*U), mono=e2*(Px*qx+Py*qy)/U**2, q=np.sqrt(e2)*np.hypot(qx, qy), jets=(u, v))
def one(i):
    import check_index as c
    np.seterr(all='ignore'); row = c.rows[i]; P = c.jets(i, np.array([0j]))[0]; Cs = np.array(P.H+P.X); g = lambda z: np.min(1+abs(z)[..., None]**2-2*(z[..., None]*np.conj(Cs)).real, axis=-1)
    xs = np.linspace(-.99, .99, 133); Zg = xs[:, None]+1j*xs[None]; F = fields(i, Zg.ravel()); Fo = fields(i, np.array([0j])); uo, Po = Fo['U'][0], Fo['Pi2'][0]; G = g(Zg).ravel(); In = (abs(Zg.ravel()) < .99) & (G > .02); off = In & (abs(Zg.ravel()) > .02)
    out = dict(e=F['e'][In].min(), Kmax=(F['K'][off]/np.minimum(1, abs(Zg.ravel()[off])**2)).max(), rho=F['rho'][In].max(), res=F['res'][In].max(), mono=(F['mono']/F['q'])[off].max(), Pi=F['Pi'][off].min()/uo**2, Pi2=F['Pi2'][off].min()/Po); crit = []
    for w in (0, 1):                                                                          # critical points of u (w=0) and v (w=1) in the interior: Newton's method from the grid minima of |grad log|
        h = lambda z: c.jets(i, z)[1+w]; a = F['jets'][w]; N = np.where(In, np.hypot(a(1, 0), a(0, 1))/a(0, 0), np.inf).reshape(Zg.shape); m = N[1:-1, 1:-1]
        low = np.isfinite(m) & np.all([m <= N[1+k:132+k, 1+l:132+l] for k in (-1, 0, 1) for l in (-1, 0, 1)], axis=0); z = Zg[1:-1, 1:-1][low]; found = []
        for _ in range(12):
            a = h(z); x, y, xx, xy, yy = a(1, 0), a(0, 1), a(2, 0), a(1, 1), a(0, 2); dt = xx*yy-xy*xy; st = (x*yy-y*xy)/dt+1j*(y*xx-x*xy)/dt; z = z-st*np.minimum(1, .05/np.maximum(abs(st), 1e-300)); z = np.where(abs(z) < .985, z, .985)
        a = h(z)
        for t, n, G1 in zip(z, np.hypot(a(1, 0), a(0, 1)), g(z)):
            if n < 1e-9 and G1 > 1e-3 and all(abs(t-s) > 1e-5 for s in found): found.append(t)
        crit.append(found)
    K = []                                                                                    # K at the critical points of v on horizon sides / of u on axis sides
    for cen, w in ((P.H, 1), (P.X, 0)):
        for C in cen:
            R = np.sqrt(abs(C)**2-1); th = np.linspace(-1.55, 1.55, 6001); z = C-R*C/abs(C)*np.exp(1j*th); oth = np.array(P.X if w else P.H); z = z[(abs(z) < 1) & (np.min(1+abs(z)[:, None]**2-2*(z[:, None]*np.conj(oth)).real, axis=1) > 0)]
            a = c.jets(i, z); val = a[1+w](0, 0); k = np.argmax(val); mx = np.sum((val[1:-1] > val[:-2]) & (val[1:-1] > val[2:])); Ks = fields(i, z)['K']; K.append((w, mx, Ks[k], Ks.max()))
    out.update(crit=[(len(s), max(abs(t) for t in s)) for s in crit], K=max(k[2] for k in K), Kside=max(k[3] for k in K), one=all(k[1] == 1 for k in K), kap=(row['vb'], row['vc'])); return i, row['p'], row['ratio'], out
def part_C():
    import multiprocessing as mp_; ok = True; n = len(__import__('check_index').rows); low = 9.
    with mp_.Pool(2) as pool:
        for i, p, ratio, o in pool.imap(one, range(n)):
            good = o['e'] > 0 and o['rho'] < 1+1e-6 and o['res'] < 1e-4 and o['Kmax'] < 0 and o['Kside'] < 0 and o['mono'] < 0 and o['Pi'] > 1 and o['Pi2'] > 1 and all(k == 1 and r < 1e-6 for k, r in o['crit']) and o['K'] < 0 and o['one'] and min(o['kap']) > 1; ok &= good; low = min(low, min(o['kap']))
            print('C  m=%d kc/kb=%.4f: min e %.4f, max rho %.6f, relative error of (14.7) %.0e, max of (14.8)/(2|q|) %.1e, min Pi/max u^2 %.6f, min Pi2/Pi2(o) %.6f, interior critical points (u,v): %d,%d, K at side critical points <= %.4f, on all sides <= %.4f, K/|z|^2 <= %.3f, kappa/max u = %.4f, %.4f  %s'
                  % (p, ratio, o['e'], o['rho'], o['res'], o['mono'], o['Pi'], o['Pi2'], o['crit'][0][0], o['crit'][1][0], o['K'], o['Kside'], o['Kmax'], *o['kap'], 'PASS' if good else 'FAIL'), flush=True)
    print('C  smallest value of kappa_i/(sqrt(Lam) max u): %.4f' % low); return ok
def part_D():                                                 # Proposition 14.2, (K4) => (K3): conformal Killing fields L_Y g = 2 w g of a 3-metric, P = Ric-(R/4) g.  Exact power series over QQ, evaluated at the origin
    import check_horizon as H, sympy as sp
    from sympy import QQ
    old = (H.NS, H.NX, H.tr.__defaults__); R, X, N = H.R, (H.s, H.x, H.y), range(3); s, x, y = X; Z = R(0); mul, D, a0 = H.mul, H.D, (lambda p: p.coeff(1)); ok = True
    def deg(ns, nx): H.NS, H.NX = ns, nx; H.tr.__defaults__ = (None, nx)
    def inv3(g):
        c = lambda i, j: mul(g[(i+1) % 3][(j+1) % 3], g[(i+2) % 3][(j+2) % 3])-mul(g[(i+1) % 3][(j+2) % 3], g[(i+2) % 3][(j+1) % 3]); C = [[c(i, j) for j in N] for i in N]; d = H.inv(H.tr(sum((mul(g[0][j], C[0][j]) for j in N), Z))); return [[mul(C[j][i], d) for j in N] for i in N]
    lie = lambda T, Y: [[H.tr(sum((mul(Y[k], D(T[i][j], X[k]))+mul(T[k][j], D(Y[k], X[i]))+mul(T[i][k], D(Y[k], X[j])) for k in N), Z)) for j in N] for i in N]
    def schouten(g, gi, G): Ric = H.ricci(G, X); Rs = H.tr(sum((mul(gi[i][j], Ric[i][j]) for i in N for j in N), Z)); return Ric, [[H.tr(Ric[i][j]-mul(Rs, g[i][j])*QQ(1, 4)) for j in N] for i in N]
    for seed in (1, 2):                                       # g = F g0 with g0 independent of s: Y = d_s is conformal, w = F_s/(2F); g is not conformally flat (Cotton tensor != 0)
        rn = random.Random(seed); c = lambda: QQ(rn.randint(-5, 5), rn.randint(2, 5)); deg(3, 3); mon2 = [x**i*y**j for i in range(4) for j in range(4-i) if i+j]; mon3 = [s**k*x**i*y**j for k in range(4) for i in range(4-k) for j in range(4-k-i) if i+j+k]; pol = lambda mon: sum((c()*m for m in mon), Z)
        a = [[pol(mon2) for j in N] for i in N]; F = 1+pol(mon3); g = [[mul(F, (R(2+i) if i == j else Z)+a[min(i, j)][max(i, j)]) for j in N] for i in N]; Y = [R(1), Z, Z]; w = mul(D(F, s), H.inv(F))*QQ(1, 2); gi = inv3(g); G = H.christ(g, gi, X); Ric, P = schouten(g, gi, G); LP = lie(P, Y); Hw = H.hess(w, G, X); Lg = lie(g, Y)
        conf = all(not {m: v for m, v in H.tr(Lg[i][j]-2*mul(w, g[i][j])).items() if sum(m) <= 2} for i in N for j in N); nab = lambda k, i, j: a0(D(P[i][j], X[k]))-sum(a0(G[l][k][i])*a0(P[l][j])+a0(G[l][k][j])*a0(P[i][l]) for l in N)
        cot = any(nab(k, i, j) != nab(i, k, j) for i in N for j in N for k in N); e = all(a0(LP[i][j]+Hw[i][j]) == 0 for i in N for j in N); wr = any(a0(LP[i][j]-Hw[i][j]) != 0 for i in N for j in N); A = [[D(Y[i], X[j])+sum((mul(G[i][j][k], Y[k]) for k in N), Z) for j in N] for i in N]; dw = [a0(D(w, v)) for v in X]; up = [sum(a0(gi[i][l])*dw[l] for l in N) for i in N]
        B = lambda k, j, i: a0(D(A[i][j], X[k]))+sum(a0(G[i][k][l])*a0(A[l][j])-a0(G[l][k][j])*a0(A[i][l]) for l in N); Rm = lambda a, b, c, i: a0(D(G[i][b][c], X[a]))-a0(D(G[i][a][c], X[b]))+sum(a0(G[i][a][l])*a0(G[l][b][c])-a0(G[i][b][l])*a0(G[l][a][c]) for l in N)      # Hess Y (d_k, d_j)^i;  (R(d_a,d_b)d_c)^i
        e5 = all(B(k, j, i) == -sum(a0(Y[a])*Rm(a, k, j, i) for a in N)+dw[k]*(i == j)+dw[j]*(i == k)-a0(g[k][j])*up[i] for i in N for j in N for k in N); ok &= conf and cot and e and wr and e5
        print('D  generic metric with a conformal Killing field Y: L_Y g = 2wg %s, not conformally flat %s, L_Y P = -Hess w %s (wrong sign fails %s), second formula (14.14) %s' % (conf, cot, e, wr, e5), flush=True)
    for seed in (2, 3):                                       # static solution with arbitrary horizon metric q0 = e^{2f}(dx^2+dy^2), arbitrary field Y: (L_Y P)|TS = (1/2)T(K)q0+(K/2)L_T q0, R_nu = (Lam-K)/2 q0, P(nu,.)|TS = 0
        rn = random.Random(seed); c = lambda: QQ(rn.randint(-5, 5), rn.randint(2, 5)); deg(4, 4); L = QQ(rn.randint(1, 7), rn.randint(1, 3)); f = sum((c()*x**i*y**j for i in range(5) for j in range(5-i) if i+j), Z); q0, q, u = H.solve(f, L); q0 = [[H.tr(e) for e in r] for r in q0]; g = [[R(1), Z, Z], [Z, q[0][0], q[0][1]], [Z, q[0][1], q[1][1]]]; gi = inv3(g); G = H.christ(g, gi, X); Ric, P = schouten(g, gi, G)
        Y = [sum((c()*s**k*x**i*y**j for k in range(3) for i in range(3-k) for j in range(3-k)), Z) for _ in N]; LP = lie(P, Y); qi0 = H.inv2(q0); K = mul(H.ricci(H.christ(q0, qi0, (x, y)), (x, y))[0][0], qi0[0][0]); K0 = a0(K); TK = a0(Y[1])*a0(D(K, x))+a0(Y[2])*a0(D(K, y)); B = range(2)
        Lq = [[sum(a0(Y[1+k])*a0(D(q0[i][j], X[1+k]))+a0(q0[k][j])*a0(D(Y[1+k], X[1+i]))+a0(q0[i][k])*a0(D(Y[1+k], X[1+j])) for k in B) for j in B] for i in B]; e1 = all(a0(LP[1+i][1+j]) == TK/2*a0(q0[i][j])+K0/2*Lq[i][j] for i in B for j in B)
        e2 = all(a0(Ric[1+i][1+j])-K0*a0(q0[i][j]) == (L-K0)/2*a0(q0[i][j]) for i in B for j in B) and all(a0(P[0][1+i]) == 0 for i in B); ok &= bool(e1 and e2 and TK != 0)
        print('D  static solution, horizon with random metric, random field Y = T+y nu: (L_Y P)|TS = T(K)/2 q0+(K/2)L_T q0 %s, R_nu = (Lam-K)/2 q0 and P(nu,.)|TS = 0 %s' % (e1, e2), flush=True)
    H.NS, H.NX, H.tr.__defaults__ = old; r, m, L = sp.symbols('r m Lambda', positive=True); V = 1-2*m/r-L*r**2/3; kap = (sp.diff(V, r)/2).subs(m, r*(1-L*r**2/3)/2); Yr = r*sp.sqrt(V); z = lambda e: sp.simplify(e) == 0
    e = z(Yr*sp.diff(1/V, r)+2/V*sp.diff(Yr, r)-2*sp.sqrt(V)/V) and z(Yr*2*r-2*sp.sqrt(V)*r**2) and z((L-1/r**2)*r/2+kap); ok &= e; print("D  Schwarzschild-de Sitter: Y = r sqrt(V) d_r satisfies L_Y g = 2ug, and (1/2)(Lam-K)y+V'/2 = 0 for y = r where V = 0: %s" % e, flush=True); return bool(ok)

def part_E():                                                 # Corollary 9.3: (14.15), (14.16) for a horizon with arbitrary metric q0 = e^{2f}(dx^2+dy^2), f(0) = 0, at the point 0 (exact, random 4-jets of f); C-metrics
    import sympy as sp
    F = sp.Rational; s, x, y, t = sp.symbols('s x y t'); at0 = {x: 0, y: 0}; I2 = sp.eye(2); N3 = range(3); ok = True; ser = lambda e, n: sp.series(sp.expand(e), s, 0, n+1).removeO()
    def jet(e, n): return sp.expand(sp.series(e.subs({x: t*x, y: t*y}, simultaneous=True), t, 0, n+1).removeO().subs(t, 1))
    for seed in (0, 3, 11, 14):
        R = random.Random(seed); r = lambda: F(R.randint(-6, 6), R.randint(2, 7)); L = F(R.randint(1, 9), R.randint(1, 5)); f = sum(r()*x**i*y**j for i in range(5) for j in range(5-i) if i+j); fx, fy = sp.diff(f, x), sp.diff(f, y)
        K = jet(-sp.exp(-2*f)*(sp.diff(f, x, 2)+sp.diff(f, y, 2)), 2); K0 = K.subs(at0); k = K0-L/3; dK = sp.Matrix([sp.diff(K, x), sp.diff(K, y)]).subs(at0)
        def hess(w): h = [e.subs(at0) for e in (sp.diff(w, x, 2)-fx*sp.diff(w, x)+fy*sp.diff(w, y), sp.diff(w, x, y)-fy*sp.diff(w, x)-fx*sp.diff(w, y), sp.diff(w, y, 2)+fx*sp.diff(w, x)-fy*sp.diff(w, y))]; return sp.Matrix([[h[0], h[1]], [h[1], h[2]]])
        tf = lambda m: m-m.trace()/2*I2; u3 = -K/6; a = (K-L)/2; q4 = ((-4*u3*a-hess(K).trace()/4+u3*K-L*a-L*u3).subs(at0)*I2+hess(K)/6)/8                          # u = kappa(s+u3 s^3), q_s = (1+a s^2)q0+s^4 q4: recursion of 1.1
        ps = jet(sp.exp(2*f), 4)*(1+s**2*a); Kq = ser((-(sp.diff(sp.log(ps), x, 2)+sp.diff(sp.log(ps), y, 2))/(2*ps)).subs(at0), 2); q = (1+s**2*a.subs(at0))*I2+s**4*q4; h = sp.diff(q, s)/2; qi = q.inv().applyfunc(lambda e: ser(e, 5)); hm = qi*h; H = sp.expand(hm.trace())
        RT = (Kq*q-sp.diff(h, s)+2*h*qi*h-H*h).applyfunc(lambda e: ser(e, 2)); Rs = ser(-sp.diff(H, s)-(hm*hm).trace(), 2); Rm = -s*dK/2                                 # Ricci tensor of ds^2+q_s (Gauss-Codazzi) at (s,0,0): tangential, normal, mixed (div h - dH = -s da)
        u = s+u3.subs(at0)*s**3; e1 = (h*sp.diff(u, s)+s**3*hess(u3)-u*(RT-L*q)).applyfunc(lambda e: ser(e, 3)) == sp.zeros(2) and ser(sp.diff(u, s, 2)-u*(Rs-L), 2) == 0 and (3*s**2*(-dK/6)-s*Rm).applyfunc(sp.expand) == sp.zeros(2, 1)   # Hess u = u(Ric-Lam g)
        ET = (RT-2*L/3*q).applyfunc(lambda e: ser(e, 2)); e2 = ET.subs(s, 0) == k/2*I2 and (Rs-2*L/3).subs(s, 0) == -k and tf(ET.applyfunc(lambda e: sp.expand(e).coeff(s, 2))) == -tf(hess(K))/8                      # (14.15)
        eff = tf((qi*ET).applyfunc(lambda e: ser(e, 2)).applyfunc(lambda e: sp.expand(e).coeff(s, 2))+dK*dK.T/4/(3*k/2)); T = -(tf(hess(K))-4/(3*k)*tf(dK*dK.T))/8; ep = sp.sign(k); rr = (ep*(K-L/3))**F(-1, 3); Tr = tf(hess(rr))*3*ep/(8*rr.subs(at0)**4)
        wrong = eff == -(tf(hess(K))-tf(dK*dK.T)/k)/8; e3 = eff == T != sp.zeros(2) and not wrong and max(abs(v) for v in np.array((T-Tr).evalf(30).tolist(), dtype=float).ravel()) < 1e-12*max(abs(float(v)) for v in T)            # (14.16), both forms
        M = lambda z: sp.Matrix(3, 3, lambda i, j: ((Rs-2*L/3) if i == j == 0 else Rm[j-1] if i == 0 else Rm[i-1] if j == 0 else ET[i-1, j-1]).subs(s, z)); z = F(1, 2000); Mz, qz = M(z), sp.diag(1, q.subs(s, z))
        ev = np.sort(np.linalg.eigvals(np.array((qz.inv()*Mz).tolist(), dtype=float)).real); pair = ev[1:] if k > 0 else ev[:2]; num = (pair[1]-pair[0])/float(z)**2; ex = float(2*sp.sqrt(-T.det())); e4 = abs(num/ex-1) < 1e-2             # eigenvalues at s = 1/2000
        ok &= bool(e1 and e2 and e3 and e4); print('E  horizon with random metric, k = K-Lam/3 = %-8s: static equations %s, (14.15) %s, (14.16) %s, splitting of the double eigenvalue / s^2 at s = 1/2000: %.4f (predicted %.4f)' % (k, e1, e2, e3, num, ex), flush=True)
    ps, be, ph = X = sp.symbols('psi beta phi', real=True); C = lambda e: sp.cancel(sp.together(e)); zero = lambda e: sp.expand(sp.numer(sp.together(e))) == 0
    def curv(g):                                              # Christoffel symbols and Ricci tensor of a diagonal metric
        G = [[[C((sp.diff(g[i, j], X[k])+sp.diff(g[i, k], X[j])-sp.diff(g[j, k], X[i]))/(2*g[i, i])) for k in N3] for j in N3] for i in N3]
        return G, sp.Matrix(3, 3, lambda j, k: C(sum(sp.diff(G[i][j][k], X[i])-sp.diff(G[i][j][i], X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in N3) for i in N3)))
    for a1, a0, c, L, ph0 in ((F(2, 3), F(1, 2), F(3, 2), F(1), F(1, 4)), (F(1), F(-1, 3), F(2), F(3), F(-1))):              # C-metrics g = (al+be)^{-2}(dpsi^2/P+dbe^2/Q+Q dphi^2), u^2 = P/(al+be)^2, al = a1 psi+a0, with a horizon at psi = ph0
        al = a1*ps+a0; al0 = al.subs(ps, ph0); q0 = -al0**3+c*al0-L/3; P = sp.expand((-al**3+c*al-q0-L/3)/a1**2); Q = -be**3+c*be+q0; om = al+be; g = sp.diag(1/P, 1/Q, Q)/om**2; w = C(P/om**2); d = [sp.diff(w, v) for v in X]
        G, R = curv(g)
        e1 = all(sp.expand(sp.numer(C((sp.diff(w, X[i], X[j])-sum(G[k][i][j]*d[k] for k in N3))/(2*w)-d[i]*d[j]/(4*w**2)-R[i, j]+L*g[i, j]))) == 0 for i in N3 for j in N3)                                      # Hess u = u(Ric-Lam g)
        e2 = all(sp.expand(sp.numer(C((R[i, j]-2*L/3*g[i, j])/g[j, j]-(om**3*(-1 if i == 0 else F(1, 2)) if i == j else 0)))) == 0 for i in N3 for j in N3) and sp.expand(3*al**2+a1*sp.diff(P, ps)-c) == 0 == sp.expand(3*be**2+sp.diff(Q, be)-c)
        chi = al0+be; Kh = sp.expand(chi**2*3*be+chi*sp.diff(Q, be)-Q); rr = 1/chi; A, B = 1/(Q*chi**2), Q/chi**2                                   # horizon metric A dbe^2+B dphi^2 = chi^{-2}(dbe^2/Q+Q dphi^2)
        Hbb = sp.diff(rr, be, 2)-sp.diff(A, be)/(2*A)*sp.diff(rr, be); Hpp = sp.diff(B, be)/(2*A)*sp.diff(rr, be); e3 = P.subs(ps, ph0) == 0 and sp.expand(Kh-L/3-chi**3) == 0 and C(Hbb/A-Hpp/B) == 0
        pt = {ps: F(3, 7), be: F(-2, 5)}; gh = g/w; Gh = [[[(sp.diff(gh[i, j], X[k])+sp.diff(gh[i, k], X[j])-sp.diff(gh[j, k], X[i]))/(2*gh[i, i]) for k in N3] for j in N3] for i in N3]; D = lambda i, j, k, l: sp.diff(Gh[i][j][k], X[l]).subs(pt)      # optical metric g/u^2, exactly at one point
        A3 = [[[Gh[i][j][k].subs(pt) for k in N3] for j in N3] for i in N3]; rc = [w.subs(pt)/g[z, z].subs(pt)*sum(D(i, z, z, i)-D(i, z, i, z)+sum(A3[i][i][l]*A3[l][z][z]-A3[i][z][l]*A3[l][z][i] for l in N3) for i in N3) for z in N3]; gr = sum(d[i]**2/g[i, i] for i in N3)/(4*w)
        e4 = all(sum(rc)/2-rc[z]+(gr+(L/3+2*(R[z, z]/g[z, z]-2*L/3))*w).subs(pt) == 0 for z in N3)                                                    # curvature on the plane orthogonal to Z: -(|grad u|^2+(Lam/3+2E(Z,Z))u^2)
        ok &= bool(e1 and e2 and e3 and e4); print('E  C-metric, Lam = %s: static equations %s, -E = diag(lam, -lam/2, -lam/2) with lam = (alpha+beta)^3 %s, on the horizon K-Lam/3 = lam and (Hess r)_0 = 0 for r = 1/|alpha+beta| %s; curvature of the optical metric %s' % (L, e1, e2, e3, e4), flush=True)
    return ok

def part_F():                                                 # Corollary 9.3 (b): conformal Killing-Yano 2-forms
    import sympy as sp, itertools
    rg = np.random.default_rng(1); I4 = np.eye(4); eps = np.zeros((4,)*4); N = range(4); ok = True
    for p in itertools.permutations(N): eps[p] = np.linalg.det(I4[list(p)])
    wed = lambda x, y: np.outer(x, y)-np.outer(y, x); sd = lambda w: 0.5*(w+0.5*np.einsum('abcd,cd->ab', eps, w)); B = [sd(wed(I4[0], I4[i])) for i in (1, 2, 3)]; co = lambda w: np.array([np.sum(b*w)/np.sum(b*b) for b in B]); com = lambda a, b: a@b-b@a
    s0 = lambda M: (M+M.T)/2-np.trace(M)/3*np.eye(3); ind = lambda phi: np.array([co(sum(b[a, c]*phi(I4[a], I4[c]) for a in N for c in range(a+1, 4))) for b in B]).T
    e1 = e2 = 0; size = 0
    for _ in range(100):                                      # complexified: Riemannian and Lorentzian signature at once.  T = nabla xi arbitrary, W = W+ symmetric and trace-free, F = f in L+
        T = rg.normal(size=(4, 4))+1j*rg.normal(size=(4, 4)); M = ind(lambda X, Y: sd(wed(Y, T@X)-wed(X, T@Y))); e1 = max(e1, abs(s0(M)).max()); size = max(size, abs(M).max())
        A = rg.normal(size=(3, 3)); W = A+A.T; W -= np.trace(W)/3*np.eye(3); F = sum((rg.normal()+1j*rg.normal())*b for b in B); ad = np.array([co(com(F, b)) for b in B]).T
        C = np.array([co(com(sum(W[i, j]*B[i] for i in range(3)), F)) for j in range(3)]).T; e2 = max(e2, abs(s0(C)+0.5*(ad@W-W@ad)).max())
    dim = []
    for ev in ((1., 2., -3.), (1., 1., -2.)):
        Q = np.linalg.qr(rg.normal(size=(3, 3)))[0]; W = Q @ np.diag(ev) @ Q.T; ads = [np.array([co(com(F, b)) for b in B]).T for F in B]; dim.append(3-int(np.linalg.matrix_rank(np.array([(a @ W-W @ a).ravel() for a in ads]), tol=1e-9)))
    good = e1 < 1e-12 and e2 < 1e-12 and size > 1 and dim == [0, 1]; ok &= bool(good)
    print('F  conformal Killing-Yano 2-forms, algebra: trace-free symmetric part of the right side %.0e, of the curvature term +(1/2)[ad_F, W+] %.0e; dim{f : [ad_f, W+] = 0} = %d for three distinct eigenvalues, %d for a double one: %s' % (e1, e2, dim[0], dim[1], good), flush=True)
    t, r, th, ph, m, L = X = sp.symbols('t r th ph m L', positive=True); V = 1-2*m/r-L*r**2/3; g = sp.diag(-V, 1/V, r**2, r**2*sp.sin(th)**2); gi = g.inv(); z = lambda e: sp.simplify(e) == 0
    G = [[[sp.simplify(sum(gi[i, l]*(sp.diff(g[l, j], X[k])+sp.diff(g[l, k], X[j])-sp.diff(g[j, k], X[l])) for l in N)/2) for k in N] for j in N] for i in N]
    def cky(i, j, c):                                         # F = c dx^i^dx^j: Killing-Yano?  conformal Killing-Yano?
        F = sp.zeros(4); F[i, j], F[j, i] = c, -c; D = [[[sp.diff(F[a, b], X[k])-sum(G[l][a][k]*F[l, b]+G[l][b][k]*F[a, l] for l in N) for k in N] for b in N] for a in N]; xi = [sum(gi[k, k]*D[k][b][k] for k in N) for b in N]
        d = lambda k, a, b: D[a][b][k]-(D[a][b][k]+D[b][k][a]+D[k][a][b])/3; al = [(a, b, k) for a in N for b in N for k in N]; return all(z(d(k, a, b)) for a, b, k in al), all(z(d(k, a, b)-(g[k, a]*xi[b]-g[k, b]*xi[a])/3) for a, b, k in al)
    res = [cky(2, 3, r**3*sp.sin(th)), cky(0, 1, r), cky(0, 1, r**2)]; good = res == [(True, True), (False, True), (False, False)]; ok &= good
    print('F  Schwarzschild-de Sitter: r^3 sin(th) dth^dph is Killing-Yano, r dt^dr conformal Killing-Yano, r^2 dt^dr is neither (control): %s' % good, flush=True)
    return ok

def part_G():                                                 # Corollary 9.3 (e): umbilic pieces on which u and its normal derivative are constant
    import sympy as sp
    s, x, y, c, L = sp.symbols('s x y c Lambda'); X = (s, x, y); N = range(3); f, H, a, b, k, l, m = [sp.Function(n)(x, y) for n in ('f', 'H', 'a', 'b', 'k', 'l', 'm')]
    E = sp.exp(2*f); g = sp.Matrix([[1, 0, 0], [0, E*(1+s*H)+s**2*k, s**2*l], [0, s**2*l, E*(1+s*H)+s**2*m]]); u = c+s*a+s**2*b/2      # Gaussian coordinates of F = {s = 0}, h_0 = (H/2) q_0, all functions arbitrary
    gi = g.inv(); D = sp.diff; G = [[[sum(gi[i, p]*(D(g[p, j], X[r])+D(g[p, r], X[j])-D(g[j, r], X[p])) for p in N)/2 for r in N] for j in N] for i in N]; at = lambda e: sp.simplify(e.subs(s, 0).doit())
    G0 = [[[at(G[i][j][r]) for r in N] for j in N] for i in N]; dG = [[[[at(D(G[i][j][r], X[p])) for p in N] for r in N] for j in N] for i in N]; q0 = g.subs(s, 0).inv()
    Ric = sp.Matrix(3, 3, lambda j, r: sp.simplify(sum(dG[i][j][r][i]-dG[i][j][i][r]+sum(G0[i][i][p]*G0[p][j][r]-G0[i][r][p]*G0[p][j][i] for p in N) for i in N))); hes = sp.Matrix(3, 3, lambda i, j: at(D(u, X[i], X[j]))-sum(G0[p][i][j]*at(D(u, X[p])) for p in N))
    z = lambda e: sp.simplify(e) == 0; K = -(D(f, x, 2)+D(f, y, 2))/E; R = sum(q0[i, i]*Ric[i, i] for i in N); lap = sum(q0[i, i]*hes[i, i] for i in N)
    r1 = [z(Ric[0, i]+D(H, X[i])/2) and z(hes[0, i]-D(a, X[i])) for i in (1, 2)], z(K-R/2+Ric[0, 0]-H**2/4), z(lap-hes[0, 0]-H*a)
    print('G  umbilic surface, u = c, u_nu = a on it (arbitrary metric, a, H): Ric(nu,X) = -X(H)/2 and Hess u(nu,X) = X(a): %s; Gauss equation: %s; Lap u = Hess u(nu,nu) + H a: %s' % (r1[0], r1[1], r1[2]), flush=True)
    r, M, w, rho = sp.symbols('r m w rho', positive=True); V = 1-2*M/r-L*r**2/3; hh = 2*sp.sqrt(V)/r; aa = D(V, r)/2                      # spheres r = const in SdS: H = 2 sqrt(V)/r, a = V'/2, c = sqrt(V)
    r2 = z(L+hh*aa/sp.sqrt(V)+hh**2/4-1/r**2), sp.solve(sp.numer(sp.together((aa/sp.sqrt(V)-hh/2)*sp.sqrt(V)*r**2)), r) == [3*M], z(D(sp.log(sp.sin(w*rho)), rho)-D(sp.log(sp.cos(w*rho)), rho)-w/(sp.sin(w*rho)*sp.cos(w*rho)))
    print('G  Schwarzschild-de Sitter: K = Lam + H a/c + H^2/4 on r = const: %s; a/c = H/2 only for r = 3m: %s; hemisphere: H/2 - a/c = w/(sin(w rho) cos(w rho)) > 0: %s' % r2, flush=True)
    t = sp.symbols('t'); X = (t, s, x, y); N = range(4); u, A, B, C = [sp.Function(n)(s, x, y) for n in 'uABC']; ch = sp.Function('chi')(x, y)      # photon surfaces that are not static: eta = cosh(chi) nu + sinh(chi) n, n = d_t/u, tau = cosh(chi) n + sinh(chi) nu
    g = sp.Matrix([[-u**2, 0, 0, 0], [0, 1, 0, 0], [0, 0, A, B], [0, 0, B, C]]); gi = g.inv(); eta = [sp.sinh(ch)/u, sp.cosh(ch), 0, 0]; tau = [sp.cosh(ch)/u, sp.sinh(ch), 0, 0]
    G = [[[sum(gi[i, p]*(D(g[p, j], X[k])+D(g[p, k], X[j])-D(g[j, k], X[p])) for p in N)/2 for k in N] for j in N] for i in N]; nab = [[D(eta[i], X[j])+sum(G[i][j][k]*eta[k] for k in N) for j in N] for i in N]
    low = lambda j, w: sum(g[i, k]*nab[i][j]*w[k] for i in N for k in N); e = lambda k: [int(i == k) for i in N]
    r3 = all(z(low(j, e(k))-sp.cosh(ch)*D(g[j, k], s)/2) for j in (2, 3) for k in (2, 3)), all(z(low(j, tau)+D(ch, X[j])) for j in (2, 3))
    print('G  surfaces with tilt chi in a static space-time (arbitrary metric): <nabla_X eta, Z> = cosh(chi) h_0(X,Z): %s; <nabla_X eta, tau> = -X(chi): %s' % r3, flush=True)
    return all(r1[0]) and r1[1] and r1[2] and all(r2) and all(r3)

def part_H():                                                 # last statement of Proposition 14.2 (conformal Killing fields that are not Killing fields), Corollary 14.3
    import sympy as sp
    t, ph, a, b, c, L, m, l, th = sp.symbols('t phi a b c Lambda m l theta'); D = sp.diff; z = lambda e: sp.simplify(e) == 0
    v, tau, sig, w, y = [sp.Function(n)(t) for n in ('v', 'tau', 'sigma', 'w', 'y')]; X = (t, ph); T = (tau, sig); q = sp.diag(1, v**2); K = -D(v, t, 2)/v; N = range(2)
    lie = sp.Matrix(2, 2, lambda i, j: sum(T[k]*D(q[i, j], X[k])+q[k, j]*D(T[k], X[i])+q[i, k]*D(T[k], X[j]) for k in N))-2*w*q                       # case 1: S = surface of revolution, w = w(t), T averaged
    r1 = z(lie[0, 0]-2*(D(tau, t)-w)) and z(lie[1, 1]-2*v*(tau*D(v, t)-v*w)) and z(lie[0, 1]-v**2*D(sig, t)), z(D(a*D(v, t), t, 2)-D(a*D(v, t), t)*D(v, t)/v-a*v*D(D(v, t, 2)/v, t))
    lap = (K-L)*y-2*c; s = {D(y, t): b*v}                      # case 2 (c stands for c*kappa): y' = b v is equivalent to (Hess y)_0 = 0; then d(Lap y) = -2K dy, and with Lap y = (K-Lam)y-2c: d((K-Lam/3)y^3) = 0
    r2 = z(D(2*b*D(v, t), t)+2*K*b*v), z(y**2*(D(lap, t)+2*K*D(y, t))-D((K-L/3)*y**3, t)), z(D(K, t)*v**2-D(K*v**2+D(v, t)**2, t))
    print('H  Prop. 14.2, field not Killing: L_T q0 = 2 w q0 <=> tau\' = w, tau v\' = w v, sigma\' = 0: %s; (Hess(a v\'))_0 = 0 <=> (v\'\'/v)\' = 0: %s; d Lap y = -2K dy: %s; d((K-Lam/3)y^3) = y^2(d Lap y+2K dy): %s; Kazdan-Warner: %s' % (r1+r2), flush=True)
    r = sp.Function('r')(l); g = sp.diag(1, r**2, r**2*sp.sin(th)**2); x = (l, th, ph); gi = g.inv(); M = range(3); Y = (r, 0, 0); f = D(r, l)              # double of SdS, field r d_l
    G = [[[sum(gi[i, p]*(D(g[p, j], x[k])+D(g[p, k], x[j])-D(g[j, k], x[p])) for p in M)/2 for k in M] for j in M] for i in M]
    Ric = sp.Matrix(3, 3, lambda j, k: sum(D(G[i][j][k], x[i])-D(G[i][j][i], x[k])+sum(G[i][i][p]*G[p][j][k]-G[i][k][p]*G[p][j][i] for p in M) for i in M)); hes = sp.Matrix(3, 3, lambda i, j: D(f, x[i], x[j])-sum(G[p][i][j]*D(f, x[p]) for p in M))
    r0, p0 = sp.symbols('r0 p0', positive=True); r2nd = m/r**2-L*r/3; V0 = 1-2*m/r0-L*r0**2/3
    def ev(e): e = e.subs(D(r, l, 3), D(r2nd, l)).subs(D(r, l, 2), r2nd).subs(D(r, l), p0).subs(r, r0); return z(sp.expand(sp.together(e)*r0**6).subs(p0**3, p0*V0).subs(p0**2, V0)) if not e.has(sp.Derivative) else False
    h1 = all(z(sum(Y[k]*D(g[i, j], x[k])+g[k, j]*D(Y[k], x[i])+g[i, k]*D(Y[k], x[j]) for k in M)-2*f*g[i, j]) for i in M for j in M); E = gi*Ric-2*L/3*sp.eye(3)
    h2 = ev(E[0, 0]+2*m/r**3) and ev(E[1, 1]-m/r**3) and ev(E[2, 2]-m/r**3); h3 = all(ev((gi*(hes-f*(Ric-L*g)))[i, j]) for i in M for j in M); h4 = z(((1/r0**2-L/3)*r0**3-2*m).subs(m, sp.solve(V0, m)[0]))
    print('H  double of SdS, field r d_l: L g = 2 r\' g: %s; eigenvalues of E: -2m/r^3, m/r^3, m/r^3: %s; f = r\' solves the static equation: %s; (K-Lam/3) r^3 = 2m on the horizons: %s' % (h1, h2, h3, h4), flush=True)
    return all(r1) and all(r2) and h1 and h2 and h3 and h4

if __name__ == '__main__':
    parts = sys.argv[1] if len(sys.argv) > 1 else 'ABCDEFGH'; res = [{'A': part_A, 'B': part_B, 'C': part_C, 'D': part_D, 'E': part_E, 'F': part_F, 'G': part_G, 'H': part_H}[k]() for k in parts]; print('ALL PASS' if all(res) else 'SOME FAILED')
