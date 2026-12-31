"""Brute-force test of the estimates (i)-(vii) of Section 4.4 with the authors' own A_N (rebuilt with their function approximate_inverse) and the numbers of cert.json,
but with the referee's own H, D_xH, d_omega H in double precision and with a truncation far above J.  For random and extremal points x of the ball and random omega in
the cell every quantity is compared with its claimed bound; printed is the largest quotient (must be <= 1)."""
import sys, json, numpy as np
sys.path.insert(0, 'scratch/review_v1/B/solution/code')
import certify_curve as cc
from flint import arb
path = 'scratch/review_v1/B/solution/data/centers.json'; nodes, Ns = cc.load(path); cert = json.load(open('scratch/review_v1/B/work/cert.json'))
rng = np.random.default_rng(12345)

def own(tau, s, z, om, ks, Kout, colmax):
    """own evaluation: z on ks = -m..m (z_0 = 0).  Returns H, D (rows -Kout..Kout without 0, columns tau, s, |j| in 2..colmax), dH/domega, Phi-parts"""
    m = ks[-1]; e = lambda k: np.exp(-1j*np.asarray(k)*om); kr = np.arange(-Kout, Kout+1)
    def conv(a, b): 
        r = np.convolve(a, b); out = np.zeros(2*Kout+1, complex); q = min(Kout, 2*m); out[Kout-q:Kout+q+1] = r[2*m-q:2*m+q+1]; return out
    odd = ks % 2 != 0; p = e(ks)*z; po, pe, zo, ze = p*odd, p*~odd, z*odd, z*~odd
    zz = np.zeros(2*Kout+1, complex); zz[Kout-m:Kout+m+1] = z
    rest = conv(po, ze)+conv(pe, zo)+conv(pe, ze); oo = conv(po, zo); H = (1j*kr*tau+e(kr))*zz+oo+s*rest
    jp = ks*p; jo, je = jp*odd, jp*~odd
    dom = -1j*kr*e(kr)*zz-1j*(conv(jo, zo)+s*(conv(jo, ze)+conv(je, zo)+conv(je, ze)))
    j = np.r_[np.arange(-colmax, -1), np.arange(2, colmax+1)]; l = kr[:, None]-j[None, :]; ok = (abs(l) <= m) & (l != 0); zl = np.where(ok, z[np.where(ok, l+m, 0)], 0)
    c = np.where((j % 2 != 0)[None, :] & (l % 2 != 0), 1, s); D = c*(e(j)[None, :]+e(l))*zl
    D[j+Kout, np.arange(len(j))] += 1j*j*tau+e(j)
    D = np.column_stack([1j*kr*zz, rest, D]); keep = kr != 0; return H[keep], D[keep], dom[keep], j, kr[keep], rest

