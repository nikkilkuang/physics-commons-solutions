"""Equation (2.5), Theorem 1(f), Theorem 2(e) and Appendix C.4: all lengths as variables.

The disk with n branes and N boundary pieces eps_j is cut into triangles.  Integral over all real lengths l (branes and diagonals) of
exp[-(mu-1/2) sum_branes l - 2 sum_corners e^{(l_opp-l-l')/2}], pieces: e^{l/2}=eps_j.  Scaled exponent: M S, M=mu-1/2, S = -sum_branes l - 2 sum_corners ...
All critical points: e^{l_ij/2} = (2/u) sin(w_j-w_i), a brane takes up arctan u, a piece arcsin(u eps_j/2), all together pi K.

usage: check1_all_lengths.py integral   (2.5) with complex pieces: integral over the lengths against the integral over s, the limit of small pieces (also under the integral over s), flips of diagonals
       check1_all_lengths.py space      the space X of complexified metrics: (C.8)-(C.12), dimension, |dS|^2 as a minimum over quadratic forms, for random complex polygons
       check1_all_lengths.py infinity   Lemma 8: smallest |dS|/(1+A) far out in X, for odd N, and for even N, where the bound fails
       check1_all_lengths.py points     equal pieces: ALL critical points (roots of polynomials), none lower than u_0
       check1_all_lengths.py heights    Lemma 7, pieces of equal modulus and different phases: inequalities of the proof, ALL critical points (few pieces), bound on their heights
       check1_all_lengths.py uniform    Lemma 7, equal pieces: one division for all emission times with |C|<=N, ALL critical points; a lower point appears for larger |C|
       check1_all_lengths.py saddle     explicit polygons with many pieces: u_0 and points with extra windings are critical, heights, limit; for tau=0 real lengths at the saddle and a concave real part
       check1_all_lengths.py laplace    independent of the proof: exact integral / (saddle u_0 + one loop) -> 1, also for unequal segments
       check1_all_lengths.py insertions independent of the proof: the same with random factors exp(sum a_e lambda_e) in the integral over R^D, so that contributions of different critical points cannot cancel
       check1_all_lengths.py thimble    independent of the proof: one brane, three pieces, finite M: integral over R^2 = integral over the thimble of u_0; example with pieces of different modulus, where a second point has weight 1
       check1_all_lengths.py times      Theorem 2(e), independent of the proof: integral over all lengths and the relative emission times together / (joint saddle + one loop) -> 1, also with random factors; other joint critical points"""
import sys, math, cmath
import numpy as np
pi = math.pi


def u_of(eps, n, K=1):
    """n arctan u + sum arcsin(u eps_j/2) = pi K, Re u>0; eps=None entries not allowed.  Continued from real pieces."""
    eps = np.asarray(eps, complex); u = 2*pi*K/(eps.real.sum()+2*n)
    for t in np.linspace(0, 1, 60):
        e = eps.real+1j*t*eps.imag
        for _ in range(100):
            d = (n*cmath.atan(u)+np.arcsin(u*e/2).sum()-pi*K)/(n/(1+u*u)+(e/2/np.sqrt(1-(u*e/2)**2)).sum()); u -= d if abs(d) < .3*abs(u) else .3*abs(u)*d/abs(d)
            if abs(d) < 1e-14*abs(u): break
    return u if abs(n*cmath.atan(u)+np.arcsin(u*eps/2).sum()-pi*K) < 1e-9 and u.real > 0 else None


V = lambda u, C, n: C*u*u/2+n*np.log(1+u*u)                                                    # V(2 pi K) of Appendix C.1 at u=u(2 pi K)


# ---------------------------------------------------------------- integral
def integral():
    from scipy.special import kve, loggamma
    s = np.arange(.005, 14, .01); lg = lambda mu: (1-2*mu)*math.log(2)+2*loggamma(mu-.5+1j*s).real; rho = s/(4*pi**2)*(1-np.exp(-4*pi*s))   # rho e^{-2 pi s}
    def kappa(e):
        a = 4/e; t = np.arange(-9, 9.001, .01)/abs(a)**.5*2; w = np.exp(-2*a*np.sinh(t/2)**2)
        return cmath.sqrt(a/2/pi)*cmath.exp(e/32)*(np.cos(2*np.outer(s, t))@w)*(t[1]-t[0])
    def spectral(n, mu, f): return np.sum(rho*np.exp(2*pi*s+n*lg(mu))*f)*.01                  # midpoint rule
    def grid(step):
        nonlocal h, l, d, p, x
        h = step; l = np.arange(-9, 26, h); d = l[:, None]-l[None]; p = (l[:, None]+l[None])/2; x = np.exp(-l/2)
    h = l = d = p = x = None
    piece = lambda e: np.exp(e/32-2*e*np.exp(-p)-8/e*np.sinh(d/4)**2)/cmath.sqrt(2*pi*e)*h     # one triangle with a piece, diagonal integrated
    def region(mu, eps):                                                                       # one brane and its segment: function of the length of the last diagonal
        g = np.exp(-(mu-.5)*l)/math.sqrt(2)+0j
        for e in eps: g = piece(e)@g
        return g
    tri = lambda a, b: np.array([a@np.exp(-2*(x[:, None]*x[None]/x[k]+x[:, None]/x[None]*x[k]+x[None]/x[:, None]*x[k]))@b for k in range(len(l))])/math.sqrt(2)*h*h
    ok = True
    for n, mu, segs in ((1, 1.5, [[.4+.5j, .3+.6j, .5+.2j, .35]]), (1, 2.5, [[.2+.9j, .3-.4j, .3+.2j, .2-.1j, .6]]), (2, 1.5, [[.4+.5j, .5+.2j], [.3+.8j, .4-.3j, .2+.3j]]), (2, 2., [[.5+1j]*3, [.5-1.2j]*3]),
                        (3, 1.4, [[.4+.6j]*2, [.4+.6j]*2, [.4+.6j]*2]), (3, 2., [[.6-1j], [.3+.7j, .5], [.2+.2j, .4+.8j]]), (4, 1.6, [[.5+.8j], [.4-.6j], [.3+.5j, .2], [.5]])):
        grid(.05 if n < 3 else .1)                                                             # trapezoidal rule, analytic integrand
        if n == 1:
            e = segs[0][-1]; l0 = 2*math.log(e); g = region(mu, segs[0][:-2]); e1 = segs[0][-2]   # the last piece is real and closes the polygon
            lhs = h*np.sum(np.exp(e1/32-2*e1*np.exp(-(l+l0)/2)-8/e1*np.sinh((l-l0)/4)**2)/cmath.sqrt(2*pi*e1)*g)*math.exp(4/e+e/32)/math.sqrt(pi*e)
        else:
            G = [region(mu, a) for a in segs]
            lhs = h*np.sum(G[0]*G[1]) if n == 2 else h*np.sum(tri(G[0], G[1])*G[2]) if n == 3 else h*np.sum(tri(G[0], G[1])*tri(G[2], G[3]))
        f = 1.
        for a in segs:
            for e in a: f = f*kappa(e)
        rhs = spectral(n, mu, f); r = abs(lhs/rhs-1); ok &= r < 1e-9
        print('n=%d, mu=%g, pieces %s: integral over the lengths / integral over s - 1 = %.1e' % (n, mu, ' | '.join(', '.join('%.3g%+.3gi' % (complex(e).real, complex(e).imag) for e in a) for a in segs), r), flush=True)
    grid(.05); ker = lambda e, a, b: np.exp(e/32-2*e*np.exp(-(a+b)/2)-8/e*np.sinh((a-b)/4)**2)/cmath.sqrt(2*pi*e)
    for a in ([.6, .5+.8j, .4+.3j, .5+.6j, .7], [.5, .6-.5j, .5+.9j, .4-.2j, .3+.3j, .8]):   # no branes: first and last piece real
        l1, l2 = 2*math.log(a[0]), 2*math.log(a[-1]); g = ker(a[1], l, l1)
        for e in a[2:-2]: g = piece(e)@g
        lhs = h*np.sum(ker(a[-2], l, l2)*g)*math.exp(4/a[0]+a[0]/32+4/a[-1]+a[-1]/32)/(pi*math.sqrt(a[0]*a[-1])); f = 1.
        for e in a: f = f*kappa(e)
        r = abs(lhs/spectral(0, 1.5, f)-1); ok &= r < 1e-9; print('n=0, pieces %s: integral over the lengths / integral over s - 1 = %.1e' % (', '.join('%.3g%+.3gi' % (complex(e).real, complex(e).imag) for e in a), r), flush=True)
    rng = np.random.default_rng(2); w = 0                                                      # flips: sum over the corners and measure do not depend on the triangulation
    for _ in range(300):
        m = int(rng.integers(4, 9)); X = np.sort(rng.normal(size=m)*3); Z = np.exp(rng.normal(size=m)); lam = np.abs(X[:, None]-X[None])/np.sqrt(Z[:, None]*Z[None])   # points of a horocycle picture: every real polygon
        def cut(i, j): return [] if j-i < 2 else (lambda k: [(i, k, j)]+cut(i, k)+cut(k, j))(int(rng.integers(i+1, j)))
        T = [sum(lam[i, j]/lam[i, k]/lam[k, j]+lam[i, k]/lam[i, j]/lam[k, j]+lam[k, j]/lam[i, j]/lam[i, k] for i, k, j in cut(0, m-1)) for _ in range(2)]
        i, j, k, q = sorted(rng.choice(m, 4, replace=False)); w = max(w, abs(T[0]/T[1]-1), abs(lam[i, k]*lam[j, q]/(lam[i, j]*lam[k, q]+lam[j, k]*lam[i, q])-1))
    ok &= w < 1e-9; print('300 random real polygons with 4 to 8 vertices, two random triangulations: sums over the corners agree, and lambda_13 lambda_24 = lambda_12 lambda_34+lambda_14 lambda_23, to %.1e' % w)
    for n, mu, b in ((1, 1.5, 2+3j), (2, 2., 1.5-2j), (3, 1.5, 1+2.5j)):
        ex = spectral(n, mu, np.exp(-b*s*s/2)); er = [abs(spectral(n, mu, kappa(b/N)**N)/ex-1) for N in (50, 100, 200, 400)]; ok &= er[-1] < 1e-2 and all(.4 < y/x < .6 for x, y in zip(er, er[1:]))
        print('small pieces, n=%d, mu=%g, b=%s: N=50, 100, 200, 400 equal pieces against (2.1): %s' % (n, mu, b, ' '.join('%.1e' % x for x in er)), flush=True)
    # the limit of small pieces may be taken under the integral over s: bound on |kappa| for all s (line Im t=a of the proof), and kappa e^{eps s^2/2}-1=O(eps) for bounded s^2|eps| (line through the saddle)
    m, w = 0, -9e9
    for _ in range(3000):
        r = 10**rng.uniform(-3, .3); f = rng.uniform(-1, 1)*(pi/2-10**rng.uniform(-3, 0)); q = 10**rng.uniform(-2, math.log10(8/r)); a = math.asin(math.cos(f)*math.sin(min(q*r/2, 1)))
        t = np.linspace(-1, 1, 20001)*min(12, 3+12*math.sqrt(r/math.cos(f))); z = t+1j*a; g = 2j*q*z-4/r*cmath.exp(-1j*f)*(np.cosh(z)-1); top = g.real.max(); m += 1
        k = .5*math.log(8/pi/r)+r*math.cos(f)/32+top+math.log(max(abs(np.exp(g-top).sum()), 1e-300)*(t[1]-t[0])/2); w = max(w, k+.5*math.log(math.cos(1)*math.cos(f))-r/32+math.cos(f)/3*min(q*q*r, 2*q))
    print('bound on |kappa_eps(s)|, %d random (eps,s) with |eps|=0.001..2, s<8/|eps|: largest log(|kappa|/bound) = %.2f' % (m, w)); ok &= w < 0; res = []
    for A in (1, 3, 6):
        for r in (1e-2, 1e-3, 1e-4):
            y = np.linspace(-13, 13, 5201); k = [cmath.sqrt(8/pi/e)*cmath.exp(e/32)*np.exp(2j*q*z-4/e*(np.cosh(z)-1)+e*q*q/2).sum()*cmath.sqrt(e/4)*(y[1]-y[0])/2 for e, q, z in
                 ((e, q, 1j*cmath.asin(q*e/2)+cmath.sqrt(e/4)*y) for e in (r*cmath.exp(1j*f) for f in (0, .7, 1.2, 1.5)) for q in (g*A/math.sqrt(r) for g in (0, .3, .6, 1)))]
            res.append(max(abs(x-1) for x in k)/r)
    ok &= all(.8 < res[i+2]/res[i] < 1.2 for i in (0, 3, 6)); print('|kappa e^{eps s^2/2}-1|/|eps|, largest value for s^2|eps|<=1, 9, 36 and |eps|=1e-2, 1e-3, 1e-4: %s' % ' | '.join(' '.join('%.3f' % x for x in res[i:i+3]) for i in (0, 3, 6)))
    return ok


