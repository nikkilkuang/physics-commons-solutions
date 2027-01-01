"""Sec. 9(vii), test 2: mean delay of the regions against the speed, for a finite and an infinite range of the response.
(1) graph: the random graph of graph_jumps.py (z = 6, J = 0.2, unit noise), (dg_i/dl)^2 = max(0, F_i), F_i = J sum_{j nn i} (g_i - g_j) + r g_i + g_i^3 - h(l) - s_i
(2) inf:   the same with J sum_j (g_i - g_j) -> z J (g_i - m), same r and J, i.e. the same double well of a single site; noise of standard deviation sig such that the static branch has about the same slope.
The field falls at a constant rate, h = h0 - c l, from a static state of the descending branch.  At given field and neighbours a site has the state of rest R_i = largest root of F_i = 0; g_i - R_i >= 0 is its lag.
   t_d = int <g_i - R_i> dl / (decrease of m)      mean delay of a site, weighted with the change of g.       In mean field F_s = Lam v with Lam = t_d (z J + dh_s/dm).
(3) kicks: N(a), number of sites on which a change of g_j by 1 acts with a force > a in the static state (other sites follow without jumps): a_ij = G_ij/(G_ii G_jj - G_ij^2), G = inverse of the matrix dF_i/dg_j
usage: graph_delay.py graph N seed c1,c2,.. [dt [r]]      graph_delay.py inf N sig c1,c2,.. [dt [r]]      graph_delay.py kicks N seed h [r]       output: graph_delay.out"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import sys, time, numpy as np
from numba import njit
from scipy.special import ndtri
from graph_jumps import Z, J, start, static, root
M1, M2 = -.4, .4            # window of m


@njit(cache=True)
def ramp(g, nb, s, r, h0, c, dt, nd, inf, out):
    """from h0 until m < M1.  out rows: h, m, <g-R>, <g-R> of the sites whose upper state does not exist any more; one row every nd steps"""
    N = len(g); z = nb.shape[1]; k = r+Z*J; y = np.zeros(N); S = np.zeros(N); dS = np.zeros(N); m = g.mean(); md = 0.; K = 0; xc = -2*(-k/3)**1.5; t = 0
    if not inf:
        for i in range(N):
            for a in range(z): S[i] += g[nb[i, a]]
    while K < out.shape[0]:
        h = h0-c*dt*(t+.5); dm = 0.
        for i in range(N):
            x = g[i]; A = Z*(m+.5*md) if inf else S[i]+.5*dS[i]; F = k*x+x**3-h-s[i]-J*A
            if F <= 0.: y[i] = 0.; continue
            lam = k+3*x*x; w = np.sqrt(F); d = -F/lam if (lam > 0 and lam*dt >= 2*w) else -dt*w+lam*dt*dt/4; y[i] = d; dm += d
        for i in range(N): g[i] += y[i]
        if not inf:
            for i in range(N):
                e = 0.
                for a in range(z): e += y[nb[i, a]]
                dS[i] = e; S[i] += e
        md = dm/N; m += md; t += 1
        if t % nd == 0:
            h = h0-c*dt*t; D = 0.; D1 = 0.
            for i in range(N):
                x = h+s[i]+J*(Z*m if inf else S[i]); e = g[i]-root(x, k); D += e; D1 += e if x < xc else 0.
            out[K, 0] = h; out[K, 1] = m; out[K, 2] = D/N; out[K, 3] = D1/N; K += 1
            if m < M1: break
    return K


def result(o, c, dt, nd, t0):
    u = (o[:, 1] < M2) & (o[:, 1] > M1); T = u.sum()*nd*dt; dm = o[u, 1].max()-o[u, 1].min(); B = np.array_split(np.where(u)[0], 10); q = [(o[b, 2].sum()*nd*dt/(o[b[0]-1, 1]-o[b[-1], 1])) for b in B]; w = [(o[b[0]-1, 1]-o[b[-1], 1])/dm for b in B]; td = o[u, 2].sum()*nd*dt/dm
    er = np.sqrt(np.sum((np.array(w)*(np.array(q)-td))**2)/.9/1)*1.; print(f'  c={c:.0e} dt={dt}: v={dm/T:.3e}   t_d={td:.4f} (scatter of 10 parts {er:.4f})   jumping sites only {o[u, 3].sum()*nd*dt/dm:.4f}   h={o[u, 0].max():.4f} ... {o[u, 0].min():.4f}   {time.time()-t0:.0f} s', flush=True)


def kicks(N, seed, h, r):
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    nb, s = start(N, seed); g = np.full(N, 20.); S = g[nb].sum(1)
    for x in (h+.3, h+.15, h+.07, h+.03, h): static(g, S, nb, s, r, x, 1e-6)
    k = r+Z*J+3*g*g; K = sp.diags(k)-J*sp.csr_matrix((np.ones(N*Z), (np.repeat(np.arange(N), Z), nb.ravel())), shape=(N, N)); P = sp.diags(1/k); Gii = 1/(k-J*J*(1/k[nb]).sum(1)); A = 10.**np.arange(-5, -.9, .5); C = []      # Gii of the other sites: nearest neighbours only
    for j in np.random.default_rng(1).integers(0, N, 60): e = np.zeros(N); e[j] = 1; c = sl.cg(K, e, rtol=1e-9, M=P, maxiter=3000)[0]; a = c/np.maximum(Gii*c[j]-c*c, 1e-30); a[j] = 0; C.append([(a > x).sum() for x in A]+[a.sum()])
    m = np.mean(C, 0); print(f'kicks: N={N} seed {seed} r={r} h={h}: <g>={g.mean():.3f};  sum of a = {m[-1]:.3f}\n   a    '+' '.join(f'{x:8.1e}' for x in A)+'\n   N(a) '+' '.join(f'{x:8.1f}' for x in m[:-1])+f'\n   N(a) ~ a^-psi between 1e-5 and 1e-1: psi = {np.log(m[0]/m[-2])/np.log(1e4):.2f}', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'kicks': kicks(int(float(sys.argv[2])), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]) if len(sys.argv) > 5 else -2.1); sys.exit()
    mode, N, a3, cs = sys.argv[1], int(float(sys.argv[2])), float(sys.argv[3]), [float(x) for x in sys.argv[4].split(',')]; dt = float(sys.argv[5]) if len(sys.argv) > 5 else .1; r = float(sys.argv[6]) if len(sys.argv) > 6 else -2.1; nd = max(1, round(1/dt)); k = r+Z*J
    if mode == 'graph':
        nb, s = start(N, int(a3)); g0 = np.full(N, 20.); S = g0[nb].sum(1); G = {}; h1 = -.348+.56*(r+2.1)                                             # steepest field of the static branch is about h1
        for x in (h1+.4, h1+.25, h1+.15, h1+.1, h1+.05, h1+.035): static(g0, S, nb, s, r, x, 1e-5); G[round(x-h1, 3)] = g0.copy()
        for c in cs: q = .1 if c > 5e-5 else .05 if c > 5e-6 else .035; t0 = time.time(); g = G[q].copy(); o = np.zeros((int(.2/c/dt/nd)+10, 4)); K = ramp(g, nb, s, r, h1+q, c, dt, nd, False, o); print(f'graph N={N} seed {int(a3)} r={r}', end=''); result(o[:K], c, dt, nd, t0)
    else:
        s = a3*ndtri((np.arange(N)+.5)/N); nb = np.zeros((1, 1), np.int32); um = np.linspace(-1, 1.5, 501); pm = np.array([np.mean([root(x+y, k) for y in s[::max(1, N//4000)]]) for x in um]); h = um-Z*J*pm; sl = np.gradient(h, pm); w = (pm > M1) & (pm < M2); print(f'infinite range N={N} sig={a3} r={r}: mean slope of the static branch in the window {(np.interp(M2, pm, h)-np.interp(M1, pm, h))/(M2-M1):.4f}', flush=True)
        gc = (-k/3)**.5; ua, ub = np.interp([M1, M2], pm, um); y = np.linspace(ua, ub, 2001); share = np.trapezoid(np.exp(-((-2*gc**3-y)/a3)**2/2)/np.sqrt(2*np.pi)/a3, y)*3*gc/(M2-M1); print(f'   share of the change of m made by jumps {share:.4f}; predicted growth of t_d per unit of ln(1/v) for v -> 0: share/(2 sqrt(3 g_c)) = {share/2/(3*gc)**.5:.4f}', flush=True)
        for c in cs: q = .7 if c > 5e-5 else .2 if c > 5e-6 else .1; t0 = time.time(); u0 = np.interp(M2+q, pm, um); g = np.array([root(x, k) for x in u0+s]); o = np.zeros((int(.4/c/dt/nd)+10, 4)); K = ramp(g, nb, s, r, u0-Z*J*g.mean(), c, dt, nd, True, o); print('inf', end=''); result(o[:K], c, dt, nd, t0)