def run(i, trials=60, extreme=False):
    na, nb = nodes[i], nodes[i+1]; N = Ns[i]; c = cert[i]; n = c['n']; J = N+n; E, Y0, Z0, Z, M, rho = (c[q] for q in ('E', 'Y0', 'Z0', 'Z', 'M', 'rho'))
    fl = lambda v: float(v.mid()); cplx = lambda v: complex(fl(v.real), fl(v.imag))
    oa, ob = fl(na[0]), fl(nb[0]); d = ob-oa; pad = {k: cc.zero for k in range(-n, n+1) if k}
    za, zb = ({**pad, **x[3]} for x in (na, nb)); half = arb(1)/2; mid = ((na[1]+nb[1])/2, (na[2]+nb[2])/2, {k: (za[k]+zb[k])/2 for k in za}); omid = na[0]+half*(nb[0]-na[0])
    A_N, rows, kcols = cc.approximate_inverse(cc.DH(mid, omid, ['tau', 's']+list(range(2, J+1))), N); A = np.array([[cplx(A_N[r, q]) for q in range(2*N)] for r in range(2*N)]); taum = fl(mid[0])
    top = N+30; ks = np.arange(-top, top+1); arr = lambda z: np.array([0 if k == 0 or k not in z else cplx(z[k]) for k in ks])
    Za, Zb = arr(za), arr(zb); ta, tb, sa, sb = fl(na[1]), fl(nb[1]), fl(na[2]), fl(nb[2]); colmax = J+40; Kout = colmax+top
    j = np.r_[np.arange(-colmax, -1), np.arange(2, colmax+1)]; w = np.r_[16, 8, abs(j)].astype(float); kr = np.r_[np.arange(-Kout, 0), np.arange(1, Kout+1)]
    lowr = abs(kr) <= N; wl = np.r_[16, 8, abs(np.r_[np.arange(-N, -1), np.arange(2, N+1)])].astype(float); lowc = np.r_[True, True, abs(j) <= N]
    def Anorm(B, identity=False):
        """X-norms of the columns of A B, or of (I - A B) e_c"""
        lo = A@B[lowr]; hi = B[~lowr]/(1j*kr[~lowr][:, None]*taum)
        if identity:
            lo[np.arange(2*N), np.nonzero(lowc)[0]] -= 1; kh = kr[~lowr]
            for col in np.nonzero(~lowc)[0]: hi[np.nonzero(kh == j[col-2])[0][0], col] -= 1
        return wl@abs(lo)+(abs(kr[~lowr])[:, None]*abs(hi)).sum(0)
    z0 = max(abs(Za).sum(), abs(Zb).sum()); z1 = max((abs(ks)*abs(Za)).sum(), (abs(ks)*abs(Zb)).sum()); tail = (abs(tb-ta)/2+(1+2*z0)/(J+1))/taum
    vt, vs, V = (tb-ta)/d, (sb-sa)/d, (Zb-Za)/d; V0, V1 = abs(V).sum(), (abs(ks)*abs(V)).sum(); K = max(.5, (z0+E/4)/8)
    R = E*max(V1/16, 1+z0+z1/2+E/2+abs(vt)+V0+abs(vs)*(z0+E/4), (z0*z1+2*V0*z0)/8); vbar = np.r_[vt, vs, V[j+top] if colmax <= top else np.array([V[q+top] if abs(q) <= top else 0 for q in j])]
    q = dict.fromkeys(['(i)', '(ii)+(iii) Z0', '(iii) tail columns', '(iv)', '(4.7) Z', '(vi) R', '(4.8)', '(vii) Q'], 0.0)
    for t in np.linspace(0, 1, 41):
        H, D, dom, *_ = own(ta+t*(tb-ta), sa+t*(sb-sa), Za+t*(Zb-Za), oa+t*d, ks, Kout, colmax); q['(i)'] = max(q['(i)'], Anorm(H[:, None])[0]/Y0)
        if abs((t*40) % 5) < 1e-9:
            a = Anorm(D, True)/w; q['(ii)+(iii) Z0'] = max(q['(ii)+(iii) Z0'], a.max()/Z0); q['(iii) tail columns'] = max(q['(iii) tail columns'], a[np.r_[False, False, abs(j) > J]].max()/tail)
    ext = [(c0, ph0, t0) for c0 in range(2+top-1) for ph0 in ((0.0, np.pi/2) if c0 > 1 else (0.0,)) for t0 in (0.0, 0.5, 1.0)] if extreme else None
    for T in range(len(ext) if extreme else trials):
        t = rng.choice([0, 1, rng.random()]) if not extreme else ext[T][2]; tau, s, z, om = ta+t*(tb-ta), sa+t*(sb-sa), Za+t*(Zb-Za), oa+t*d
        w0 = np.zeros(2+top-1); kind = T % 6                                                   # weights of tau, s, pairs +-k (k = 2..top)
        if kind == 0: w0[0] = 1
        elif kind == 1: w0[1] = 1
        elif kind == 2: w0[2+rng.integers(0, 6)] = 1                                         # one low mode
        elif kind == 3: w0[2+rng.choice([n-2, n-1, N-2, N-1, top-2])] = 1                    # one high mode
        elif kind == 4: w0 = rng.dirichlet(np.full(len(w0), .05))
        else: a = rng.random(); w0[0], w0[1], w0[2+rng.integers(0, 3)] = rng.dirichlet([1, 1, 1])
        if extreme: w0 = np.zeros(2+top-1); w0[ext[T][0]] = 1
        w0 = w0/w0.sum()*E; sg = rng.choice([-1, 1], 2); th = sg[0]*w0[0]/16; sh = sg[1]*w0[1]/8; u = np.zeros(2*top+1, complex)
        for k in range(2, top+1):
            v = w0[k]/(2*k)*np.exp(1j*(ext[T][1] if extreme else rng.choice([0, np.pi/2, np.pi, rng.uniform(0, 2*np.pi)]))); u[top+k] = v; u[top-k] = v.conjugate()
        H1, D1, o1, _, _, Q1 = own(tau, s, z, om, ks, Kout, colmax); H2, D2, o2, _, _, Q2 = own(tau+th, s+sh, z+u, om, ks, Kout, colmax)
        q['(iv)'] = max(q['(iv)'], (abs(D2-D1).sum(0)/w).max()/(K*E)); q['(4.7) Z'] = max(q['(4.7) Z'], (Anorm(D2, True)/w).max()/Z)
        P1, P2 = o1+D1@vbar, o2+D2@vbar; q['(vi) R'] = max(q['(vi) R'], abs(P2-P1).sum()/R); q['(4.8)'] = max(q['(4.8)'], Anorm(P2[:, None])[0]/((1-Z)*rho))
        k1 = Kout+1; q['(vii) Q'] = max(q['(vii) Q'], abs(Q2[k1]-Q1[k1])/(E*z0+E*E/4))
    return q
if __name__ == '__main__':
    mode = sys.argv[1] == 'extreme'
    for i in [int(a) for a in sys.argv[(2 if mode else 1):]]: print('cell', i, 'extreme points' if mode else 'random points', {k: round(float(v), 4) for k, v in run(i, extreme=mode).items()}, flush=True)
