"""Lemma 6 (Appendix C; used for Theorem 1(e)): weights when the lengths l_a of the branes and the boost angles x_a are kept as variables.

  S(u,x,l) = 2 pi u - C u^2/2 + sum_a [ 2 i u x_a - l_a - 4 e^{-l_a/2} cosh x_a ],   contour R^(1+2n).
Critical points: x_a = i (arctan u + pi j_a), C u + 2 n arctan u = 2 pi (1-J), J = sum_a j_a.

usage: check1_windings.py proof        statements used in the proof (Appendix C) for random n, C
       check1_windings.py n1           one brane: intersection numbers of all critical points with |j|<=4
       check1_windings.py n1exact      one brane, all C: statements of the proof in Appendix C.3, and the exact integral
                                       against the integrals over the thimbles
       check1_windings.py n2 B tau ... two branes: all critical points with |j_a|<=2
       check1_windings.py n3 B tau ... three branes: all critical points with |j_a|<=1  (last argument max=N: at most N directions)

For n1, n2, n3 the variables u (Gaussian) and l_a (one critical point for every x_a) are integrated exactly.  Left is
  G(x) = 2 (pi + i X)^2 / C - 2 sum_a log(2 cosh x_a),  X = sum_a x_a,  contour R^n.
The ascending manifold K of a critical point is followed until Re G exceeds its maximum on R^n or until a pole
cosh x_a=0 is reached.  The number of intersections with R^n, counted with sign, is the degree of the map
Im x : K -> R^n at 0, i.e. the degree of Im x/|Im x| on the edge of K (a circle for n=2, a sphere for n=3).
Since l_a is integrated out, the critical points that differ only by l_a -> l_a + 4 pi i k are counted together."""
import sys, math, cmath, itertools
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

pi = math.pi
LIMIT = 600000          # largest number of directions for n=3 (option max=...)

# ---------------------------------------------------------------- critical points
def roots(C, n, J, starts=4000, steps=200):
    """solutions of C u + 2 n arctan u = 2 pi (1-J) (principal arctan): vectorized Newton from many starts"""
    R = 4*pi*(abs(1-J)+n)/abs(C) + 3
    z = np.random.default_rng(1).uniform(-1, 1, (starts, 2)); u = (z[:, 0]+1j*z[:, 1])*R
    for _ in range(steps):
        d = (C*u-2*pi*(1-J)+2*n*np.arctan(u))/(C+2*n/(1+u*u))
        a = np.abs(d); cap = np.maximum(1, .5*np.abs(u)); u = u-np.where(a > cap, d*cap/np.maximum(a, 1e-300), d)
    ok = np.abs(C*u-2*pi*(1-J)+2*n*np.arctan(u)) < 1e-10
    out = []
    for v in u[ok]:
        if all(abs(v-w) > 1e-6 for w in out): out.append(complex(v))
    return out

def F(u, C, n):
    return 2*pi*u-C*u*u/2+n*((1+1j*u)*np.log(1+1j*u)+(1-1j*u)*np.log(1-1j*u))

def u0(C, n):
    r = roots(C, n, 0, 400, 100); assert len(r) == 1 and r[0].real > 0
    return r[0]

# ---------------------------------------------------------------- the reduced exponent
def G(x, C): return 2*(pi+1j*x.sum(-1))**2/C-2*np.log(2*np.cosh(x)).sum(-1)
def ReG(x, C): return (2*(pi+1j*x.sum(-1))**2/C).real-2*np.log(np.abs(2*np.cosh(x))).sum(-1)
def dG(x, C): return 4j*(pi+1j*x.sum(-1, keepdims=True))/C-2*np.tanh(x)

def top(C, n):
    """maximum of Re G on R^n: for given X it is at equal x_a (concavity), then one variable is left"""
    t = np.linspace(-200, 200, 800001)
    return ((2*(pi+1j*n*t)**2/C).real-2*n*(np.abs(t)+np.log1p(np.exp(-2*np.abs(t))))).max()+1e-3

