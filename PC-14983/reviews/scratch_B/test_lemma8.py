"""Search for a counterexample to Lemma 8: quadratic field with three saddles A1=(0,0),A2=(1,0),A3=(0,1) (affine normalisation),
an antisaddle N, and connections A1->A2->A3->A1 (or the reverse orientation is covered by time reversal), sides NOT straight.
Unknown: k=(p12,p13,p23,q12,q13,q23) on the unit sphere. Residuals: gaps on the rays from N through the midpoints of the sides.
Normal components on the three side lines: w3=q12 (y=0), w2=p13 (x=0), w1=p23+q23 (x+y=1). Lemma 8 <=> all three vanish at every solution."""
import os
os.environ['OMP_NUM_THREADS'] = '1'
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
A = np.array([[0., 0.], [1., 0.], [0., 1.]])

def mk(k):
    p12, p13, p23, q12, q13, q23 = k
    def f(s):
        x, y = s; u1 = 1-x-y
        return np.array([p12*u1*x+p13*u1*y+p23*x*y, q12*u1*x+q13*u1*y+q23*x*y])
    def J(s):
        x, y = s
        return np.array([[p12*(1-2*x-y)-p13*y+p23*y, -p12*x+p13*(1-x-2*y)+p23*x], [q12*(1-2*x-y)-q13*y+q23*y, -q12*x+q13*(1-x-2*y)+q23*x]])
    return f, J

def Npoint(k):
    p = np.array([k[0], k[1], k[2]]); q = np.array([k[3], k[4], k[5]])
    r = np.cross(p, q)               # ~ (1/u3, 1/u2, 1/u1)
    if np.any(r == 0): return None
    inv = 1/r; u3, u2, u1 = inv/np.sum(inv)
    return np.array([u2, u3]), np.array([u1, u2, u3])

def sep(f, J, z0, sgn, branch):
    w, V = np.linalg.eig(J(z0)); w = np.real(w); V = np.real(V)
    if w[0]*w[1] >= 0: return None
    i = int(np.argmax(w*sgn)); v = V[:, i]/np.linalg.norm(V[:, i])
    return branch*v

def crossing(f, z0, v, sgn, N, dirn):
    """first crossing with the ray N + r*dirn, r>0. returns r or None"""
    nrm = np.array([-dirn[1], dirn[0]])
    def rhs(t, s):
        a = sgn*f(s); n = np.hypot(*a); r = np.hypot(*(s-z0)); return a/(n+1e-300)*min(max(r, 1e-6), 1.)
    ev = lambda t, s: np.dot(s-N, nrm)
    ev.terminal = False
    big = lambda t, s: np.hypot(*(s-N))-30.; big.terminal = True
    sol = solve_ivp(rhs, (0, 35), z0+1e-6*v, method='RK45', rtol=1e-8, atol=1e-10, events=[ev, big])
    for y in sol.y_events[0]:
        r = np.dot(y-N, dirn)
        if r > 0: return r
    return None

def residual(k, br):
    f, J = mk(k); np_ = Npoint(k)
    if np_ is None: return None
    N, u = np_
    out = []
    for i in range(3):
        a, b = A[i], A[(i+1) % 3]; m = 0.5*(a+b); d = m-N; d = d/np.linalg.norm(d)
        va = sep(f, J, a, 1, 1); vb = sep(f, J, b, -1, 1)
        if va is None or vb is None: return None
        va = br[2*i]*va*np.sign(np.dot(va, b-a)+1e-300); vb = br[2*i+1]*vb*np.sign(np.dot(vb, a-b)+1e-300)
        ra = crossing(f, a, va, 1, N, d); rb = crossing(f, b, vb, -1, N, d)
        if ra is None or rb is None: return None
        out.append(np.log(ra/rb))
    return np.array(out)

def job(seed):
    rng = np.random.default_rng(seed); res = []
    for tr in range(400):
        k = rng.normal(size=6); k /= np.linalg.norm(k)
        f, J = mk(k)
        dets = [np.linalg.det(J(a)) for a in A]
        if max(dets) > -1e-3: continue
        N, u = Npoint(k)
        assert np.all(u > 0), (k, u)                      # claim 'N in the open triangle'
        assert np.linalg.det(J(N)) > 0
        br = [1]*6 if rng.random() < 0.5 else list(rng.choice([1, -1], size=6))
        r0 = residual(k, br)
        if r0 is None: continue
        def F(kk):
            kk = kk/np.linalg.norm(kk)
            f, J = mk(kk)
            if max(np.linalg.det(J(a)) for a in A) > -1e-6: return np.full(3, 10.)
            r = residual(kk, br)
            return np.full(3, 10.) if r is None else r
        try: s = least_squares(F, k, method='trf', diff_step=1e-5, max_nfev=18, xtol=1e-14, ftol=1e-16, gtol=1e-14)
        except Exception as e: continue
        kk = s.x/np.linalg.norm(s.x)
        res.append((np.max(np.abs(s.fun)), max(abs(kk[3]), abs(kk[1]), abs(kk[2]+kk[5])), tuple(br), kk))
        if len(res) >= 1: break
    return res

if __name__ == '__main__':
    import multiprocessing as mp
    seeds = range(int(sys.argv[1]), int(sys.argv[2]))
    import time; t0 = time.time(); R = []
    with mp.get_context('fork').Pool(90) as P:
        it = P.imap_unordered(job, seeds)
        while time.time()-t0 < 50:
            try: R += it.next(timeout=max(0.1, 50-(time.time()-t0)))
            except Exception as e: break
        P.terminate()
    sol = [r for r in R if r[0] < 1e-5]
    print('runs', len(R), ' solutions (all three gaps < 1e-5):', len(sol))
    print('largest normal component on the side lines among the solutions:', max([r[1] for r in sol]) if sol else None)
    bad = [r for r in sol if r[1] > 1e-3]
    print('curved solutions:', len(bad))
    for r in bad[:10]: print(r)
    from collections import Counter
    print('branches of the solutions', Counter(r[2] for r in sol))