# ---------------------------------------------------------------- the space X of complexified metrics
def space():
    """points of X: v_k in C^2, E_kl=det(v_k,v_l), v_{k+m}=-v_k, m=N+n"""
    rng = np.random.default_rng(1); det = lambda v, w: v[..., 0]*w[..., 1]-v[..., 1]*w[..., 0]; cn = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s); w = np.zeros(9); dims = 0
    def data(v): E = det(v, np.vstack([v[1:], -v[:1]])); V = np.vstack([-v[-1:], v, -v[:1]]); return E, det(V[:-2], V[2:])/(np.roll(E, 1)*E)               # sides E_k and a_k
    for c in range(300):
        m = int(rng.integers(3, 10)); v = cn(m, 2)*np.exp(rng.normal(size=(m, 1))); E, a = data(v); V = np.vstack([-v[-1:], v, -v[:1]]); dims += 1
        w[0] = max(w[0], np.abs(V[2:]/E[:, None]+V[:-2]/np.roll(E, 1)[:, None]-a[:, None]*v).max()/np.abs(a[:, None]*v).max())                               # (C.8)
        def tri(P): return [] if len(P) < 3 else (lambda k: [(P[0], P[k], P[-1])]+tri(P[:k+1])+tri(P[k:]))(int(rng.integers(1, len(P)-1)))
        s = np.zeros(m, complex); big = 0
        for T in tri(list(range(m))):
            for p in T: q, r = [x for x in T if x != p]; h = det(v[q], v[r])/(det(v[min(p, q)], v[max(p, q)])*det(v[min(p, r)], v[max(p, r)])); s[p] += h; big = max(big, abs(h))
        w[1] = max(w[1], np.abs(s-a).max()/big)                                                # sum of the corner terms at a point, any triangulation
        G = cn(2, 2); G = G+G.T; Q = np.einsum('ki,ij,kj->k', v, G, v); X = 2*np.einsum('ki,ij,kj->k', v, G, V[2:])/E; u = np.sqrt(4*np.linalg.det(G)); z = lambda x, y: np.abs(x-y).max()/(np.abs(x)+np.abs(y)).max()
        w[2] = max(w[2], z(a*Q, (np.roll(X, 1)+X)/2), z(X**2+u*u, 4*Q*np.roll(Q, -1)/E**2), abs(np.prod(X+1j*u)-np.prod(X-1j*u))/np.prod(np.abs(X)+abs(u)))   # (C.10)
        # tangent vectors: all variations of the v_k (central differences); branes: a random set of n sides, the other sides are pieces with fixed length
        n = int(rng.integers(0, m)); n -= n == 0 and m % 2 == 0; n = abs(n); br = np.zeros(m, bool); br[rng.permutation(m)[:n]] = True; h = 1e-6; J = []
        for k in range(m):
            for i in range(2): d = np.zeros((m, 2)); d[k, i] = h*np.abs(v[k]).max(); (Ep, ap), (Em, am) = data(v+d), data(v-d); J.append(np.concatenate([(ap-am)/2, np.log(Ep/Em)])/h)   # da_k, dlam_k=2 dlog E_k
        J = np.array(J).T; da, dl = J[:m], J[m:]; w[3] = max(w[3], np.abs(Q@da+X@dl/2).max()/(np.abs(Q)@np.abs(da)+np.abs(X)@np.abs(dl)).max())               # (C.11), all sides as variables
        U, S, Vh = np.linalg.svd(dl[~br]) if n < m else (0, np.zeros(0), np.eye(2*m)); K = Vh[len(S):].conj().T; W = np.concatenate([np.sqrt(1/(1+np.abs(a)**2)), np.ones(n)])      # variations with fixed pieces
        T = np.vstack([da, dl[br]])@K; sv = np.linalg.svd(W[:, None]*T, compute_uv=False); D = (m-n)+2*n-3; w[4] += sum(sv > 1e-6*np.linalg.norm(W[:m, None]*da)) != D                 # dimension of X
        q = np.exp(1j*rng.uniform(-pi, pi, m)); cov = np.concatenate([-2*q, -np.ones(n)]); B = np.linalg.svd(W[:, None]*T)[0][:, :D]; direct = np.linalg.norm((cov/W)@B)              # dS_t restricted to the tangent space
        M = np.stack([v[:, 0]**2, 2*v[:, 0]*v[:, 1], v[:, 1]**2], 1); Vn = V[2:]; R = np.stack([v[:, 0]*Vn[:, 0], v[:, 0]*Vn[:, 1]+v[:, 1]*Vn[:, 0], v[:, 1]*Vn[:, 1]], 1)*2/E[:, None]
        lhs = np.vstack([2*np.sqrt(1+np.abs(a)**2)[:, None]*M, R[br]]); rhs = np.concatenate([2*np.sqrt(1+np.abs(a)**2)*q, np.ones(n)]); x = np.linalg.lstsq(lhs, rhs, rcond=None)[0]; mini = np.linalg.norm(lhs@x-rhs)
        w[5] = max(w[5], abs(direct-mini)/np.linalg.norm(rhs))
    print('%d random complex polygons with 3 to 9 sides: (C.8) %.0e; corner terms at a point add up to a_k for a random triangulation %.0e; (C.10) %.0e; (C.11) %.0e (central differences)' % (dims, *w[:4]))
    print('  random sets of n sides as branes, the other N sides fixed: dimension N+2n-3 in all cases: %s; |dS_t|: norm on the tangent space against the minimum over Q %.0e' % ('yes' if w[4] == 0 else 'NO', w[5]))
    return max(w[:3]) < 1e-9 and w[3] < 1e-6 and w[4] == 0 and w[5] < 1e-6


def infinity():
    """coordinates on pairs (point of X, Q): u, Q_k, angles w: E_k=(2/u) sqrt(Q_k Q_{k+1}) sin(w), X_k=u cot(w).  Pieces: sin(w)=u eps_k/(2 sqrt(Q_k Q_{k+1})), cos(w) with sign sigma_k;
    branes: free, except that all angles add up to pi.  |dS_t|^2 = min over Q of 4 sum (1+|a_k|^2)|q_k-Q_k|^2 + sum |1-X_b|^2, a_k=(X_{k-1}+X_k)/(2 Q_k).  Real pieces eps, |q_k|=1"""
    rng = np.random.default_rng(4); ok = True; W = 600
    def value(x, sg, side, q, eps):                                                            # x: log u, log Q_k, angles of the branes but the last one; columns = walkers
        m = len(side); lu, lQ, al = x[0], x[1:m+1], x[m+1:]; u = np.exp(lu); Q = np.exp(lQ); X = np.zeros((m, x.shape[1]), complex); tot = al.sum(0)+0j; j = 0; last = None
        with np.errstate(all='ignore'):
            for k in range(m):
                if side[k]: s = u*eps/2*np.exp(-(lQ[k]+lQ[(k+1) % m])/2); c = 1j*s*np.sqrt(1-1/s**2); c = np.where(np.abs(s) < 1, np.sqrt(1-s*s), c)*sg[k]; X[k] = u*c/s; tot += np.where(np.abs(c+1j*s) >= np.abs(c-1j*s), -1j*np.log(np.where(np.abs(c+1j*s) >= np.abs(c-1j*s), c+1j*s, 1)), 1j*np.log(np.where(np.abs(c+1j*s) >= np.abs(c-1j*s), 1, c-1j*s)))
                elif j < len(al): X[k] = u/np.tan(al[j]); j += 1
                else: last = k
            X[last] = u/np.tan(pi-tot); a = (np.roll(X, 1, 0)+X)/(2*Q); f = np.sqrt((4*(1+np.abs(a)**2)*np.abs(q[:, None]-Q)**2).sum(0)+(np.abs(1-X[[k for k in range(m) if not side[k]]])**2).sum(0)); A = np.abs(a).max(0)
        return np.where(np.isfinite(f), f/(1+A), 9e9), np.where(np.isfinite(A), A, 0)
    for eps, segs in ((.5, (3,)), (.5, (1, 2)), (.3, (1, 1, 1)), (.5, (5,)), (.3, (2, 3)), (.5, (1, 1, 1, 2)), (.4, (3, 4)), (.5, (1, 1)), (.5, (2, 2))):
        side = sum(([False]+[True]*k for k in segs), []); m, n, N = len(side), len(segs), sum(segs); res = []
        for A0 in (1e2, 1e4, 1e6):
            best = 9e9
            for rep in range(3):
                q = np.exp(1j*rng.uniform(-pi, pi, m)) if rep else np.ones(m); sg = rng.choice([-1, 1], (m, W)); d = m+n; x = np.zeros((d, W), complex)     # rep=0: real pieces; else random phases q_k
                x[0] = np.log(A0)+rng.uniform(0, 3, W)+1j*rng.uniform(-pi, pi, W); x[1:m+1] = 1j*np.angle(q)[:, None]+rng.choice([.01, .3, 2], W)*(rng.normal(size=(m, W))+1j*rng.normal(size=(m, W))); x[m+1:] = pi/2*rng.choice([-1, 1], (n-1, W))+rng.choice([.01, 1], W)*(rng.normal(size=(n-1, W))+1j*rng.normal(size=(n-1, W)))
                f, A = value(x, sg, side, q, eps); f = np.where(A >= A0, f, 9e9); sc = np.full(W, .3)
                for it in range(500):
                    y = x+sc*(rng.normal(size=(d, W))+1j*rng.normal(size=(d, W)))*(rng.random((d, W)) < .5); g, B = value(y, sg, side, q, eps); up = (B >= A0) & (g < f); x = np.where(up, y, x); f = np.where(up, g, f); sc = np.where(up, sc*1.4, np.maximum(sc*.95, 1e-9))
                best = min(best, f.min())
            res.append(best)
        good = min(res) > .05 if N % 2 else True; ok &= good
        print('n=%d, pieces per segment %s, eps=%g: N=%d %s: smallest |dS|/(1+A) for A>=1e2, 1e4, 1e6: %s%s' % (n, segs, eps, N, 'odd' if N % 2 else 'even', ' '.join('%.2e' % x for x in res), '' if good else '   FAIL'), flush=True)
    # even N: two branes with angles pi/2, -pi/2, pairs of pieces with angles w, pi-w, all Q_k=1: X_b=0, so |dS|^2<=2 for every u
    for N in (2, 4, 6): u = 10**rng.uniform(1, 6, 5); eps = .5; s = u*eps/2+0j; X = u*np.sqrt(1-s*s)/s; side = [False]+[True]*(N//2)+[False]+[True]*(N//2); print('n=2, N=%d, all Q_k=1, X_b=0: |dS|<=1.415 at A = %s' % (N, ' '.join('%.0e' % (abs(x)*(1 if N > 4 else .5)) for x in np.sort_complex(X)[::-1])))
    return ok


# ---------------------------------------------------------------- polygons
class Polygon:
    """vertices 0..m-1; edge i joins i and i+1: None (brane) or a number (piece); tri: list of triangles"""
    def __init__(s, edges, tri):
        s.edges, s.tri, s.m = edges, tri, len(edges); s.n = sum(e is None for e in edges); s.eps = np.array([e for e in edges if e is not None], complex); assert len(tri) == s.m-2
        s.idx = {}; s.fix = {}
        for i, e in enumerate(edges):
            k = tuple(sorted((i, (i+1) % s.m)))
            if e is None: s.idx[k] = len(s.idx)
            else: s.fix[k] = complex(e)
        for t in tri:
            for k in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])):
                if k not in s.idx and k not in s.fix: s.idx[k] = len(s.idx)
        s.D = len(s.idx); assert s.D == len(s.eps)+2*s.n-3
        c = []                                                                                 # corners: opposite side, two adjacent sides
        for i, j, k in tri: c += [((j, k), (i, j), (i, k)), ((i, k), (i, j), (j, k)), ((i, j), (i, k), (j, k))]
        s.L = np.zeros((len(c), s.D)); s.c0 = np.zeros(len(c), complex); s.y0 = np.zeros(len(c)); two = 0
        for r, q in enumerate(c):
            for e, sg in zip(q, (.5, -.5, -.5)):
                if e in s.idx: s.L[r, s.idx[e]] += sg
                else: s.c0[r] += 2*sg*cmath.log(s.fix[e])
        s.b = np.zeros(s.D)
        for i, e in enumerate(edges):
            if e is None: s.b[s.idx[tuple(sorted((i, (i+1) % s.m)))]] = 1
    def h(s, z): return np.exp(s.L@z+s.c0)
    def S(s, z): return -s.b@z-2*s.h(z).sum()
    def grad(s, z): return -s.b-2*s.L.T@s.h(z)
    def hess(s, z): return -2*(s.L.T*s.h(z))@s.L
    def point(s, u, K=1):
        """critical point: z = 2 log f, f_ij = (2/u) sin(w_j-w_i).  For even K the sign of f changes at vertex 0 (l -> l+2 pi i, edge 0 is a brane)"""
        w = [0]
        for e in s.edges[:-1]: w.append(w[-1]+(cmath.atan(u) if e is None else cmath.asin(u*e/2)))
        z = np.zeros(s.D, complex)
        for (i, j), k in s.idx.items(): z[k] = 2*cmath.log(2*cmath.sin(w[j]-w[i])/u*(-1 if i == 0 and K % 2 == 0 else 1))
        return z, min(abs(cmath.sin(w[j]-w[i])) for i, j in s.idx)
    def phases(s, z): return np.abs(s.L@z.imag+s.c0.imag).max(), np.abs(s.c0.imag).max()        # largest |phase| of a corner term: shifted contour, original contour