def ascending(sig, C):
    n = len(sig); H = -4/C*np.ones((n, n), complex)+np.diag(-2/np.cosh(sig)**2)
    w, V = np.linalg.eigh(np.block([[H.real, -H.imag], [-H.imag, -H.real]]))   # Re v^T H v
    idx = np.argsort(-w)[:n]
    return w[idx], np.array([V[:n, i]+1j*V[n:, i] for i in idx])

def ends(omega, sig, C, hm, lam, V, eta):
    """follow the ascending flow from sig in the directions omega (unit vectors); return Im x at the end"""
    n = len(sig); r = min(0.02, 0.3*math.sqrt(hm-ReG(sig[None], C)[0]))
    x = sig[None]+r*(omega/np.sqrt(lam)[None]) @ V
    I0 = G(sig[None], C)[0].imag; act = np.arange(len(x)); hess = 4*n/abs(C)
    def f(y):
        d = dG(y, C); return d.conj()/np.sqrt((np.abs(d)**2).sum(-1, keepdims=True))
    for _ in range(400000):
        y = x[act]; rho = np.abs(np.cosh(y)).min(-1)
        done = (ReG(y, C) >= hm) | (rho < 1e-4)
        if done.any():
            act = act[~done]; y = y[~done]; rho = rho[~done]
            if len(act) == 0: break
        g = np.sqrt((np.abs(dG(y, C))**2).sum(-1)); rho = np.minimum(rho, 1)
        s = (eta*np.minimum(rho, np.maximum(g/(hess+2/rho**2), 1e-3)))[:, None]
        k1 = f(y); k2 = f(y+s*k1/2); k3 = f(y+s*k2/2); k4 = f(y+s*k3)
        x[act] = y+s*(k1+2*k2+2*k3+k4)/6
    else: raise RuntimeError('flow not finished')
    return x.imag, np.abs(np.exp(1j*(G(x, C).imag-I0))-1).max()      # Im G is constant (mod 2 pi) along the flow

def weight2(sig, C, hm, eta=0.1, nphi=240, maxref=48):
    lam, V = ascending(sig, C); phi = np.linspace(0, 2*pi, nphi, endpoint=False)
    om = lambda p: np.stack([np.cos(p), np.sin(p)], -1)
    y, dev = ends(om(phi), sig, C, hm, lam, V, eta)
    for _ in range(maxref):
        a = np.arctan2(y[:, 1], y[:, 0]); d = np.diff(np.append(a, a[0])); d = (d+pi) % (2*pi)-pi
        bad = np.where(np.abs(d) > 0.7)[0]
        if len(bad) == 0: break
        p2 = np.append(phi, 2*pi); new = .5*(p2[bad]+p2[bad+1]); yn, dv = ends(om(new), sig, C, hm, lam, V, eta); dev = max(dev, dv)
        phi = np.concatenate([phi, new]); o = np.argsort(phi); phi = phi[o]; y = np.concatenate([y, yn])[o]
    return abs(round(d.sum()/(2*pi))), np.abs(d).max(), dev

