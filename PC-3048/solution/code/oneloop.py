"""One-loop correction to the uniform solution of   (dg/dl)^2 = -lap g + r g + g^3 - h - s ,  <ss> = Delta delta(x-y), d = 3.
With v = -dg0/dl, v^2 = W(g0) = r g0 + g0^3 - h :   dg_q = s_q v(l) u_q(l),  u_q' = -(q^2/2v) u_q + 1/(2 v^2),
  <g>_2 = v(l) int_0^l [ <(d_l dg)^2> - 3 g0 <dg^2> ] / (2 v^2) dl' .
Two momentum sums: the L^3 box with lattice constant a used in the simulation (lattice dispersion, q = 0 left out), and the continuum in infinite volume.
usage: oneloop.py nproc     (nproc = 0: only the two theoretical rows)"""
import numpy as np
def modes(L, a):
    i = np.arange(L//2+1); m = np.where((i == 0) | (i == L//2), 1.0, 2.0); e = (2-2*np.cos(2*np.pi*i/L))/a**2
    q2 = (e[:, None, None]+e[None, :, None]+e[None, None, :]).ravel(); w = (m[:, None, None]*m[None, :, None]*m[None, None, :]).ravel()
    u, inv = np.unique(np.round(q2, 9), return_inverse=True); return u, np.bincount(inv, w)/(L*a)**3
def continuum(n=1200, qmin=1e-4, qmax=3e3):
    """nodes for int d^3q/(2 pi)^3 (Gauss-Legendre in ln q)"""
    x, w = np.polynomial.legendre.leggauss(n); y = 0.5*(np.log(qmax/qmin)*x+np.log(qmax*qmin)); q = np.exp(y); return q*q, 0.5*np.log(qmax/qmin)*w*q**3/(2*np.pi**2)
def solve(r, h, q2, w, lmax, li=0.5, n=6000):
    """returns l, g0, v, <dg^2>/Delta, <(d_l dg)^2>/Delta, g2/Delta   (stops at mean-field arrest).
    The response y_q = dg_q/s_q = v u_q obeys  2 v y' = 1 - (q^2 + W'(g0)) y ; exponential step with coefficients at the midpoint."""
    W = lambda g: r*g+g**3-h; l = li; g = 4/li**2; v = np.sqrt(W(g)); y = np.full_like(q2, li**4/112); y = np.where(q2*li**4/112 > 1, 1/(q2+r+3*g*g), y)
    out = []; w2 = 0.0; fo = None
    for k in range(n):
        d = min(0.004*l*6000/n, (lmax-li)/n*2)
        rk = lambda g: -np.sqrt(max(W(g), 0.0)); k1 = rk(g); k2 = rk(g+d/2*k1); k3 = rk(g+d/2*k2); k4 = rk(g+d*k3); gn = g+d*(k1+2*k2+2*k3+k4)/6
        gm = g+d/2*k2; vm = np.sqrt(max(W(gm), 0)); vn = np.sqrt(max(W(gn), 0))
        if vn < 0.03: break
        c = q2+r+3*gm*gm; e = -np.expm1(-c*d/(2*vm)); y = y+(1/c-y)*e; g, v = gn, vn; l += d
        yp = (1-(q2+r+3*g*g)*y)/(2*v); s1 = w@y**2; s2 = w@yp**2; f = (s2-3*g*s1)/(2*v*v)
        w2 += d*(f if fo is None else 0.5*(f+fo)); fo = f; out.append([l, g, v, s1, s2, v*w2])
        if l >= lmax: break
    return np.array(out).T
if __name__ == '__main__':
    import os, sys; os.environ['NUMBA_NUM_THREADS'] = '1'; import lattice_fast as F, multiprocessing as mp
    L, a, h, r = 48, 0.25, -1.0, 0.0; dl = 0.01; grid = np.arange(1.0, 3.81, 0.4)
    def one(j):
        D, sd, sg = j; s = np.random.default_rng(sd).standard_normal((L, L, L), dtype=np.float32)*np.float32(np.sqrt(D)*a**-1.5); s -= s.mean()
        t, _, _ = F.run(L, a, r, h, 0, 4.0, dl=dl, frac=0.005, tol=1e-3, s=sg*s); return np.interp(grid, t[:, 0], t[:, 1])
    F.run(8, a, 0, 0, 1, 1.0); q2, w = modes(L, a); w = w*(q2 > 0)
    R = solve(r, h, q2, w, 4.0); pred = np.interp(grid, R[0], R[5]); g0 = np.interp(grid, R[0], R[1])
    print('l        ', ' '.join('%8.2f' % v for v in grid)); print('g_MF     ', ' '.join('%8.4f' % v for v in g0)); print('g2/Delta, box     ', ' '.join('%8.4f' % v for v in pred))
    for n, m in ((6000, 1200), (12000, 2400)):
        C = solve(r, h, *continuum(m), 4.0, n=n); print('g2/Delta, continuum', ' '.join('%8.4f' % v for v in np.interp(grid, C[0], C[5])), f'  ({n} steps, {m} momenta)', flush=True)
    if sys.argv[1] == '0': sys.exit()
    with mp.get_context('fork').Pool(int(sys.argv[1])) as p:
        ref = one((0.0, 1, 1))
        for D in (0.05, 0.1, 0.2, 0.4):
            js = [(D, sd, sg) for sd in range(6) for sg in (1, -1)]; c = np.array(p.map(one, js, chunksize=1)).reshape(6, 2, -1).mean(1)-ref
            print('D=%.2f lat' % D, ' '.join('%8.4f' % v for v in c.mean(0)/D), ' +- %.4f' % (c[:, -1].std()/D/6**.5), flush=True)