def equal_times(levels, B, dt, eta, ne):
    """n branes at real times levels[a]*dt (integers), segment a: Euclidean piece, real-time pieces, Euclidean piece; the real-time pieces have the total real part eta*B.
    Triangles from geodesics between points at equal (or neighbouring) times."""
    n = len(levels); edges, lev = [], []
    for a in range(n):
        edges.append(None); lev.append(levels[a]); k = abs(levels[(a+1) % n]-levels[a]); sg = np.sign(levels[(a+1) % n]-levels[a]); r = eta*B if k else 0
        for _ in range(ne): edges.append((B-r)/2/ne); lev.append(levels[a])
        for j in range(k): edges.append(complex(r/k, dt*sg)); lev.append(levels[a]+sg*j)
        for _ in range(ne): edges.append((B-r)/2/ne); lev.append(levels[(a+1) % n])
    P = list(range(len(edges))); T = []
    while len(P) > 2:
        lo = min(lev[p] for p in P); s = next((i for i in range(len(P)) if lev[P[i]] == lo and lev[P[i-1]] > lo), None)
        if s is None: T += [tuple(sorted((P[0], P[i], P[i+1]))) for i in range(1, len(P)-1)]; break
        P = P[s:]+P[:s]; e = 1
        while e < len(P) and lev[P[e]] == lo: e += 1
        T += [tuple(sorted((P[0], P[i], P[i+1]))) for i in range(1, e-1)]; p, q = P[0], P[e-1]; rest = P[e:]                                                  # plateau at the lowest level
        if len(rest) == 0: break
        T.append(tuple(sorted((rest[-1], p, q))))
        if len(rest) > 1: T.append(tuple(sorted((rest[-1], q, rest[0]))))
        P = rest
    return Polygon(edges, T)