def sphere(level):
    g = (1+5**.5)/2
    v = [(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    v = [np.array(p)/np.linalg.norm(p) for p in v]
    for _ in range(level): v, f = subdivide(v, f, range(len(f)))
    return v, f
def subdivide(v, f, which):
    """split the triangles in `which` into four; neighbours are split as needed so that no edge is cut on one side only"""
    v = list(v); mid = {}; which = set(which)
    def m(a, b):
        k = (min(a, b), max(a, b))
        if k not in mid:
            p = v[a]+v[b]; mid[k] = len(v); v.append(p/np.linalg.norm(p))
        return mid[k]
    for i in which:
        a, b, c = f[i]; m(a, b); m(b, c); m(c, a)
    out = []
    for a, b, c in f:
        k = [mid.get((min(p, q), max(p, q))) for p, q in ((a, b), (b, c), (c, a))]
        s = sum(q is not None for q in k)
        if s == 0: out.append((a, b, c))
        elif s == 3: out += [(a, k[0], k[2]), (k[0], b, k[1]), (k[2], k[1], c), (k[0], k[1], k[2])]
        else:
            while k[0] is None: a, b, c = b, c, a; k = k[1:]+k[:1]
            if s == 1: out += [(a, k[0], c), (k[0], b, c)]
            elif k[1] is not None: out += [(a, k[0], c), (k[0], k[1], c), (k[0], b, k[1])]
            else: out += [(a, k[0], k[2]), (k[0], b, c), (k[0], c, k[2])]
    return v, out
def solid(a, b, c):
    num = np.einsum('ij,ij->i', a, np.cross(b, c))
    den = 1+(a*b).sum(1)+(b*c).sum(1)+(c*a).sum(1)
    return 2*np.arctan2(num, den)
def weight3(sig, C, hm, eta=0.15, level=3, maxref=30):
    lam, V = ascending(sig, C); v, f = sphere(level)
    y, dev = ends(np.array(v), sig, C, hm, lam, V, eta)
    for _ in range(maxref):
        w = y/np.linalg.norm(y, axis=1, keepdims=True); t = np.array(f)
        e = np.max([1-(w[t[:, i]]*w[t[:, (i+1) % 3]]).sum(1) for i in range(3)], 0)     # 1-cos of the largest edge
        bad = np.where(e > 1-math.cos(1.0))[0]
        if len(bad) == 0: break
        n0 = len(v); v, f = subdivide(v, f, bad); yn, dv = ends(np.array(v[n0:]), sig, C, hm, lam, V, eta); dev = max(dev, dv)
        y = np.concatenate([y, yn])
        if len(v) > LIMIT: break
    return abs(round(solid(*(w[t[:, i]] for i in range(3))).sum()/(4*pi))), math.acos(max(-1, 1-e.max())), dev, len(v)

# ---------------------------------------------------------------- modes
def mode_n1():
    print('one brane: weight of x=i(arctan u+pi j), |j|<=4; thimbles oriented towards increasing Re x')
    ok = True
    for B, tau in ((.05, .1), (.05, 1), (.1, .3), (.1, 1), (.1, 1.5), (.3, 1), (.5, .6), (.5, 1), (.5, .3), (1, 1), (1, 5), (2, .5), (.02, 3)):
        C = complex(B, tau); hm = top(C, 1); r = F(u0(C, 1), C, 1).imag/(2*pi); res = {}
        for j in range(-4, 5):
            for u in roots(C, 1, j):
                sig = np.array([1j*(cmath.atan(u)+pi*j)]); assert abs(dG(sig[None], C)).max() < 1e-7
                if ReG(sig[None], C)[0] >= hm: continue
                v = cmath.exp(-1j*cmath.phase(-4/C-2/cmath.cosh(sig[0])**2)/2); w = 0
                if v.imag < 0: v = -v                          # then -i v, the direction of the thimble, points to the right
                for s in (1, -1):
                    x = sig[0]+s*v*1e-3; f = lambda y: (dG(np.array([y]), C)[0]/abs(dG(np.array([y]), C)[0])).conjugate()
                    for _ in range(100000):
                        rho = min(1, abs(cmath.cosh(x)))
                        if ReG(np.array([x]), C) > hm or rho < 1e-5: break
                        ds = 0.03*min(rho, max(abs(dG(np.array([x]), C)[0])/(4/abs(C)+2/rho**2), 1e-3))
                        k1 = f(x); k2 = f(x+ds*k1/2); k3 = f(x+ds*k2/2); k4 = f(x+ds*k3); y = x+ds*(k1+2*k2+2*k3+k4)/6
                        if x.imag*y.imag < 0: w += s*(1 if y.imag > x.imag else -1)
                        x = y
                    else: raise RuntimeError('not finished')
                if w: res[j] = w
        exp = {0: 1, 1: 1} if abs(r) > 1 else {0: 1}
        ok &= res == exp
        print('  C=%.2f%+.2fi: |Im F(u_0)|/2pi=%.3f, nonzero weights {j: weight} = %s' % (B, tau, abs(r), res))
    print('j=1 (u=0) has weight 1 if |Im F(u_0)|>2pi and 0 otherwise; all others except j=0 have weight 0:', 'PASS' if ok else 'FAIL')
    return ok

# ---------------------------------------------------------------- one brane: g(v) = -2 v^2/C - 2 log(2 cosh v), x = i pi + v, contour R - i pi
def logcosh2(v):                       # log(2 cosh v), holomorphic for Re v>0 and real on the positive real axis; even continuation to Re v<0
    w = v if v.real >= 0 else -v
    return w+cmath.log(1+cmath.exp(-2*w))
def g1(v, C): return -2*v*v/C-2*logcosh2(v)
def curve(v, C, step, up, far, strip=False):
    """steepest curve of g from v (first step `step`); returns points, crossings with Re v=0, Im v=0, Im v=-pi, and True if it ended in a zero of cosh"""
    sg = 1 if up else -1
    f = lambda w: (lambda d: sg*d.conjugate()/abs(d))(-4*w/C-2*cmath.tanh(w))
    P = [v, v+step]; w = v+step; ax = []; re = []; low = []
    for _ in range(400000):
        rho = min(1, abs(cmath.cosh(w)))
        if abs(w) > far or rho < 1e-4: return P, ax, re, low, rho < 1e-4
        h = min(.02*rho*max(1, abs(w)/5), .05*max(abs(4*w/C+2*cmath.tanh(w)), .02))
        k1 = f(w); k2 = f(w+h*k1/2); k3 = f(w+h*k2/2); k4 = f(w+h*k3); z = w+h*(k1+2*k2+2*k3+k4)/6
        if w.real*z.real < 0: ax.append((w.imag+z.imag)/2)
        if w.imag*z.imag < 0: re.append((w.real+z.real)/2)
        if (w.imag+pi)*(z.imag+pi) < 0: low.append((w.real+z.real)/2)
        w = z; P.append(w)
    raise RuntimeError('not finished')

def mode_n1exact():
    import mpmath as mp
    rng = np.random.default_rng(3); bad = []; cnt = [0, 0]; T = 300
    def one(C, integrals):
        B, tau = C.real, C.imag; th = cmath.phase(C); c = tau/abs(C)**2; Bp = B/abs(C)**2; u = u0(C, 1)
        v1 = 1j*(cmath.atan(u)-pi); I1 = F(u, C, 1).imag+2*pi; ReF = F(u, C, 1).real; q = []
        q.append(v1.real > 0 and -pi < v1.imag < -pi/2 and abs(-4*v1/C-2*cmath.tanh(v1)) < 1e-8 and abs(g1(v1, C)+2*math.log(2)-F(u, C, 1)-2j*pi) < 1e-8*(1+abs(1/C)))
        # values of Im g on the boundary of the half strip and of the first quadrant
        x = np.linspace(.01, 6, 9); t1 = np.linspace(.03, pi/2-.03, 7); t2 = np.linspace(pi/2+.03, pi-.03, 7); e = 1e-9
        d = [g1(complex(a), C).imag-2*c*a*a for a in x]+[g1(e-1j*a, C).imag+2*c*a*a for a in t1]+[g1(e-1j*a, C).imag+2*c*a*a-2*pi for a in t2]
        d += [g1(a-1j*pi, C).imag-(2*pi-2*c*pi**2+2*c*a*a+4*pi*Bp*a) for a in x]+[g1(e+1j*a, C).imag+2*c*a*a for a in t1]+[g1(e+1j*a, C).imag+2*c*a*a+2*pi for a in t2]
        q.append(max(map(abs, d)) < 1e-5*(1+100*c+100*Bp))
        # no other critical point in the half strip, none in the first quadrant
        z = rng.uniform(0, 1, (300, 2)); w = np.concatenate([z[:, 0]*8-1j*pi*z[:, 1], z[:, 0]*8+8j*z[:, 1]])
        for _ in range(60):
            s = (4*w/C+2*np.tanh(w))/(4/C+2/np.cosh(w)**2); a = np.abs(s); w = w-np.where(a > .5, .5*s/np.maximum(a, 1e-300), s)
        w = w[np.abs(4*w/C+2*np.tanh(w)) < 1e-9]
        q.append(all(abs(a-v1) < 1e-6 for a in w if a.real > 1e-6 and -pi < a.imag < 0) and not any(a.real > 1e-6 and a.imag >= 0 for a in w))
        q.append(max(-c*pi**2/2, 2*pi-2*c*pi**2) < I1 < 2*pi-c*pi**2/2)                                                        # (C.6)
        q.append((I1 < 0 if abs(C-1j*pi/8) <= pi/8 else True) and (I1 > 0 if abs(C-1j*pi/2) >= pi/2 else True) and ReF > 0)      # the two disks
        if abs(I1) < .02: return q, I1, None
        far = 12*math.sqrt(abs(C))+14; w = I1 < 0
        up = cmath.exp(-1j*cmath.phase(-4/C-2/cmath.cosh(v1)**2)/2)
        K = [curve(v1, C, s*1e-3*up, True, far) for s in (1, -1)]; J = [curve(v1, C, s*1e-3j*up, False, far) for s in (1, -1)]
        K.sort(key=lambda k: len(k[3])); J.sort(key=lambda k: min(k[1]+[0]))
        q.append(K[0][4] and not K[0][3] and abs(K[0][0][-1]+.5j*pi) < .01 and len(K[1][3]) == 1)                                # one end at -i pi/2, one across Im v=-pi
        far_ok = lambda p, s: abs(cmath.phase(s*p)-th/2) < .35
        q.append(len(J[0][1]) == 1 and -pi < J[0][1][0] < -pi/2 and far_ok(J[0][0][-1], -1))                                     # end e_3, then to infinity in the third quadrant
        if w: q.append(len(J[1][1]) == 1 and -pi/2 < J[1][1][0] < 0 and far_ok(J[1][0][-1], -1))
        else: q.append(not J[1][1] and len(J[1][2]) == 1 and far_ok(J[1][0][-1], 1))
        up = -1j*cmath.exp(-1j*cmath.phase(4/C+2)/2)*1e-3; up = up if up.real > 0 else -up
        K0 = curve(0j, C, up, True, far); dn = 1j*up if (1j*up).real > 0 else -1j*up; J0 = curve(0j, C, dn, False, far)
        q.append(len(K0[3]) == (1 if w else 0) and not J0[1] and not J0[2] and far_ok(J0[0][-1], 1))                             # weight of v=0
        if not integrals: return q, I1, None
        # exact integrals over R-i pi of v^k exp(-2 M v^2/C) (-cosh v)^(1-2M), k=1 (the partition function) and k=0
        gx, gw = np.polynomial.legendre.leggauss(8); res = []
        def path(P):
            P = np.array(P); D = (P[1:]-P[:-1])[:, None]; V = (P[:-1, None]+D*(gx+1)/2).ravel(); s = np.where(V.real >= 0, 1, -1)
            l = s*V+np.log1p(np.exp(-2*s*V))-math.log(2); return V, (D*gw/2).ravel(), l.real+1j*np.unwrap(l.imag)
        for M in (4/ReF, 8/ReF):
            for k in (1, 0):
                mp.mp.dps = int(2*pi*pi*M/B/2.3)+40; N = int((2*M*(1.5*pi)**2/B+90)/pi**2)+8; b = mp.mpc(C)/mp.mpf(M); a = 1-2*mp.mpf(M); x0 = pi*tau/B
                wd = abs(C)/math.sqrt(B*M)*math.sqrt(mp.mp.dps*2.3)*1.2+2; tot = mp.mpc(0)
                for i in range(int((x0-wd)*N), int((x0+wd)*N)+1):
                    x = mp.mpf(i)/N; v = x-1j*mp.pi; tot += v**k*mp.exp(-2*v*v/b)*mp.cosh(x)**a
                def val(P, where):                                     # integral over a thimble, scaled by exp(-m)
                    V, W, l = path(P); i = int(np.argmin(where(V))); l = l-1j*round(l[i].imag/pi)*pi
                    if P is Z: l = l+1j*pi                             # continuation of log(-cosh v) from Im v=-pi, Re v>0
                    e = -2*V*V*M/C-(2*M-1)*l; m = e.real.max(); return (V**k*np.exp(e-m)*W).sum(), m
                Z = [-p for p in J0[0][::-1]]+J0[0][1:]
                I, m = val(J[0][0][::-1]+J[1][0][1:], lambda V: np.where((V.imag < -pi/2) & (V.imag > -pi), abs(V.real), 9))
                I00, m0 = val(Z, abs); E = complex(tot/N*mp.exp(-m)); res.append((k, abs(I/E-1), abs((I+w*I00*math.exp(m0-m))/E-1), abs(I00*math.exp(m0-m)/E)))
        return q, I1, res
    for t in range(T):
        C = complex(10**rng.uniform(-1.5, .5), 10**rng.uniform(-1.3, 1.))
        q, I1, _ = one(C, False); cnt[int(I1 < 0)] += 1
        if not all(q): bad.append(C); print('   violated for C=%s:' % C, [i for i, a in enumerate(q) if not a])
    print('statements of the proof: %d of %d random C violate one; Im F(u_0)<-2 pi for %d of them' % (len(bad), T, cnt[1])); ok = not bad
    print('exact integral over R-i pi against the thimble of u_0 alone, and with the thimble of u=0 (relative deviations):')
    for C in (.07+.25j, .1+.5j, .25+.65j, .2+1.1j, .4+.5j, .5+.6j, .3+1.5j, .2+2j, .5+1.3j, 1+.3j, 1.3+1.2j, .4+4j):
        q, I1, r = one(C, True); w = I1 < 0
        full = max(a[2] for a in r); part = max(a[1] for a in r if a[0] == 1); ser = [a for a in r if a[0] == 0]
        good = all(q) and full < 1e-9 and part < 1e-9 and (not w or min(a[1] for a in ser) > 1e-6)
        ok &= good
        print('  C=%.2f%+.2fi: weight of u=0: %d; with the density of states: %.0e with u_0 alone (term of u=0: %.0e); without it: %s with u_0 alone, %.0e with both%s'
              % (C.real, C.imag, w, part, max(a[3] for a in r if a[0] == 1), ' and '.join('%.0e' % a[1] for a in ser), max(a[2] for a in ser), '' if good else '   FAIL'))
    # largest B for which Im F(u_0)=-2 pi can happen
    from scipy.optimize import minimize_scalar, brentq
    def low(B):
        t = np.linspace(.02, 3.2, 160); f = lambda a: F(u0(complex(B, a), 1), complex(B, a), 1).imag+2*pi; i = int(np.argmin([f(a) for a in t]))
        r = minimize_scalar(f, bounds=(t[max(i-1, 0)], t[min(i+1, 159)]), method='bounded', options={'xatol': 1e-9}); return r.fun, r.x
    Bm = brentq(lambda B: low(B)[0], .4, .6, xtol=1e-6); above = min(low(B)[0] for B in (.53, .6, .8, 1.1, 1.5)); below = max(low(B)[0] for B in (.05, .2, .4, .51))
    print('Im F(u_0)<-2 pi is possible only for B<%.4f (there tau=%.3f); smallest Im F(u_0)+2 pi for B=0.53, 0.6, 0.8, 1.1, 1.5: %.3f; for B=0.05, 0.2, 0.4, 0.51 it is negative: %s' % (Bm, low(Bm)[1], above, below < 0))
    ok &= above > 0 and below < 0
    print('PASS' if ok else 'FAIL'); return ok

def mode_n(n, Cs, jm):
    ok = True; rough = 0
    for C in Cs:
        hm = top(C, n); res = {}; cnt = high = 0; jump = dev = 0
        for j in itertools.combinations_with_replacement(range(jm, -jm-1, -1), n):       # j and its permutations are equivalent
            us = roots(C, n, sum(j)); assert len(us) == 1
            sig = np.array([1j*(cmath.atan(us[0])+pi*a) for a in j]); assert abs(dG(sig[None], C)).max() < 1e-7
            cnt += 1
            if ReG(sig[None], C)[0] >= hm: high += 1; continue
            w = (weight2 if n == 2 else weight3)(sig, C, hm); jump = max(jump, w[1]); dev = max(dev, w[2])
            if w[0]: res[j] = w[0]
        ok &= res == {(0,)*n: 1}; rough += jump >= 1.2
        print('  n=%d C=%.2f%+.2fi: %d critical points (%d above the maximum on R^n), nonzero |weight|: %s; largest step of the angle %.2f, |exp(i dIm G)-1|<%.0e' % (n, C.real, C.imag, cnt, high, res, jump, dev), flush=True)
    print('only the critical point without winding has nonzero weight:', 'PASS' if ok else 'FAIL')
    if rough: print('not fully resolved: for %d of %d values of C the angle has a step of 1.2 or more; the weights found there are no proof' % (rough, len(Cs)))
    return ok

def mode_proof():
    rng = np.random.default_rng(5); ok = True
    # (3.5): brane factor as an integral over length and boost angle (the l integral is done in closed form)
    worst = 0
    for mu, s in ((1.3, .4), (2.5, 1.7), (4, 3.), (1.1, 2.)):
        a = mu-.5
        ex = 2**(1-2*mu)*abs(gamma(a+1j*s))**2
        it = quad(lambda x: 2*2*gamma(2*a)*(4*math.cosh(x))**(-2*a)*math.cos(2*s*x), 0, 60/a, limit=2000)[0]
        l1 = quad(lambda l: math.exp(-a*l-4*math.exp(-l/2)*math.cosh(.7)), -30, 60/a, limit=500)[0]
        worst = max(worst, abs(it/ex-1), abs(l1/(2*gamma(2*a)*(4*math.cosh(.7))**(-2*a))-1))
    print('(3.5): largest relative deviation %.1e' % worst); ok &= worst < 1e-7
    phi = lambda u: (1+1j*u)*cmath.log(1+1j*u)+(1-1j*u)*cmath.log(1-1j*u)
    val = lambda C, n, p, u: p*u-C*u*u/2+n*phi(u)
    bad = 0; N = 200; gap = 1e9; I = []; Y = []
    for t in range(N):
        n = int(rng.integers(1, 8)); C = complex(10**rng.uniform(-2, 1), 10**rng.uniform(-2, 1.3)); q = []
        # C.1: exactly one solution for each p, its quadrant; gradient, value (C.2) and Hessian determinant at critical points with random integers m, m'
        for _ in range(6):
            Th = rng.uniform(0, 2*pi); m = rng.integers(-2, 3, n); mp_ = rng.integers(-2, 3, n); J = int((m-mp_).sum()); p = Th-2*pi*J
            r = roots(C, n, 1-p/(2*pi), 400, 120); q.append(len(r) == 1 and r[0].real*p > 0 and r[0].imag*p < 0)
            if not q[-1]: continue
            u = r[0]; y = cmath.log(1+1j*u)+2j*pi*m; yp = cmath.log(1-1j*u)+2j*pi*mp_
            S = Th*u-C*u*u/2+((1+1j*u)*y-np.exp(y)+(1-1j*u)*yp-np.exp(yp)).sum()                                               # (C.1)
            q.append(abs(Th-C*u+1j*(y-yp).sum()) < 1e-8*(1+abs(C*u)) and abs(S+2*n-val(C, n, p, u)-2j*pi*(m+mp_).sum()) < 1e-8*(1+abs(S)))
            H = np.diag(np.concatenate([[-C], -np.exp(y), -np.exp(yp)])); H[0, 1:n+1] = H[1:n+1, 0] = 1j; H[0, n+1:] = H[n+1:, 0] = -1j
            d = np.linalg.det(H); q.append(abs(d/((1+u*u)**n*(-C-2*n/(1+u*u)))-1) < 1e-6)
        # V'(p)=u(p), Re V increasing and Im V decreasing for p>0: follow u(p) from p=0
        P = np.linspace(0, 10*pi, 1001); u = 0j; U = [0j]
        for k in range(1, 1001):
            u = u+(P[k]-P[k-1])/(C+2*n/(1+u*u))
            for _ in range(50):
                d = (C*u+2*n*cmath.atan(u)-P[k])/(C+2*n/(1+u*u)); u -= d if abs(d) < .5*(.1+abs(u)) else d*.5*(.1+abs(u))/abs(d)
                if abs(d) < 1e-13*(1+abs(u)): break
            U.append(u)
        U = np.array(U); V = np.array([val(C, n, p, u) for p, u in zip(P, U)]); q.append((U.real[1:] > 0).all() and (U.imag[1:] < 0).all())
        q.append((np.diff(V.real) > 0).all() and (np.diff(V.imag) < 0).all()); h = V.real[::200]; gap = min(gap, np.diff(h).min())      # p=2 pi K, K=0..5
        q.append(np.abs((V[2:]-V[:-2])/(P[2]-P[0])-U[1:-1]).max() < 2e-3*(1+np.abs(U).max()))
        # C.2: delta(Theta) on [pi, 2 pi]
        d = V.imag[100:201]-V.imag[100::-1]; q.append(abs(d[0]) < 1e-12 and (np.diff(d) < 0).all() and abs(d[-1]-V.imag[200]) < 1e-12)
        I0 = V.imag[200]; q.append(abs(I0-F(u0(C, n), C, n).imag) < 1e-7*(1+abs(V[200])))
        if n >= 2:
            tau = C.imag; y1 = 2*pi/tau*(1-math.sqrt(1+tau*I0/(2*pi*pi))) if 1+tau*I0/(2*pi*pi) > 0 else 9                         # g(y_1)=Im F(u_0)
            I.append(I0); Y.append(y1); q.append(-2*pi < I0 < 0 < y1 < 1)
        bad += not all(q)
        if not all(q): print('   violated for n=%d, C=%s:' % (n, C), [i for i, k in enumerate(q) if not k])
    print('C.1: one solution u(p) for each p, critical values (C.2), Hessian (1+u^2)^n F\'\'(u), V\'(p)=u(p), Re V increasing and Im V decreasing;')
    print('     Re V(2 pi K)-Re V(2 pi (K-1)), K=1..5: at least %.2f' % gap)
    print('C.2: delta(Theta) decreases from 0 to Im F(u_0); for n>=2 Im F(u_0) in (%.3f, %.4f), y_1 in (%.4f, %.3f)' % (min(I), max(I), min(Y), max(Y)))
    print('%d of %d random (n,C), n<=7, violate a statement' % (bad, N)); ok &= bad == 0
    print('PASS' if ok else 'FAIL'); return ok

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'proof': r = mode_proof()
    elif m == 'n1': r = mode_n1()
    elif m == 'n1exact': r = mode_n1exact()
    else:
        if sys.argv[-1].startswith('max='): LIMIT = int(sys.argv.pop()[4:])
        a = [float(t) for t in sys.argv[2:]]
        r = mode_n(int(m[1]), [complex(p, q) for p, q in zip(a[::2], a[1::2])], 2 if m == 'n2' else 1)
    sys.exit(0 if r else 1)