# ---------------------------------------------------------------- divisions and triangulations of the theorem
def divide(paths, eps0):
    """paths: for each segment a list of straight parts (complex numbers).  Pieces of equal modulus eps: pairs with phases arg +- phi; the longest part gets one straight piece more, so N is odd.
    eps between eps0/2 and eps0 is chosen so that the largest |phase| is as small as possible; it must be below pi/2"""
    big = max(((abs(p), a, i) for a, s in enumerate(paths) for i, p in enumerate(s)))[1:]
    def pieces(eps):
        out = []; w = 0
        for a, s in enumerate(paths):
            l = []
            for i, p in enumerate(s):
                o = (a, i) == big; L = abs(p)-eps*o; k = 2*math.ceil(L/(2*eps)-1e-9); phi = math.acos(min(1, L/(k*eps))); d = p/abs(p); l += [eps*d*cmath.exp(1j*phi), eps*d*cmath.exp(-1j*phi)]*(k//2)+[eps*d]*o; w = max(w, abs(cmath.phase(p))+phi)
            out.append(l)
        return w, out
    w, out = min((pieces(e) for e in np.linspace(.5, 1, 400)*eps0), key=lambda x: x[0]); assert w < pi/2-.005 and max(abs(sum(l)-sum(s)) for l, s in zip(out, paths)) < 1e-7*(1+sum(abs(p) for s in paths for p in s)), w
    return out


def polygon(segs):
    """n>=2: vertex p_a at the beginning of brane a, fan from p_a to all points of the segment behind it, and the polygon p_1...p_n (no triangle has two pieces).  n=0, 1: one fan"""
    edges, T, st = [], [], []
    if len(segs) == 1 and segs[0][0] is None: ps = segs[0][1:]; return Polygon(ps, [(0, i, i+1) for i in range(1, len(ps)-1)])                              # no branes: segs=[[None, pieces]]
    for s in segs: st.append(len(edges)); edges += [None]+list(s)
    for a, s in enumerate(segs):
        p, k = st[a], len(s); T += [(p, p+i, p+i+1) for i in range(1, k)]
        if len(segs) > 1: T.append(tuple(sorted((p, p+k, st[(a+1) % len(segs)]))))
    return Polygon(edges, T+[(0, st[a], st[a+1]) for a in range(1, len(segs)-1)])


def saddle():
    rng = np.random.default_rng(3); ok = True
    print('unequal segments, all emission times; pieces of equal modulus, N odd')
    for case in range(12):
        n = int(rng.integers(1, 6)); B = 10**rng.uniform(-1, .7); tau = B*10**rng.uniform(-.5, 1.2, n)*rng.choice([-1, 1], n); ere = case % 2 == 0; C = complex(n*B, tau.sum())
        paths = [[.25*B, .5*B+1j*t, .25*B] if ere else [complex(B, t)] for t in tau]; tot = sum(abs(p) for s in paths for p in s); u0 = u_of(np.full(4000, C/4000), n); eps = min(.2/abs(u0), tot/60)
        while True:                                                                            # smaller pieces until all phases are below pi/2
            try: segs = divide(paths, eps); break
            except AssertionError: eps *= .6
        Q = polygon(segs); u = u_of(Q.eps, n); z, _ = Q.point(u); g = np.abs(Q.grad(z)).max()/(1+np.abs(Q.h(z)).max()); S0 = Q.S(z); lim = S0+(4/Q.eps).sum()+2*n*(1+math.log(2))-V(u0, C, n); dev = math.hypot(lim.real, math.remainder(lim.imag, 2*pi)); hi = []
        good = g < 1e-7 and len(Q.eps) % 2 == 1 and np.abs(Q.c0.imag).max() < pi/2 or n == 1 and g < 1e-7
        for K in (2, 3, 4):
            uK = u_of(Q.eps, n, K)
            if uK is None: continue
            zK, reg = Q.point(uK, K)
            if reg < 1e-3: continue                                                            # a geodesic of length zero: not in this chart
            d = (Q.S(zK)-S0).real; hi.append(d); good &= np.abs(Q.grad(zK)).max()/(1+np.abs(Q.h(zK)).max()) < 1e-7 and d > 0
        ok &= good; print('n=%d, segments %s, path %s, N=%d, D=%d: |gradient at u_0|/largest term %.0e; |S_0-limit| %.1e; extra windings higher by %s%s' % (n, ' '.join('%.3g%+.3gi' % (B, t) for t in tau), 'Euclidean-real-Euclidean' if ere else 'straight', len(Q.eps), Q.D, g, dev, ' '.join('%.2f' % x for x in hi), '' if good else '   FAIL'), flush=True)
    print('tau=0: geodesics between points at equal or neighbouring times, gaps dt between the times')
    for _ in range(10):
        n = int(rng.integers(2, 6)); B = 10**rng.uniform(-1, .7); t = rng.integers(-3, 4, size=n); t[0] = 0; dt = min(10**rng.uniform(-.3, 1)*B, 3*B**.5)/3; out = []
        for fac in (4, 8, 16):                                                                 # the real part of the real-time pieces is 0.3 of their length
            Q = equal_times([int(x)*fac for x in t], B+.3*dt*np.abs(t-np.roll(t, 1)).max(), dt/fac, .3*dt, 2); C = Q.eps.sum(); u = u_of(Q.eps, n); z, _ = Q.point(u); H = 0
            for _ in range(20): x = rng.normal(size=Q.D)*rng.choice([.1, 1, 3]); H = max(H, np.linalg.eigvalsh(Q.hess(z.real+x).real).max()) if H else np.linalg.eigvalsh(Q.hess(z.real+x).real).max()
            out.append((np.abs(z.imag).max(), np.abs(Q.grad(z.real).real).max(), np.abs(Q.c0.imag).max(), H, Q.D, np.abs(Q.grad(z)).max()/(1+np.abs(Q.h(z)).max())))
        good = all(o[2] < pi/2 and o[3] < 0 and o[5] < 1e-9 for o in out) and (out[-1][0] < .6*out[0][0] or out[-1][0] < 1e-9); ok &= good
        print('n=%d, C=%.3g, emission times %s: gap dt=%.2g, %.2g, %.2g (D up to %d): largest |Im l| at the saddle %s; largest corner phase on the contour %.3f (< 1.571); largest eigenvalue of the second derivative of Re S on the contour %.1e%s'
              % (n, C.real, np.round(t*dt, 2).tolist(), dt/4, dt/8, dt/16, out[-1][4], ' '.join('%.3f' % o[0] for o in out), max(o[2] for o in out), max(o[3] for o in out), '' if good else '   FAIL'), flush=True)
    return ok


# ---------------------------------------------------------------- all critical points for equal pieces
def points():
    """w=e^{iA} for a piece, u=(w-1/w)/(i eps), m pieces with the other sign of cos A, N'=N-2m: ((w^2+eps w-1)/(-w^2+eps w+1))^n w^{2N'}=1, S=n log(1+u^2)-(4/eps)N' cos A"""
    from numpy.polynomial import polynomial as P
    rng = np.random.default_rng(5); tot = low = eq = 0; worst = 9e9
    for _ in range(300):
        n = int(rng.integers(0, 6)); C = 10**rng.uniform(-1.5, 1.5)*cmath.exp(1j*pi/2*rng.uniform(-1, 1)*.98); N = int(rng.integers(6, 40)); eps = C/N; u = u_of([eps]*N, n); assert u is not None and abs(u*eps) < 1.1
        S0 = n*cmath.log(1+u*u)-4*N/eps*cmath.cos(cmath.asin(u*eps/2)); seen = 0
        for Np in range(N, -1, -2):
            if n+Np == 0: continue
            A = B = np.array([1+0j])
            for _ in range(n): A = P.polymul(A, [-1, eps, 1]); B = P.polymul(B, [-1, -eps, 1])
            p = np.zeros(2*n+2*Np+1, complex); p[2*Np:] += A; p[:2*n+1] -= (-1)**n*B
            while abs(p[-1]) < 1e-14: p = p[:-1]
            for w in P.polyroots(p):
                if abs(w) < 1e-9: continue                                                     # factor w of the polynomial, no solution
                for _ in range(60):                                                            # Newton on the logarithm of the equation
                    a, b = w*w+eps*w-1, -w*w+eps*w+1; f = n*(cmath.log(a)-cmath.log(b))+2*Np*cmath.log(w); f = complex(f.real, math.remainder(f.imag, 2*pi)); d = f/(n*((2*w+eps)/a-(eps-2*w)/b)+2*Np/w)
                    w -= d if abs(d) < .1*abs(w) else .1*abs(w)*d/abs(d)
                    if abs(d) < 1e-13*abs(w): break
                else: raise RuntimeError('no convergence')
                x = (w-1/w)/(1j*eps)
                if abs(x) < 1e-6: continue                                                     # u=0 is not a critical point
                d = (n*cmath.log(1+x*x)-4*Np/eps*(w+1/w)/2-S0).real; tot += 1
                if Np == N and min(abs(x-u), abs(x+u)) < 1e-6*abs(u) and abs(d) < 1e-6*abs(S0): seen += 1; continue
                worst = min(worst, d); low += d <= 0
        eq += seen == 2                                                                        # (u,w) and (-u,1/w) are the same point
    print('equal pieces, 300 random (n,C,N), n<=5, 6<=N<40, |arg C|<=0.98 pi/2: %d roots; u_0 found in %d cases; other points not higher than u_0: %d; smallest difference of Re S: %.3f' % (tot, eq, low, worst))
    return low == 0 and eq == 300 and worst > 0


# ---------------------------------------------------------------- all critical points, pieces of equal modulus and different phases
def heights():
    """k_t = |difference of the numbers of pieces of type t with cos = +c_t and -c_t|: (1+iu)^n prod z_t^k_t = (1-iu)^n prod z_t^-k_t, z_t = s_t c_t+i w_t, w_t = u eps_t/2, c_t = sqrt(1-w_t^2), s_t = +-1"""
    from itertools import product
    rng = np.random.default_rng(5)
    # the inequalities at Re u=0
    Y = 10**rng.uniform(-3, 3, 200000); phi = pi/2*rng.random(200000); x = 1-Y**2; r = np.sqrt(x*x+4*Y**2*np.cos(phi)**2)                                                       # sin(theta) = i Y e^{i phi}, theta = a+ib
    b = np.arcsinh(np.sqrt(np.where(x > 0, 2*Y**2*np.cos(phi)**2/(np.abs(x)+r), (np.abs(x)+r)/2))); th = np.arcsin(1j*Y*np.exp(1j*phi)); assert np.max(np.abs(np.abs(th.imag)-b)) < 1e-6
    ca = Y*np.cos(phi)/np.sinh(b); p = np.sinh(b)/(np.cosh(b)+ca); q = np.sinh(b)*(np.cosh(b)+ca)/Y**2; R = np.arccosh(np.maximum(Y, 1)); kap = np.where(R > 1e-6, np.tanh(R)/np.maximum(R, 1e-300), 1.)
    m = [np.min((kap*b-p)/p), np.min(((p+q)/2-kap*b)/q), np.max(np.abs((q-p)*Y/2/np.cos(phi)-1))]
    print('inequalities at Re u=0, 200,000 random (Y,phi): p<=kappa b: smallest relative margin %.1e; kappa b<=(p+q)/2: %.1e; q-p=2 cos(phi)/Y up to %.0e' % tuple(m)); ok = m[0] > -1e-9 and m[1] > -1e-9 and m[2] < 1e-5

    def signs(n, k):                                                                           # for k_t=0 the sign does not matter; for n=0 all signs can be reversed
        l = list(product(*[(1, -1) if x else (1,) for x in k])); return [s for s in l if n or s[next(t for t in range(len(k)) if k[t])] == 1]

    def factors(u, n, k, e):                                                                   # logarithms of both sides and their derivatives, for all signs s
        w = [u*x/2 for x in e]; c = [np.sqrt(1-x*x+0j) for x in w]
        for s in signs(n, k):
            A = n*np.log(1+1j*u); B = n*np.log(1-1j*u); dA = n*1j/(1+1j*u); dB = -n*1j/(1-1j*u)
            for t in range(len(e)):
                a, b = s[t]*c[t]+1j*w[t], s[t]*c[t]-1j*w[t]; l = np.where(np.abs(a) >= np.abs(b), np.log(np.where(np.abs(a) >= np.abs(b), a, 1)), -np.log(np.where(np.abs(a) >= np.abs(b), 1, b)))   # a b=1
                A = A+k[t]*l; B = B-k[t]*l; d = 1j*k[t]*e[t]/2/(s[t]*c[t]); dA = dA+d; dB = dB-d
            yield s, A, B, dA, dB

    def roots(n, k, e):
        if n == 0 and sum(x > 0 for x in k) == 1: t = max(range(len(k)), key=lambda t: k[t]); return 2/e[t]*np.sin(pi*np.arange(1, k[t])/k[t])            # sin(k theta)=0
        # the product of the factors is a polynomial in u; all roots by the Ehrlich-Aberth iteration
        g = [sum(max(A.real, B.real)+math.log(abs(cmath.exp(A-max(A.real, B.real))-cmath.exp(B-max(A.real, B.real)))) for s, A, B, dA, dB in factors(np.complex128(r*1e7/abs(e[0])*cmath.exp(.7j)), n, k, e)) for r in (1, 2)]
        d = (g[1]-g[0])/math.log(2); m0 = len(signs(n, k)); assert abs(d-round(d)) < 1e-3; d = round(d)-m0                # u=0 is a root of every factor
        if d <= 0: return np.zeros(0, complex)
        for attempt in range(20):
            z = 2/abs(e[0])*rng.uniform(.05, 1.6, d)*np.exp(2j*pi*rng.random(d)); j = min(d, 2*n*m0); z[:j] = 3*(rng.normal(size=j)+1j*rng.normal(size=j))
            with np.errstate(all='ignore'):
                for _ in range(1500):
                    g = -m0/z
                    for s, A, B, dA, dB in factors(z, n, k, e): f = B-A; x = np.exp(-np.abs(f.real)-1j*np.sign(f.real)*f.imag); g = g+np.where(f.real > 0, (dA*x-dB)/(x-1), (dA-dB*np.exp(f))/(1-np.exp(f)))
                    D = z[:, None]-z[None]; np.fill_diagonal(D, 1); S = (1/D).sum(1)-1; st = np.where(np.isfinite(g), 1/(g-S), 0); st = np.where(np.abs(st) > .5*np.abs(z), st*.5*np.abs(z)/np.abs(st), st); z = z-st
                    if not np.all(np.isfinite(z)) or np.all(np.abs(st) < 1e-12*np.abs(z)): break
            np.fill_diagonal(D, 1e9)
            if np.all(np.isfinite(z)) and np.all(np.abs(st) < 1e-9*np.abs(z)) and np.all(np.abs(D).min(1) > 1e-9*np.abs(z)): return z
        raise RuntimeError('roots')

    def curve(n, e, Nt, top):                                                                  # from u=0, all angles 0, at total angle 0: u and V at total angle 2 pi K, while Re u>0 and Re V<top
        u = al = 0j; th = np.zeros(len(e), complex); out = []; K = 1
        while True:
            for i in range(400):
                du = 2*pi/400/(2*n*np.cos(al)**2+(Nt*e/np.cos(th)).sum()); u += du; th = th+du*e/2/np.cos(th); al += du*np.cos(al)**2
                for _ in range(5):
                    co = np.cos(th); rs = np.sin(th)-u*e/2; ra = (np.tan(al)-u)*np.cos(al)**2; du = -(2*n*(al-ra)+2*(Nt*(th-rs/co)).sum()-2*pi*(K-1+(i+1)/400))/(2*n*np.cos(al)**2+(Nt*e/co).sum())
                    u += du; th = th+(du*e/2-rs)/co; al += du*np.cos(al)**2-ra
                if not u.real > 0: return out
            v = (n*np.log(1+u*u)+(4/e*Nt*(1-np.cos(th))).sum()).real
            if v > top: return out
            out.append((u, v)); K += 1

    tot = low = bad = fine = 0; worst = 9e9
    for _ in range(100):
        n = int(rng.integers(0, 5)); T = int(rng.integers(1, 4)); Nt = rng.integers(1, {1: 14, 2: 7, 3: 4}[T]+1, T)
        if Nt.sum() < 3: continue
        ph = (pi/2-rng.uniform(.03, .8))*rng.uniform(-1, 1, T); eps = 10**rng.uniform(-1.7, 0); e = eps*np.exp(1j*ph); bound = 4*np.cos(ph).min()/eps; C = curve(n, e, Nt, 1.5*bound); below = []
        for k in product(*[range(N % 2, N+1, 2) for N in Nt]):
            if n == 0 and not any(k): continue
            z = roots(n, k, list(e)); z = z[(np.abs(z*z+1) > 1e-6) & (np.abs(z) > 1e-9)]
            for s, A, B, dA, dB in factors(z, n, k, list(e)):
                for u in z[np.abs(np.exp(A-B)-1) < 1e-6*(1+np.abs(dA-dB)*np.abs(z))]:
                    v = n*math.log(abs(1+u*u))+sum((4/e[t]*(Nt[t]-k[t]*s[t]*cmath.sqrt(1-(u*e[t]/2)**2))).real for t in range(T)); tot += 1
                    on = any(min(abs(u-x), abs(u+x)) < 1e-6*abs(u) and abs(v-y) < 1e-6*(1+abs(y)) for x, y in C)
                    if on: below.append(v)
                    else: worst = min(worst, v/bound); bad += v < bound
        low += len(below)
        if C and C[0][1] < bound: fine += 1; bad += bool(below) and min(below) < C[0][1]*(1-1e-9); bad += len(below) == 0
    print('all critical points for 100 random divisions, n<=4, pieces of equal modulus eps, up to three phases phi_t: %d points; %d on the curve through u_0; all others have Re V >= %.3f * 4 min cos(phi)/eps; Re V(u_0) is below this bound in %d divisions; violations: %d' % (tot, low, worst, fine, bad))
    # pieces of different modulus (n=2; m1 pieces of length e1 with angles pi-i b1, m2 of length e2 with angles i b2, u=iy, all lengths real): the lemma does not hold without equal modulus
    for m1, e1, m2, e2, lo, hi in ((51, .01, 1000, .0002, 100., 1e4), (250, 1/(250+.95*251), 251, .95/(250+.95*251), 1e6, 1e10)):
        f = lambda y: 2*math.atanh(1/y)-m1*math.asinh(y*e1/2)+m2*math.asinh(y*e2/2); assert f(lo)*f(hi) < 0
        for _ in range(200): mid = (lo+hi)/2; lo, hi = (mid, hi) if f(lo)*f(mid) > 0 else (lo, mid)
        v = 2*math.log(lo*lo-1)+4*m1/e1*(1+math.sqrt(1+(lo*e1/2)**2))+4*m2/e2*(1-math.sqrt(1+(lo*e2/2)**2)); u = u_of([e1]*m1+[e2]*m2, 2).real; v0 = 2*math.log(1+u*u)+4*m1/e1*(1-math.sqrt(1-(u*e1/2)**2))+4*m2/e2*(1-math.sqrt(1-(u*e2/2)**2))
        print('n=2, %d pieces of length %.5g and %d of length %.5g: critical point at u=%.6gi with Re V=%.6g, V(u_0)=%.5g' % (m1, e1, m2, e2, lo, v, v0))
    return ok and bad == 0 and worst >= 1


# ---------------------------------------------------------------- Lemma 7 for equal pieces: one division for all emission times with |C|<=N
def uniform():
    """Equal pieces C/N, C=B+iT.  Bound of the proof for the points that are not on the curve through u_0: Re V >= 4 N B/|C|^2 if |C|<=N.  (a) K=max_T Re V(u_0) |C|^2/B is finite and hardly depends on N, so N>K/4 is enough;
    Re V(u_0) falls with |T|, Re u>0 on the curve 0<Theta<=2 pi.  (b) this N, random T with |C|<=N: ALL critical points (roots of polynomials as in points).  (c) for |C| larger than a few N points near u=+-i are lower than u_0"""
    from numpy.polynomial import polynomial as P
    rng = np.random.default_rng(15); T = np.concatenate([[0], np.logspace(-2, 6, 200)]); ok = True; q = []; Ks = {}
    for n in range(6):
        for B in (.05, .15, .5, 1., 2., 5., 20.):
            C = B+1j*T; K = 0
            for N in (3, 5, 9, 25, 101, 1001):
                u = np.zeros(len(C), complex)
                for k in range(1, 401):                                                        # 2 n arctan u+2 N arcsin(u C/2N)=Theta, Theta from 0 to 2 pi
                    u = u+2*pi/400/(2*n/(1+u*u)+C/np.sqrt(1-(u*C/(2*N))**2))
                    for _ in range(4): w = u*C/(2*N); u = u-(2*n*np.arctan(u)+2*N*np.arcsin(w)-2*pi*k/400)/(2*n/(1+u*u)+C/np.sqrt(1-w*w))
                    ok &= bool((u.real > 0).all())
                w = u*C/(2*N); v = (n*np.log(1+u*u)+4*N*N/C*(1-np.sqrt(1-w*w))).real; ok &= bool(np.abs(2*n*np.arctan(u)+2*N*np.arcsin(w)-2*pi).max() < 1e-9 and (np.diff(v) < 1e-13*v[0]).all() and (v[T > .05] < v[0]).all()); K = max(K, (v*np.abs(C)**2/B).max())
            q.append(K/4/(pi**2/2*(1+2*n/B))); Ks[n, B] = K/4
    print('(a) n=0..5, Re C=0.05..20, 0<=|Im C|<=10^6, N=3..1001: Re V(u_0) falls with |Im C|; K/4 divided by (pi^2/2)(1+2n/Re C): between %.4f and %.4f%s' % (min(q), max(q), '' if ok else '   FAIL'), flush=True)

    def u0(n, C, N):                                                                           # (Re V, u) of u_0
        u = 0j
        for k in range(1, 401):
            u += 2*pi/400/(2*n/(1+u*u)+C/cmath.sqrt(1-(u*C/(2*N))**2))
            for _ in range(5): w = u*C/(2*N); u -= (2*n*cmath.atan(u)+2*N*cmath.asin(w)-2*pi*k/400)/(2*n/(1+u*u)+C/cmath.sqrt(1-w*w))
        w = u*C/(2*N); return (n*cmath.log(1+u*u)+4*N*N/C*(1-cmath.sqrt(1-w*w))).real, u

    def others(n, C, N):                                                                       # (Re V, u, on the curve through u_0) of all critical points with u != 0 except u_0, and the number of times that u_0 was found (2: (u,w) and (-u,1/w) are the same point)
        eps = C/N; out = []; v0, x0 = u0(n, C, N); found = 0
        for Np in range(N, 0, -2):
            A = D = np.array([1+0j])
            for _ in range(n): A = P.polymul(A, [-1, eps, 1]); D = P.polymul(D, [-1, -eps, 1])
            p = np.zeros(2*n+2*Np+1, complex); p[2*Np:] += A; p[:2*n+1] -= (-1)**n*D; z = P.polyroots(p); g = np.arange(len(p))
            for w in z:
                for _ in range(100):
                    a, c = w*w+eps*w-1, -w*w+eps*w+1; f = n*(cmath.log(a)-cmath.log(c))+2*Np*cmath.log(w); f = complex(f.real, math.remainder(f.imag, 2*pi)); d = f/(n*((2*w+eps)/a-(eps-2*w)/c)+2*Np/w); w -= d if abs(d) < .1*abs(w) else .1*abs(w)*d/abs(d)
                    if abs(d) < 1e-13*abs(w): break
                else: raise RuntimeError('no convergence')
                x = (w-1/w)/(1j*eps)
                if abs(x*eps) < 1e-7: continue
                v = (n*cmath.log(1+x*x)+4/eps*(N-Np*(w+1/w)/2)).real
                if Np == N and min(abs(x-x0), abs(x+x0)) < 1e-6*abs(x0) and abs(v-v0) < 1e-6*v0: found += 1
                else: Th = (2*n*cmath.atan(x)+2*N*cmath.asin(x*C/(2*N)))/(2*pi); out.append((v, x, Np == N and abs(Th-round(Th.real)) < 1e-6 and abs(round(Th.real)) > 1))   # third entry: on the curve through u_0
        return v0, found, out
    tot = seen = cases = on = 0; hi = 0; lo = gap = 9e9
    for (n, B), K in Ks.items():
        N = 2*int((K+1)//2)+1
        if N > 45 or B > .9*N: continue
        for t in math.sqrt(N*N-B*B)*np.concatenate([[1], rng.random(7), 10**rng.uniform(-2, 0, 7)])*rng.choice([-1, 1], 15):
            v0, found, v = others(n, B+1j*t, N); b = 4*N*B/(B*B+t*t); cases += 1; tot += found+len(v); seen += found == 2; hi = max(hi, v0/b); lo = min(lo, min(x[0] for x in v if not x[2])/b); on += sum(x[2] for x in v)//2; gap = min(gap, min(x[0] for x in v)/v0)
    good = seen == cases and lo >= 1 and hi < 1 and gap > 1; ok &= good
    print('(b) N = smallest odd number above K/4 (N=%d..45), 15 values of Im C with |C|<=N each: %d cases, %d roots; u_0 found in %d cases, Re V(u_0) / (4 N Re C/|C|^2) <= %.4f; %d points with extra windings on the curve through u_0; all others have Re V / (4 N Re C/|C|^2) >= %.4f; smallest Re V / Re V(u_0) of all points except u_0: %.3f%s' % (min(2*int((K+1)//2)+1 for K in Ks.values()), cases, tot, seen, hi, on, lo, gap, '' if good else '   FAIL'), flush=True)
    out = []
    for n, B, N in ((1, .5, 25), (1, 2., 11), (2, 1., 25), (3, 5., 11), (1, .5, 3), (2, .5, 3), (3, .5, 3)):
        for r in np.arange(1.2, 8, .05):
            v0, found, v = others(n, B+1j*math.sqrt((r*N)**2-B*B), N); l = min(v, key=lambda x: x[0])
            if l[0] < v0-1e-9: out.append('n=%d, Re C=%g, N=%d: |C|/N=%.2f, u=%.2f%+.2fi' % (n, B, N, r, l[1].real, l[1].imag)); break
    print('(c) smallest |C|/N (steps of 0.05) at which another critical point is lower than u_0: '+'; '.join(out)); ok &= len(out) == 7
    return ok


# ---------------------------------------------------------------- exact integral against the saddle
def logkappa(e, s):
    """log of kappa_e(s) = sqrt(8/(pi e)) exp(4/e+e/32) K_{2is}(4/e) for complex s: int dt exp(2ist-2a sinh^2(t/2)), a=4/e, along a path of descent through the saddle t_0=arcsinh(2is/a), Im t -> Im t_0 -+ arg a at the ends"""
    a = 4/e; t0 = np.arcsinh(2j*s/a)[:, None]; x = np.linspace(-1, 1, 1201)[None]*15/math.sqrt(abs(a)); b = cmath.phase(a); k = math.tan(b/2)/b if abs(b) > 1e-6 else .5
    t = t0+x-1j*b*np.tanh(k*x); dt = 1-1j*b*k/np.cosh(k*x)**2; E = lambda t: 2j*s[:, None]*t-2*a*np.sinh(t/2)**2; f = np.exp(E(t)-E(t0)); assert np.abs(f[:, [0, -1]]).max() < 1e-14 and np.abs(f).max() < 1.1
    return .5*np.log(a/2/pi)+e/32+E(t0)[:, 0]+np.log((f*dt).sum(1)*(x[0, 1]-x[0, 0]))


def laplace():
    """exact: int ds rho gamma^n prod kappa over the real line, moved to the line s = M(u_0+r e^{-i arg(C)/2}); no pole is crossed if it meets the imaginary axis below |u|=1.
    one loop: det of the second derivative at u_0, continued from real pieces |eps_j| along |eps_j| e^{i t phi_j}"""
    from scipy.special import loggamma
    import mpmath as mp
    mp.mp.dps = 40; rng = np.random.default_rng(6); w = [0, 0]
    for k in range(400):                                                                       # logkappa against K_{nu+1}(z)-K_{nu-1}(z) = (2 nu/z) K_nu(z), nu=2is, z=4/e, and for smaller z against the Bessel function of complex order
        M = 2.**rng.uniform(5, 11) if k < 360 else 4.; e = 10**rng.uniform(-1.3, -.7)*cmath.exp(1j*rng.uniform(-1.49, 1.49))/M; s = M*complex(rng.uniform(-4, 4.5), rng.uniform(-1.5, 1.5)); a, b, c = logkappa(e, s+np.array([-.5j, .5j, 0]))
        if k < 360: w[0] = max(w[0], abs(cmath.exp(a-c)-cmath.exp(b-c)-1j*s*e)/(abs(cmath.exp(a-c))+abs(s*e)))
        else: z = mp.mpc(4/e); w[1] = max(w[1], abs(complex(mp.sqrt(2*z/mp.pi)*mp.exp(z+mp.mpc(e)/32-mp.mpc(c))*mp.besselk(2j*mp.mpc(s), z))-1))
    print('kappa_e(s), complex e and s: recursion of the Bessel functions, 360 random cases, %.0e; against K_{2is}(4/e), 40 cases, %.0e' % tuple(w)); ok = max(w) < 1e-8
    ere = lambda B, t, r=.5: [B*(1-r)/2, complex(B*r, t), B*(1-r)/2]
    ph = lambda eps, *segs: [[eps*cmath.exp(1j*p) for p in s] for s in segs]
    cases = [('no branes, C=2+3i, Euclidean-real-Euclidean', [[None]+divide([ere(2, 3)], .08)[0]]), ('one replica, C=1+2i, same path', divide([ere(1, 2)], .03)), ('one replica, C=4-9i, same path', divide([ere(4, -9, .6)], .1)),
             ('n=2, C=0.5+1.5i, equal segments', divide([[.25+.75j]]*2, .04)), ('n=5, C=0.8+2i, equal segments', divide([[.16+.4j]]*5, .03)),
             ('n=3, C=1.5, emission times 0, 0.4, -0.2', divide([ere(.5, .4), ere(.5, -.6), ere(.5, .2)], .03)), ('n=4, C=2, emission times 0, 1, -0.5, 0.75', divide([ere(.5, 1), ere(.5, -1.5), ere(.5, 1.25), ere(.5, -.75)], .02))]
    cases += [('unequal', ph(*c)) for c in ((.12, (.55,), (-1.45,)*4+(-1.2,)*2), (.1, (-1.48,)*7, (1.48,)*8), (.15, (0., 1.45, 1.45, 0.), (-1.45,)*5), (.12, (1.5,)*3, (-1.5,)*5, (1.4,)), (.1, (1.45,)*4, (-1.45,)*6, (1.2, -1.2, .3)), (.15, (1.3,)*3, (-1.4,)*6, (.8, -.8), (1.45,)*4))]
    for name, segs in cases:
        prev = None; free = segs[0][0] is None
        for t in np.linspace(0, 1, 301):
            sg = [[e if e is None else abs(e)*cmath.exp(1j*t*cmath.phase(e)) for e in s] for s in segs]; Q = polygon(sg); u = u_of(Q.eps, Q.n); z, _ = Q.point(u); s, l = np.linalg.slogdet(-Q.hess(z)); v = l+1j*cmath.phase(s)
            if prev is None: assert abs(v.imag) < 1e-9
            else: v += 2j*pi*round((prev-v).imag/(2*pi)); assert abs(v-prev) < 1.5
            prev = v
        S0 = Q.S(z); C = Q.eps.sum(); ph = cmath.exp(-.5j*cmath.phase(C)); y = (u-u.real/ph.real*ph).imag; assert len(Q.eps) % 2 == 1 and (abs(y) < .9 or free); out = []
        for M in (32, 128, 512, 2048):
            r = np.linspace(-1, 1, 801)*12/math.sqrt(M*(abs(C)+2*Q.n/abs(1+u*u))); st = M*(u+ph*r); dr = M*ph*(r[1]-r[0]); assert np.abs(2*st*Q.eps.real.max()/(4*M)).max() < 5
            L = np.log(st/(4*pi**2))+2*pi*st+Q.n*(-2*M*math.log(2)+loggamma(M+1j*st)+loggamma(M-1j*st))
            for e, mult in zip(*np.unique(np.round(Q.eps, 13), return_counts=True)):
                L += mult*logkappa(e/M, st)
            lp = (-Q.n-len(Q.eps)/2+1)*math.log(2)+(4*M/Q.eps+Q.eps/(32*M)+np.log(M/(pi*Q.eps))/2).sum()+2*Q.n*M*math.log(M)+M*S0+Q.D*math.log(2*pi/M)/2-prev/2
            out.append(np.sum(np.exp(L-lp))*dr)
        d = [abs(v-1) for v in out]; good = d[0] < .05 and all(.2 < b/a < .3 for a, b in zip(d, d[1:])); ok &= good
        print('%s%s, N=%d, D=%d: exact / (saddle u_0 + one loop) for M=32, 128, 512, 2048: %s%s' % (name if name != 'unequal' else 'n=%d, unequal segments' % Q.n, ': C_a='+', '.join('%.3g%+.3gi' % (sum(s).real, sum(s).imag) for s in segs) if name == 'unequal' else '', len(Q.eps), Q.D, '  '.join('%.5f%+.5fi' % (v.real, v.imag) for v in out), '' if good else '   FAIL'), flush=True)
    return ok


# ---------------------------------------------------------------- critical points one by one
def insertions():
    """independent of the proof: the integral over R^D with the extra factor exp(sum_e a_e lambda_e), a_e random numbers, for all branes and diagonals e.  Different critical points get different factors, so their contributions cannot
    cancel each other.  Transfer matrices along the fans of polygon(); the last diagonal(s) are shared by the regions.  Against saddle u_0 + one loop with the factor exp(sum_e a_e lambda_e(u_0)), continued from real pieces"""
    from itertools import product
    rng = np.random.default_rng(8); ok = True; ph = lambda eps, *segs: [[eps*cmath.exp(1j*p) for p in s] for s in segs]
    for segs in (ph(.1, (.6,), (-1.3, -1.1)), ph(.1, (1.35, 1.1), (-1.35, -.4, 1.2)), ph(.12, (-1.3, -1.2, -1.3), (1.3, 1.2)), ph(.08, (1.3, 1.35, 0.), (-1.3, -1.35, -1.2, .5)), ph(.1, (.6, 0., 0.)), ph(.1, (-.6, -.5, .4, 0., 0.)), ph(.15, (1.2,), (-1.3,), (.9,)), ph(.12, (1.3, -.5), (-1.25,), (1.1, -1.3)), ph(.1, (1.2,), (-1.3,)), ph(.1, (1.3, -.4), (-1.2, .7))):
        prev = zp = None
        for t in np.linspace(0, 1, 201):
            Q = polygon([[abs(e)*cmath.exp(1j*t*cmath.phase(e)) for e in s] for s in segs]); u = u_of(Q.eps, Q.n); z, _ = Q.point(u)
            if zp is not None: z = z+4j*pi*np.round((zp-z).imag/(4*pi)); assert np.abs(z-zp).max() < 1
            s, l = np.linalg.slogdet(-Q.hess(z)); v = l+1j*cmath.phase(s); v += 0 if prev is None else 2j*pi*round((prev-v).imag/(2*pi)); assert prev is None or abs(v-prev) < 1; prev, zp = v, z
        a = rng.uniform(.1, .35, Q.D)*rng.choice([-1, 1], Q.D); n = Q.n; st = np.cumsum([0]+[1+len(s) for s in segs]); V0 = (Q.S(z)+(4/Q.eps).sum()).real; c0 = Q.eps.real.min()/abs(Q.eps[0]); key = lambda i, j: tuple(sorted((i, j))); out = [[], []]; loss = 0
        up = 9e9; e = Q.eps[:, None]; val = lambda u, c: n*np.log(np.abs(1+u*u))+(4/e*(1-c)).real.sum(0); v0 = val(np.array([u]), np.sqrt(1-(u*e/2)**2))[0]
        for sg in product((1, -1), repeat=len(e)):                                             # the lowest of the other critical points: Newton's method for all signs of cos(theta_j)
            y = 10**rng.uniform(-1, 2, 400)*np.exp(2j*pi*rng.random(400))
            with np.errstate(all='ignore'):
                for _ in range(80): c = np.array(sg)[:, None]*np.sqrt(1-(y*e/2)**2); F = n*(np.log(1+1j*y)-np.log(1-1j*y))+2*np.log(c+1j*y*e/2).sum(0); F -= 2j*pi*np.round(F.imag/(2*pi)); dy = F/(2j*n/(1+y*y)+(1j*e/c).sum(0)); y = y-dy*np.minimum(1, .3*np.abs(y)/np.abs(dy))
                q = (np.abs(F) < 1e-9) & (np.abs(y) > 1e-6) & (np.abs(1+y*y) > 1e-6) & ~((min(sg) == 1) & (np.minimum(np.abs(y-u), np.abs(y+u)) < 1e-6*abs(u))); up = min([up]+list(val(y, c)[q]-v0))
        for M in (4, 8, 16, 32):
            lo, hi = z.real.min()-3-6/math.sqrt(M), z.real.max()+3+36/M; h = .035/math.sqrt(M); x = np.arange(lo, hi, h); d = x[:, None]-x[None]; p = (x[:, None]+x[None])/2
            for use in (0, 1):
                w = lambda i, j: np.exp(use*a[Q.idx[key(i % Q.m, j % Q.m)]]*x); G = []; pre = (4*M/Q.eps).sum()-(4*M/Q.eps[-1] if n == 1 else 0)
                for r, s in enumerate(segs):
                    P = st[r]; g = np.exp(-M*(x-lo))*w(P, P+1)+0j; pre += M*lo; k = len(s)
                    for i, e in enumerate(s if n > 1 else s[:-2]):                              # triangle (P, P+1+i, P+2+i)
                        g = np.exp(-2*M*e*np.exp(-p)-8*M/e*np.sinh(d/4)**2)@g*h
                        if i < k-1: g = g*w(P, P+2+i)
                        top = np.abs(g).max(); g = g/top; pre -= math.log(top)
                    G.append(g)
                if n == 1: e1, e = segs[0][-2:]; l0 = 2*cmath.log(e); f = -2*M*e1*np.exp(-(x+l0)/2)-8*M/e1*np.sinh((x-l0)/4)**2; f, top = f-f.real.max(), f.real.max(); pre -= top; T = [G[0]*np.exp(f)*h]                # the last triangle has two pieces
                elif n == 2: T = [G[0]*G[1]*w(st[0], st[1])*h]
                else:
                    A, B, c = ((G[i]*w(st[i], st[(i+1) % 3]))[::4] for i in range(3)); y = np.exp(-x[::4]/2)      # the triangle p_1 p_2 p_3, coarser grid
                    T = (c[i]*A[:, None]*np.exp(-2*M*(y[:, None]*y[None]/y[i]+y[:, None]/y[None]*y[i]+y[None]/y[:, None]*y[i]))*B[None]*(4*h)**3 for i in range(len(y)))
                q = np.sum([(t.sum(), np.abs(t).sum()) for t in T], axis=0); val = complex(q[0]); loss = max(loss, q[1].real/abs(val)); out[use].append(cmath.exp(cmath.log(val)-M*Q.S(z)-pre-use*(a@z)-Q.D*math.log(2*pi/M)/2+prev/2))
        good = all(abs(o[-1]-1) < .08 and all(.35 < abs(y-1)/abs(x-1) < .65 for x, y in zip(o[1:], o[2:])) for o in out) and up > 0; ok &= good
        print('n=%d, N=%d, eps=%.2g, phases %s, D=%d: exact / (saddle u_0 + one loop), M=4, 8, 16, 32: without insertion %s; with insertion %s; the lowest other critical point is higher by %.2f M; cancellation in the last sum %.0e%s'
              % (n, len(Q.eps), abs(segs[0][0]), ' | '.join(' '.join('%.3g' % cmath.phase(e) for e in s) for s in segs), Q.D, *('  '.join('%.4f%+.4fi' % (v.real, v.imag) for v in o) for o in out), up, loss, '' if good else '   FAIL'), flush=True)
    return ok


# ---------------------------------------------------------------- whole thimbles for n=1, N=3
def thimble():
    """n=1, N=3, D=2.  Global coordinates on X: (q,r)=(E_02,E_13), brane p=E_01=(q r-e1 e3)/e2 (Ptolemy), S=-2 log p-2 sum a_k, volume form 4 dr dq/(e2 p).  The integral over R^2 (all lengths real, diagonal 02) at finite M against the
    integral over the whole thimble of u_0, followed down by steepest descent: equal for pieces of equal modulus.  For pieces of different modulus a lower critical point can have weight 1 (example)"""
    from scipy.interpolate import CubicSpline
    rng = np.random.default_rng(9); ok = True
    def setup(e):
        P = lambda q, r: (q*r-e[0]*e[2])/e[1]; S = lambda q, r: -2*np.log(P(q, r))-2*((r/e[2]+q/e[0])/P(q, r)+r/(e[0]*e[1])+q/(e[1]*e[2]))
        def g(y): q, r = y; p = P(q, r); c = -2/p+2*(r/e[2]+q/e[0])/p**2; return np.array([c*r/e[1]-2/(e[0]*p)-2/(e[1]*e[2]), c*q/e[1]-2/(e[2]*p)-2/(e[0]*e[1])])
        def H(y, h=1e-5): d = np.eye(2)*h; A = np.array([(g(y+d[i])-g(y-d[i])-1j*g(y+1j*d[i])+1j*g(y-1j*d[i]))/(4*h) for i in range(2)]); return (A+A.T)/2
        return P, S, g, H
    def flow(e, y0, Ms, nth, R, r0=1e-8):
        """int e^{M(S-S(y0))} over the thimble of y0 = int dr e^{-M r} int dtheta (volume form); steepest descent for the flat metric in which the second derivative at y0 is -1"""
        P, S, g, H = setup(e); A = -H(y0); d, W = np.linalg.eigh(np.block([[A.real, A.imag], [A.imag, -A.real]])); d, W = d[2:], W[:, 2:]; T = (W[:2]-1j*W[2:])/np.sqrt(d)   # Takagi: A = V d V^T, T = conj(V) d^{-1/2}
        th = np.arange(nth)*2*pi/nth; y = y0[:, None]+T@(math.sqrt(2*r0)*np.array([np.cos(th), np.sin(th)])); k = 1j*np.fft.fftfreq(nth, 1/nth); L = np.linspace(math.log(r0), math.log(R), 4001); dl = L[1]-L[0]; res = big = 0; eps = np.abs(y0).max()*.1
        def f(y): G = T.T@g(y); return -T@G.conj()/(np.abs(G)**2).sum(0)
        for i, l in enumerate(L):
            v = f(y); dy = np.fft.ifft(k*np.fft.fft(y)); F = (4/(e[1]*P(*y))*(v[1]*dy[0]-v[0]*dy[1])).mean()*2*pi; res = res+np.exp(-np.array(Ms)*math.exp(l))*F*math.exp(l)*dl*(.5 if i in (0, len(L)-1) else 1)
            if i < len(L)-1: h = math.exp(L[i+1])-math.exp(l); k2 = f(y+h/2*v); k3 = f(y+h/2*k2); y = y+h/6*(v+2*k2+2*k3+f(y+h*k3))
            if i % 10 == 9:                                                                    # new points on the closed curve S=S(y0)-r, equally spaced
                Y = np.concatenate([y, y[:, :1]], 1); D = np.diff(Y); B = np.abs(np.diff(P(*Y))/P(*y))+(np.abs(D)/(eps+np.abs(y))).sum(0); w = np.concatenate([[0], np.cumsum(B)]); y = CubicSpline(w, Y, axis=1, bc_type='periodic')(np.arange(nth)*w[-1]/nth)
                for j in range(5): q = S(*y)-S(*y0)+math.exp(L[i+1]); q = q-4j*pi*np.round(q.imag/(4*pi)); big = max(big, np.abs(q).max()/math.exp(L[i+1])); G = g(y); y = y-q*G.conj()/(np.abs(G)**2).sum(0)
        q = S(*y)-S(*y0)+R; assert np.abs(q-4j*pi*np.round(q.imag/(4*pi))).max() < 1e-3 and big < 2e-2, big
        g0 = 2*pi/Ms[-1]/cmath.sqrt(np.linalg.det(H(y0)))*4/(e[1]*P(*y0)); return res if abs(res[-1]-g0) < abs(res[-1]+g0) else -res
    def exact(e, Ms, S0, lo=-14, hi=24, h=.02):
        x = np.arange(lo, hi, h); p, q = np.exp(x/2)[:, None], np.exp(x/2)[None]; E = -2*np.log(p)-2*(p/(e[0]*q)+q/(e[0]*p)+e[0]/(p*q)+q/(e[1]*e[2])+e[1]/(e[2]*q)+e[2]/(e[1]*q))-S0; return np.array([np.exp(M*E).sum()*h*h for M in Ms])
    def u0(e):                                                                                 # maximum for the real pieces |e_j| (concave function of the two lengths), then the phases are turned on
        a = np.abs(e); x = np.zeros(2); f = lambda x: (lambda p, q: np.array([p/(a[0]*q), q/(a[0]*p), a[0]/(p*q), q/(a[1]*a[2]), a[1]/(a[2]*q), a[2]/(a[1]*q)]))(*np.exp(x/2)); B = np.array([[1, -1], [-1, 1], [-1, -1], [0, 1], [0, -1], [0, -1]])/2
        for _ in range(200): h = f(x); d = np.linalg.solve(2*(B.T*h)@B, np.array([1, 0])+2*B.T@h); x = x-d/max(1, np.abs(d).max())
        p, q = np.exp(x/2); y = np.array([q, (p*a[1]+a[0]*a[2])/q], complex); assert np.abs(d).max() < 1e-9
        for t in np.linspace(0, 1, 101):
            _, _, g, H = setup(a*np.exp(1j*t*np.angle(e)))
            for _ in range(6): y = y-np.linalg.solve(H(y), g(y))
        assert np.abs(g(y)).max() < 1e-6; return y
    sgn = lambda a, b: b if abs(a[-1]-b[-1]) < abs(a[-1]+b[-1]) else -b; fmt = lambda v: ' '.join('%.6f%+.6fi' % (x.real, x.imag) for x in v)
    for _ in range(6):                                                                         # equal moduli
        eps = 10**rng.uniform(-1.2, 0)
        while True:
            f = rng.uniform(-1.45, 1.45, 3)
            if abs(f[1]+f[2]) < 1.4: break
        e = eps*np.exp(1j*f); y = u0(e); Ms = (1, 2, 4); S0 = complex(setup(e)[1](*y)); I = exact(e, Ms, S0); J = sgn(I, flow(e, y, Ms, 1600, 21)); d = np.abs(I/J-1).max(); ok &= d < 1e-6
        print('equal moduli %.3g, phases %s: integral over R^2 / integral over the thimble of u_0 for M=1, 2, 4: %s%s' % (eps, ' '.join('%.3f' % x for x in f), fmt(I/J), '' if d < 1e-6 else '   FAIL'), flush=True)
    e = np.array([.2434, .3858, 1.1837])*np.exp(1j*np.array([.3505, .6905, -1.0088])); y = u0(e); Ms = (1, 2, 3, 4); S = setup(e)[1]; S0 = complex(S(*y)); z = np.array([.16537-.30508j, .93143+.50749j])     # different moduli
    for _ in range(9): z = z-np.linalg.solve(setup(e)[3](z), setup(e)[2](z))
    gr = np.abs(setup(e)[2](z)).max(); I = exact(e, Ms, S0); J = sgn(I, flow(e, y, Ms, 1600, 21)); K = flow(e, z, Ms, 1600, 21)*np.exp(np.array(Ms)*(S(*z)-S0)); q = (I-J)/K; q = q if q[-1].real > 0 else -q; good = np.abs(q-1).max() < 3e-3 and gr < 1e-9; ok &= good
    print('different moduli 0.2434, 0.3858, 1.1837, phases 0.3505, 0.6905, -1.0088: critical point at E_02=%.4f%+.4fi, E_13=%.4f%+.4fi (gradient %.0e) lower than u_0 by %.4f' % (z[0].real, z[0].imag, z[1].real, z[1].imag, gr, (S0-S(*z)).real))
    print('  integral over R^2 / integral over the thimble of u_0 for M=1, 2, 3, 4: %s; (difference) / (integral over the thimble of the lower point): %s%s' % (fmt(I/J), fmt(q), '' if good else '   FAIL'))
    return ok


# ---------------------------------------------------------------- all lengths and the emission times together
def times():
    """Theorem 2(e), independent of the proof.  Component B: m_B branes, N_B equal pieces C_B/N_B, sum_B C_B=n c, c=M beta.  Variables: all lengths of all components and the relative times, C_B=C_B^*+i eta_B, sum_B eta_B=0, where C_B^* is
    the value at the joint saddle.  The exponent is M sum_B V_B, V_B=-sum_b lam_b-2 A_B+4 N_B^2/C_B, A_B = sum of the corner terms; the factor prod_j eps_j^(-1/2) of (2.5) is included.  (With lam=lam'+2 log(C_B/C_B^*) the polygon in lam' does not depend on the times; this is used for the second derivative.)
    The integral over all variables (transfer matrices, trapezoidal rules) against joint saddle + one loop, without and with random factors exp(sum_e a_e lam_e+k_B eta_B).  All joint critical points: Newton's method from random starts.
    kc != 0: extra factor exp(M kc C_1).  It lifts one of the points with the angles (4 pi, 0) or (0, 4 pi) above the saddle, so with nonzero weight this point would dominate the integral.  Last lines: heights of such points for finer divisions, and how far the manifold of steepest descent of the times stays in Re C_B>0 (size of delta)"""
    from scipy.sparse import dia_matrix
    from scipy.optimize import fsolve
    rng = np.random.default_rng(12); ok = True
    def fsad(C, m, N):                                                                         # m arctan u+N arcsin(u C/2N)=pi, real C>0; third value: -dV/dC=(4/eps^2)(1-cos th)
        lo, hi = 0., 2*N/C
        for _ in range(100): u = (lo+hi)/2; lo, hi = (u, hi) if m*math.atan(u)+N*math.asin(min(1, u*C/(2*N))) < pi else (lo, u)
        s = min(1, u*C/(2*N)); return u, math.asin(s), u*u/(1+math.sqrt(1-s*s))
    def bisect(f, lo, hi):                                                                     # f decreasing
        for _ in range(100): x = math.sqrt(lo*hi); lo, hi = (x, hi) if f(x) > 0 else (lo, x)
        return x
    CofE = lambda e, m, N: bisect(lambda C: fsad(C, m, N)[2]-e, 1e-6, 1e3)
    def winding(blocks, c, kc, K):                                                             # height of the point with the angles 2 pi K_B minus that of the saddle; u_B: th_B=(pi K_B-m_B arctan u_B)/N_B, C_B=2 N_B sin(th_B)/u_B, continued from kc=0
        n = sum(m for m, _ in blocks); out = []
        for L in ((1, 1), K):
            f = lambda u: [(t := (pi*k-m*math.atan(x))/N, 2*N*math.sin(t)/x, x*x/(1+math.cos(t)), m*math.log(1+x*x)+2*N*x*math.tan(t/2)) for (m, N), k, x in zip(blocks, L, u)]
            g = lambda u, q: np.array([sum(a[1] for a in f(u))-n*c, f(u)[0][2]-f(u)[1][2]-q]); u = np.full(2, bisect(lambda x: 2*pi*sum(L)-n*c*x-2*n*math.atan(x), 1e-6, 1e6))
            for q in np.linspace(0, kc, 41): u = fsolve(g, u, args=(q,), xtol=1e-13)
            assert np.abs(g(u, kc)).max() < 1e-9; out.append(sum(a[3] for a in f(u))+kc*f(u)[0][1])
        return out[1]-out[0]
    def curve(ms, c, N):                                                                       # two components: curve of steepest descent of v=V_1(C_1)+V_2(n c-C_1) (values at u_0(C_B)) from the joint saddle, Im v=0, until Re C_B=0 or |C_B|=N for one B
        n = sum(ms); x = bisect(lambda x: 4*pi-n*c*x-2*n*math.atan(x), 1e-6, 1e6); C = complex((2*pi-2*ms[0]*math.atan(x))/x); u = [x+0j, x+0j]
        def w(C):                                                                              # v and dv/dC_1
            v = 0; d = []
            for b, (m, D) in enumerate(zip(ms, (C, n*c-C))):
                for _ in range(60):
                    s = u[b]*D/(2*N); du = (2*m*cmath.atan(u[b])+2*N*cmath.asin(s)-2*pi)/(2*m/(1+u[b]**2)+D/cmath.sqrt(1-s*s)); u[b] -= du
                    if abs(du) < 1e-14*abs(u[b]): break
                s = u[b]*D/(2*N); r = cmath.sqrt(1-s*s); v += m*cmath.log(1+u[b]**2)+u[b]**2*D/(1+r); d.append(-u[b]**2/(1+r))
            return v, d[0]-d[1]
        for _ in range(30): g = w(C)[1]; C -= 1e-6*g/((w(C+1e-6)[1]-g) or 1)
        C = complex(C.real); v0 = w(C)[0].real; lo = min(C.real, n*c-C.real); C += 1e-3j*lo
        while min(C.real, n*c-C.real) > 0 and max(abs(C), abs(n*c-C)) < N:
            g = w(C)[1]; C -= .02*min(abs(C), abs(n*c-C))*g.conjugate()/abs(g)
            for _ in range(3): v, g = w(C); C -= 1j*v.imag/g
            lo = min(lo, C.real, n*c-C.real)
        v = w(C)[0]; return v0, v.real, abs(v.imag), lo, C
    def fibre(Q, z, seg, eps, r, M, aa):
        """log of int d^D lam exp(-M sum_b (lam_b-z_b)-2 M A) prod(factors exp(aa_e (lam_e-z_e))) without and with the factors; pieces eps r.  Contour lam = x+2 i chi, x real, chi=arg(r)/2 (more for m=1 at large arg r, where one
        triangle has two pieces); this is the contour of the real lengths, rotated within the region of convergence"""
        m = len(seg); f = cmath.phase(r); chi = f/2 if m > 1 or abs(f) < .9 else 2*f-1.35*np.sign(f); er = eps*r; h = .3*math.sqrt(eps/M); x = np.arange(z.min()-3-6/math.sqrt(M), z.max()+3+36/M+2*math.log(abs(r)), h); W = (np.ones((Q.D, len(x))), np.exp(aa[:, None]*(x+2j*chi-z[:, None])))
        st = np.cumsum([0]+[1+s for s in seg]); key = lambda a, b: Q.idx[tuple(sorted((a % Q.m, b % Q.m)))]
        J = min(len(x)-1, int((1.4*max(abs(z[key(p, p+i)]-z[key(p, p+i+1)]) for p, s in zip(st, seg) for i in range(1, s+(m > 1)-(m == 1)))+9.2*math.sqrt(eps/M)*abs(r))/h)+1); o = np.arange(-J, J+1)
        K = dia_matrix((h*np.exp(-2*M*er*cmath.exp(-2j*chi)*np.exp(-o*h/2)[:, None]*np.exp(-x)-(8*M/er*np.sinh(o*h/4)**2)[:, None]), -o), shape=(len(x), len(x))); out = []
        for w in W:
            G = []; lg = 0.
            for t, s in enumerate(seg):
                p = st[t]; b = key(p, p+1); g = np.exp(-M*(x+2j*chi-z[b]))*w[b]
                for i in range(s if m > 1 else s-2):
                    g = K@g
                    if i < s-1: g = g*w[key(p, p+2+i)]
                    q = np.abs(g).max(); g = g/q; lg += math.log(q)
                G.append(g)
            if m == 1: E = np.exp(x/2+1j*chi); v = (G[0]*np.exp(-2*M*(E/er**2+2/E)+4*M/er)).sum()*h
            elif m == 2: v = (G[0]*G[1]*w[key(0, st[1])]).sum()*h
            else:                                                                              # the triangle p_1 p_2 p_3 (at the saddle the three functions are far below their maxima, so the cutoff must be low)
                k = max(1, int(.2/math.sqrt(M)/h)); A, B, C = (G[i]*w[key(st[i], st[(i+1) % 3])] for i in range(3)); ya, yb, yc = (np.arange(b[0], b[-1]+1, k) for b in (np.nonzero(np.abs(f) > 1e-26*np.abs(f).max())[0] for f in (A, B, C))); y = np.exp(-x/2); a, b = y[ya][:, None], y[yb][None]
                v = sum(C[i]*(A[ya]@(np.exp(-2*M*cmath.exp(-1j*chi)*(a*b/y[i]+a/b*y[i]+b/a*y[i]))@B[yb])) for i in yc)*(k*h)**3
            out.append(cmath.log(v)+lg)
        return out
    for blocks, c, Ms, kc in (([(1, 3), (1, 3)], .5, (4, 8, 16, 32), 0), ([(2, 3), (1, 3)], .3, (4, 8, 16, 32), 0), ([(2, 3), (1, 3)], 1., (4, 8, 16, 32), 0), ([(2, 5), (1, 5)], .5, (4, 8, 16, 32), 0), ([(2, 7), (1, 9)], .8, (4, 8, 16, 32), 0), ([(2, 3), (1, 3), (1, 3)], .4, (4, 8, 16), 0), ([(3, 5), (1, 3)], 1.5, (8, 16, 32), 0), ([(2, 3), (1, 3)], 1., (4, 8, 16, 32), .6), ([(2, 3), (1, 3)], 1., (4, 8, 16, 32), -.8)):
        n = sum(m for m, _ in blocks); k = len(blocks); e = bisect(lambda e: sum(CofE(e+kc*(i == 0), *b) for i, b in enumerate(blocks))-n*c, max(0, -kc)+1e-4, 1e4); P = []; S0 = 0; w = 0
        for q, (m, N) in enumerate(blocks):
            C = CofE(e+kc*(q == 0), m, N); u, th, ee = fsad(C, m, N); seg = [N//m+(i < N % m) for i in range(m)]; Q = polygon([[C/N]*s for s in seg]); z = Q.point(u)[0].real; A = Q.h(z).sum().real
            w = max(w, np.abs(Q.grad(z)).max(), abs(-2*m/C+2*A/C-4*N*N/C**2+e+kc*(q == 0))/e); S0 += Q.S(z).real+4*N*N/C; P.append((Q, C, z, 2*m/C**2-4*A/C**2+8*N*N/C**3, m, N, seg, u))
        D = sum(p[0].D for p in P); H = np.zeros((D+k-1, D+k-1), complex); R = np.vstack([np.eye(k-1), -np.ones((1, k-1))]); i = 0       # -(second derivative) in all lengths and eta=R y
        for (Q, C, z, dd, *_), r in zip(P, R): v = Q.b/C; H[i:i+Q.D, i:i+Q.D] = -Q.hess(z); H[i:i+Q.D, D:] += 1j*np.outer(v, r); H[D:, i:i+Q.D] += 1j*np.outer(r, v); H[D:, D:] += dd*np.outer(r, r); i += Q.D
        s, l = np.linalg.slogdet(H); ld = l+cmath.log(s); a = [rng.uniform(.1, .3, p[0].D)*rng.choice([-1, 1], p[0].D) for p in P]; kap = rng.uniform(-.3, .3, k); out = [[], []]; tail = 0; dds = [(fsad(p[1]*(1-1e-5), p[4], p[5])[2]-fsad(p[1]*(1+1e-5), p[4], p[5])[2])/(2e-5*p[1]) for p in P]   # -de/dC: width of the integral over the times
        for M in Ms:
            he = .4/math.sqrt(M*sum(dds)); ne = int((5+18/M**.5)/math.sqrt(M*sum(sorted(dds)[:2]))/he); eta = np.arange(-ne, ne+1)*he; F = []
            for q, ((Q, C, z, dd, m, N, seg, u), aa, kb) in enumerate(zip(P, a, kap)):
                eps = C/N; V = Q.S(z).real+4*N*N/C; f = []
                for y in eta: r = 1+1j*y/C; v = fibre(Q, z, seg, eps, r, M, aa); f.append([v[i]-M*(Q.b@z)+4*M/(eps*r)*(m == 1)-M*V+i*kb*y+1j*M*kc*(q == 0)*y-N/2*cmath.log(r) for i in (0, 1)])
                F.append(np.exp(np.array(f)).T)
            for i in (0, 1):
                g = F[0][i]
                for f in F[1:-1]: g = np.convolve(g, f[i])*he; g = g[(len(g)-1)//2-ne:(len(g)-1)//2+ne+1]
                g = g*F[-1][i][::-1]; tail = max(tail, abs(g[0])/abs(g).max(), abs(g[-1])/abs(g).max()); out[i].append(g.sum()*he*cmath.exp(ld/2-(D+k-1)*math.log(2*pi/M)/2))
        low = [0, 0, 9e9, 0]                                                                   # the other joint critical points: u_B, C_B with e^{i Theta_B}=1 and equal -dV_B/dC_B; p_B of the cos(theta_j) are negative
        if max(b[1] for b in blocks) <= 5 and k == 2 and kc == 0:
            seen = {}; v0 = sum(m*math.log(1+u*u)+4*N*N/C*(1-math.sqrt(1-(u*C/(2*N))**2)) for (Q, C, z, dd, m, N, seg, u) in P); (m1, N1), (m2, N2) = blocks; X0 = np.array([P[0][7], P[1][7], P[0][1]])
            for p1 in range(N1+1):
                for p2 in range(N2+1):
                    X = 10**rng.uniform(-1, 1.5, (4000, 3))*np.exp(2j*pi*rng.random((4000, 3)))
                    with np.errstate(all='ignore'):
                        for it in range(120):
                            Fs = []; Js = np.zeros((len(X), 3, 3), complex); es = []; vals = 0
                            for b, (m, N, p) in enumerate(((m1, N1, p1), (m2, N2, p2))):
                                u = X[:, b]; C = X[:, 2] if b == 0 else n*c-X[:, 2]; dC = 1 if b == 0 else -1; s = u*C/(2*N); cs = np.sqrt(1-s*s); kp = (N-2*p)/N
                                f = m*(np.log(1+1j*u)-np.log(1-1j*u))+2*(N-p)*np.log(cs+1j*s)+2*p*np.log(-cs+1j*s); Fs.append(f-2j*pi*np.round(f.imag/(2*pi))); g = 2j*N*kp/cs
                                Js[:, b, b] = 2j*m/(1+u*u)+g*C/(2*N); Js[:, b, 2] = g*u/(2*N)*dC; ee = 4*N*N/C**2*(1-cs*kp); es.append(ee); q = 4*N*N/C**2*kp*s/cs; Js[:, 2, b] = dC*q*C/(2*N); Js[:, 2, 2] += (-2*ee/C+q*u/(2*N)); vals = vals+m*np.log(np.abs(1+u*u))+(4*N*N/C*(1-cs*kp)).real
                            Fs.append(es[0]-es[1]); F_ = np.stack(Fs, 1); gd = np.isfinite(F_).all(1) & np.isfinite(Js).all((1, 2)) & (np.abs(np.linalg.det(np.where(np.isfinite(Js), Js, 0))) > 1e-300); X, F_, Js, vals = X[gd], F_[gd], Js[gd], vals[gd]
                            dX = np.linalg.solve(Js, F_[:, :, None])[:, :, 0]; X = X-dX*np.minimum(1, .3/(np.abs(dX)/np.abs(X)).max(1, keepdims=True))
                    y = (np.abs(F_).max(1) < 1e-9) & (np.abs(dX/X).max(1) < 1e-9) & (np.abs(X).min(1) > 1e-6) & (np.abs(X).max(1) < 1e6) & (np.abs(X[:, 2]-n*c) > 1e-6) & (np.abs(1+X[:, :2]**2).min(1) > 1e-6)
                    for x, v in zip(X[y], vals[y]):
                        if p1+p2 == 0 and abs(x[2]-X0[2]) < 1e-6 and np.abs(x[:2]**2-X0[:2]**2).max() < 1e-5: continue
                        seen[(p1, p2, *np.round([x[2].real, x[2].imag, (x[0]**2).real, (x[0]**2).imag, (x[1]**2).real, (x[1]**2).imag], 5))] = v-v0
            d = np.array(list(seen.values())); low = [len(d), int((d < -1e-7).sum()), min(d[d > -1e-7], default=0), min(d, default=0)]
        good = w < 1e-7 and all(abs(o[-1]-1) < .06 and all(abs(b-1) < max(.6*abs(a-1), .004) for a, b in zip(o[-3:], o[-2:])) for o in out); ok &= good
        print('blocks of %s replicas, N_B=%s, M beta=%g, %d lengths + %d times: C_B=%s at the saddle (|B| M beta=%s), gradient %.0e; integral / (joint saddle + one loop), M=%s: %s; with random factors: %s; integrand at the ends of the times %.0e%s%s' % ('+'.join(str(b[0]) for b in blocks), ', '.join(str(b[1]) for b in blocks), c, D, k-1,
              ' '.join('%.4f' % p[1] for p in P), ' '.join('%.4g' % (b[0]*c) for b in blocks), w, ' '.join(map(str, Ms)), '  '.join('%.4f' % v.real for v in out[0]), '  '.join('%.4f%+.4fi' % (v.real, v.imag) for v in out[1]), tail, '; %d other critical points found, %d of them lower, the lowest of the others higher by %.3f M' % tuple(low[:3]) if low[0] else '', ('; factor exp(%g M C_1): the points with the angles (4 pi, 0) and (0, 4 pi) are higher than the saddle by %.3f M and %.3f M' % (kc, winding(blocks, c, kc, (2, 0)), winding(blocks, c, kc, (0, 2))) if kc else '')+('' if good else '   FAIL')), flush=True)
    for c in (.3, 1.):                                                                         # fine division: height -(u^4/96) sum_B (C_B^3-C_B(saddle)^3)/N_B^2 for sum K_B=2
        u = bisect(lambda x: 4*pi-3*c*x-6*math.atan(x), 1e-6, 1e6); Ns = (3, 9, 33, 101); r = []
        for K in ((2, 0), (0, 2)):
            h = [winding([(2, N), (1, N)], c, 0, K) for N in Ns]; f = -u**4/96*sum(((2*pi*k-2*m*math.atan(u))/u)**3-((2*pi-2*m*math.atan(u))/u)**3 for k, m in zip(K, (2, 1)))/Ns[-1]**2; ok &= abs(h[-1]/f-1) < .01; r.append('(%d pi, %d pi): %s, leading order for N_B=%d: %.5f' % (2*K[0], 2*K[1], ' '.join('%.5f' % x for x in h), Ns[-1], f))
        h = [winding([(2, N), (1, N)], c, 0, (2, 1)) for N in Ns]; ok &= min(h) > 0
        print('blocks of 2+1 replicas, M beta=%g: heights/M above the saddle for N_B=%s of the points with the angles %s; (4 pi, 2 pi): %s' % (c, ' '.join(map(str, Ns)), '; '.join(r), ' '.join('%.2f' % x for x in h)))
    for ms, cs in (((1, 1), (.1, .5, 2.)), ((2, 1), (.3, .5, .8, 1., 2., 5., 20.)), ((2, 2), (.1, 1.))):
        for c in cs:
            r = [curve(ms, c, N) for N in (101, 10001)]; whole = [q[3] > 0 for q in r]; ok &= max(q[2] for q in r) < 1e-6 and whole == [ms[0] == ms[1] or c >= .8]*2 and (r[0][1] < .15 and r[1][1] < .002 if whole[0] else r[1][1] > 1)
            print('blocks of %d+%d replicas, M beta=%g, N_B=101, 10001: on the manifold of steepest descent of the times the real part falls from %.3f M, %.3f M to %.4g M, %.4g M, %s' % (*ms, c, r[0][0], r[1][0], r[0][1], r[1][1], 'where |C_B|=N_B; smallest Re C_B %.4f, %.4f' % (r[0][3], r[1][3]) if whole[0] else 'where Re C_B=0, C_1=%.3f%+.3fi' % (r[1][4].real, r[1][4].imag)))
    return ok


if __name__ == '__main__':
    r = {'integral': integral, 'space': space, 'infinity': infinity, 'points': points, 'heights': heights, 'uniform': uniform, 'saddle': saddle, 'laplace': laplace, 'insertions': insertions, 'thimble': thimble, 'times': times}[sys.argv[1]](); print('PASS' if r else 'FAIL'); sys.exit(0 if r else 1)
