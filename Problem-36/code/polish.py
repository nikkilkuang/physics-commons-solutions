"""Exact polishing: SQP on  min J  subject to the guarded admission bounds of check.py.

* objective: J at the checker's coarse grid (or fine), Gauss-Newton Hessian of J/J_k;
* constraints: sampled curvature (1024 nodes/coil), mean-square curvature, total length, coil-coil contacts, clearance,
  speed floor, fourth-derivative budget, current box.  The guard terms of check.py are included; the (tiny) differences
  between the sampled constraints and the exact bounds are measured with the exact replica (geom_exact) and lagged;
* Hessian of the Lagrangian of the constraints: exact (autodiff);
* QP subproblems: Mehrotra primal-dual interior point;  globalisation: l-infinity exact penalty per group + LM damping.
"""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '4')      # 16 cores only: never let BLAS take all visible cores
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import coilbase as cb, lm_engine2 as le, geom_exact as ge, gen
from geom_exact import cross, PI, PJ, PG, T, YS

NK = 1024
_b = cb.basis(NK)
G0, G1, G2, G3 = (jnp.asarray(v) for v in _b)
K4 = jnp.asarray(np.arange(1, 17) ** 4.0)
KK, KC, KS, KV = 128, 256, 128, 8         # numbers of selected curvature (per coil), contact, clearance, speed (per coil) constraints
hG = np.pi / ge.GEOM_N; STEP = 2 * np.pi / ge.POLY_N; g_ = 1e-9
GROUPS = ['L', 'M', 'K', 'cc', 'cs', 'v', 'd4', 'cur']
GID = np.concatenate([[0], [1] * 4, [2] * (4 * KK), [3] * KC, [4] * KS, [5] * (8 * KV), [6] * 4, [7] * 10]).astype(int)
KAPPA = 1.49578       # check.py: normalised current <= 2 MA  <=>  cur_i <= 1.49581 |sum_j link_j cur_j| (flux = 0.00627174 sum link_j cur_j when B.n ~ 0)


def over(I, lk):
    Ia = jnp.concatenate([jnp.ones(1), I]); return Ia - KAPPA * jnp.abs(lk @ Ia)

nrm = lambda z: jnp.sqrt(jnp.sum(z * z, -1) + 1e-300)


def curves(x):
    c = x[:396].reshape(4, 3, 33)
    return c, *(jnp.einsum('iak,qk->iqa', c, G) for G in (G0, G1, G2))


def lag_info(x):
    """exact bounds and the lagged corrections"""
    c, g, v, a = curves(x)
    ex = ge.geometry(c)
    w = jnp.einsum('iak,qk->iqa', c, G3)
    amp = jnp.sqrt(jnp.sum(c[:, :, 1::2] ** 2, 1)) + jnp.sqrt(jnp.sum(c[:, :, 2::2] ** 2, 1))
    acc = ex['sag'] - g_; acc = acc * 8 / STEP ** 2                       # A bound of check.py
    # jerk bound W recovered from A = max|a|+W h+g is ill-conditioned, recompute from samples (spectrally accurate)
    W = jnp.max(nrm(w), 1) + ex['d4'] * hG + g_
    lag = dict(A=acc, W=W)
    q = sampled(x, lag, None)
    lag['dK'] = ex['kmax'] - jnp.max(q['khi'], 1)
    lag['dM'] = ex['msc'] - q['M']
    lag['dL'] = jnp.sum(ex['L']) - q['L']
    lag['dV'] = ex['vmax'] - jnp.max(q['sp'], 1)
    lag['dW'] = ex['vmin'] - jnp.min(q['sp'], 1)
    pd = jnp.min(q['dist'], 1)
    lag['dcc'] = pd - ex['cc']
    lag['cover'] = ex['cover'] + ge.SCOV + g_
    return lag, ex


def contact(g, v):
    """for each unordered pair and node q of coil i: distance of the short segment around q to curve j (nearest node, line-line)"""
    a = g[PI]; va = v[PI]; Tn = T[PG][:, None, :]
    b = g[PJ] * Tn; vb = v[PJ] * Tn
    def one(ab):
        a, b = ab
        d2 = jnp.sum(a * a, -1)[:, None] + jnp.sum(b * b, -1)[None] - 2 * a @ b.T
        return jnp.argmin(d2, -1)
    j = jax.lax.stop_gradient(jax.lax.map(one, (a, b), batch_size=16))
    return j


def pair_dist(g, v, ip, iq, jq):
    a = g[PI[ip], iq]; va = v[PI[ip], iq]; Tn = T[PG[ip]]
    b = g[PJ[ip], jq] * Tn; vb = v[PJ[ip], jq] * Tn
    de = a - b
    A = jnp.sum(va * va, -1); C = jnp.sum(vb * vb, -1); B = jnp.sum(va * vb, -1); da = jnp.sum(de * va, -1); db = jnp.sum(de * vb, -1)
    h = np.pi / NK
    p = jnp.clip((B * db - C * da) / (A * C - B * B + 1e-9 * A * C), -h, h); r = jnp.clip((db + p * B) / C, -2 * h, 2 * h)
    p, r = jax.lax.stop_gradient(p), jax.lax.stop_gradient(r)
    return nrm(de + p[..., None] * va - r[..., None] * vb)


def khigh(v, a, A, W):
    sp = nrm(v); up = sp + A * hG + g_; lo = sp - A * hG - g_
    return (nrm(cross(v, a)) + up * W * hG + g_) / lo ** 3 + g_, sp, up


def sampled(x, lag, sel):
    c, g, v, a = curves(x)
    A, W = lag['A'][:, None], lag['W'][:, None]
    khi, sp, up = khigh(v, a, A, W)
    Li = 2 * np.pi * jnp.mean(sp, 1); err = np.pi ** 2 * lag['A'] / ge.GEOM_N + g_
    M = 2 * np.pi * jnp.mean(khi ** 2 * up, 1) / (Li - err) + g_
    out = dict(khi=khi, M=M, L=jnp.sum(Li + err), sp=sp)
    if sel is None:
        j = contact(g, v); npair, nq = j.shape
        ip = jnp.repeat(jnp.arange(npair), nq); iq = jnp.tile(jnp.arange(nq), npair)
        out['dist'] = pair_dist(g, v, ip, iq, j.reshape(-1)).reshape(npair, nq); out['jnear'] = j
        gg = g.reshape(-1, 3)
        def near(p):
            d2 = jnp.sum((p[None] - YS) ** 2, -1); val, k = jax.lax.top_k(-d2, 2); return jnp.sqrt(-val), k
        out['ds'], out['ks'] = jax.lax.map(near, gg, batch_size=256)
    return out


def select(x, lag):
    q = sampled(x, lag, None)
    _, ik = jax.lax.top_k(q['khi'], KK)
    m = (q['dist'] - lag['dcc'][:, None]).reshape(-1)
    _, icc = jax.lax.top_k(-m, KC); ip, iq = icc // NK, icc % NK
    jq = q['jnear'].reshape(-1)[icc]
    dm = (q['ds'] - jnp.repeat(lag['cover'], NK)[:, None]).reshape(-1)
    _, ics = jax.lax.top_k(-dm, KS); inode = ics // 2; kpt = q['ks'].reshape(-1)[ics]
    _, iv = jax.lax.top_k(-q['sp'], KV)
    _, iw = jax.lax.top_k(q['sp'], KV)
    return dict(ik=ik, ip=ip, iq=iq, jq=jq, inode=inode, kpt=kpt, iv=iv, iw=iw), q


def cons(x, lag, sel, lim):
    """selected constraints c(x) <= 0, order as GID"""
    c, g, v, a = curves(x)
    A, W = lag['A'][:, None], lag['W'][:, None]
    khi, sp, up = khigh(v, a, A, W)
    Li = 2 * np.pi * jnp.mean(sp, 1); err = np.pi ** 2 * lag['A'] / ge.GEOM_N + g_
    M = 2 * np.pi * jnp.mean(khi ** 2 * up, 1) / (Li - err) + g_ + lag['dM']
    cL = jnp.sum(Li + err) + lag['dL'] - lim['L']
    cK = jnp.take_along_axis(khi, sel['ik'], 1) + lag['dK'][:, None] - lim['K']
    dc = pair_dist(g, v, sel['ip'], sel['iq'], sel['jq'])
    cC = lim['cc'] + lag['dcc'][sel['ip']] - dc
    gg = g.reshape(-1, 3)[sel['inode']]
    cS = lim['cs'] + lag['cover'][sel['inode'] // NK] - nrm(gg - YS[sel['kpt']])
    vfl = jnp.maximum(lim['vmin'], lag['A'] * STEP + 2 * g_) - lag['dW']
    cV = vfl[:, None] - jnp.take_along_axis(sp, sel['iv'], 1)
    cW = jnp.take_along_axis(sp, sel['iw'], 1) + lag['dV'][:, None] - lim['vmax']
    cV = jnp.concatenate([cV, cW], 1)
    amp = jnp.sqrt(jnp.sum(c[:, :, 1::2] ** 2, 1) + 1e-24) + jnp.sqrt(jnp.sum(c[:, :, 2::2] ** 2, 1) + 1e-24)
    cD = (amp @ K4 + g_ - lim['d4']) / 5000.0
    I = x[396:]
    return jnp.concatenate([cL[None], M - lim['M'], cK.reshape(-1), cC, cS, cV.reshape(-1), cD, I - 1.5, 0.5 - I, over(I, lag['lk'])])


def viol_exact(ex, x, lim):
    """max violation per group from the exact bounds"""
    I = x[396:]
    vf = jnp.maximum(jnp.maximum(jnp.max(lim['vmin'] - ex['vmin']), jnp.max(-ex['mono'])), jnp.max(ex['vmax']) - lim['vmax'])
    return jnp.stack([jnp.sum(ex['L']) - lim['L'], jnp.max(ex['msc']) - lim['M'], jnp.max(ex['kmax']) - lim['K'], lim['cc'] - jnp.min(ex['cc']),
                      lim['cs'] - jnp.min(ex['cs']), vf, (jnp.max(ex['d4']) - lim['d4']) / 5000, jnp.maximum(jnp.max(jnp.maximum(I - 1.5, 0.5 - I)), jnp.max(over(I, ex['lk'])))])


def qp(H, g, C, c, D, mu, iters=45):
    """min 1/2 d'(H+mu D)d + g'd  s.t. C d + c <= 0 ; Mehrotra"""
    n = H.shape[0]; m = C.shape[0]; H = H + mu * D
    s = jnp.maximum(-c, 1e-2); z = jnp.full(m, 1e-2); d = jnp.zeros(n)
    def step(st):
        d, s, z, k, _ = st
        rd = H @ d + g + C.T @ z; rp = C @ d + c + s; mu_ = s @ z / m
        Lc = jnp.linalg.cholesky(H + (C.T * (z / s)) @ C)
        def solve(rc):
            dd = jax.scipy.linalg.cho_solve((Lc, True), -rd + C.T @ (rc / s - z * rp / s))
            ds = -rp - C @ dd; dz = -(rc + z * ds) / s
            return dd, ds, dz
        def amax(u, du): return jnp.minimum(1.0, jnp.min(jnp.where(du < 0, -u / jnp.where(du < 0, du, -1.0), jnp.inf)))
        dd, ds, dz = solve(s * z)
        a = jnp.minimum(amax(s, ds), amax(z, dz)); mua = (s + a * ds) @ (z + a * dz) / m
        sig = (mua / mu_) ** 3
        dd, ds, dz = solve(s * z + ds * dz - sig * mu_)
        a = jnp.minimum(1.0, 0.995 * jnp.minimum(amax(s, ds), amax(z, dz)))
        d, s, z = d + a * dd, s + a * ds, z + a * dz
        err = jnp.maximum(s @ z / m * 1.0, jnp.maximum(jnp.max(jnp.abs(rp)) * (1 - a), 0.0))
        return d, s, z, k + 1, err
    def cond(st): return (st[3] < iters) & (st[4] > 1e-13) & jnp.isfinite(st[4])
    d, s, z, k, err = jax.lax.while_loop(cond, step, (d, s, z, 0, jnp.asarray(1.0)))
    return d, z, k, err


def metric(x, ell=0.1):
    """damping metric: position changes relative to ell, relative changes of gamma' and gamma'' along the curve"""
    c, g, v, a = curves(x)
    v2 = jnp.sum(v * v, -1); A2 = jnp.sum(a * a, -1) + (3.0 * v2) ** 2
    def blk(w0, w1, w2):
        return (G0.T * w0) @ G0 + (G1.T * w1) @ G1 + (G2.T * w2) @ G2
    B = jax.vmap(blk)(jnp.full_like(v2, 1 / ell ** 2 / NK), 1 / v2 / NK, 1 / A2 / NK)          # [4,33,33]
    M = jnp.zeros((4, 3, 33, 4, 3, 33))
    i = jnp.arange(4)
    for k in range(3): M = M.at[i, k, :, i, k, :].add(B)
    D = jnp.zeros((399, 399)).at[:396, :396].set(M.reshape(396, 396))
    return D.at[jnp.arange(396, 399), jnp.arange(396, 399)].set(1 / 0.1 ** 2)


def absolute(H, D, floor=1.0):
    """saddle-free model: |H| in the metric D (negative curvature directions are followed, not damped away)"""
    L = np.linalg.cholesky(np.asarray(D)); Li = np.linalg.inv(L)
    A = Li @ np.asarray(H) @ Li.T; w, V = np.linalg.eigh(0.5 * (A + A.T))
    B = L @ V
    return jnp.asarray((B * np.maximum(np.abs(w), floor)) @ B.T), w


class Polisher:
    def __init__(self, fine=False, geo=True):
        self.met = jax.jit(metric) if geo else (lambda x: jnp.diag(self.E.D))
        self.E = le.Engine(nq=512, nphi=64, nth=128, qshift=0.5, tshift=0.5) if fine else le.Engine(nq=256, nphi=32, nth=64)
        E = self.E; self.D = E.D
        self.lim = dict(L=24.1 - 1e-8, M=5.35 - 1e-8, K=5.25 - 1e-8, cc=0.095 + 1e-10, cs=0.2 + 1e-10, vmin=0.1 + 1e-9, vmax=4.0 - 1e-9, d4=5000.0 - 1e-5)
        lim = self.lim
        self._fe = jax.jit(lambda x: (E.J_only(x),) + lag_info(x))
        def lin(x, lag, Jk):
            J, gJ, HJ = E.hess_J(x)
            sel, _ = select(x, lag)
            c = cons(x, lag, sel, lim); C = jax.jacfwd(lambda y: cons(y, lag, sel, lim))(x)
            return J, gJ / Jk, HJ / Jk, sel, c, C
        self.lin = jax.jit(lin)
        def hc(x, lag, sel, lam):
            gr = jax.grad(lambda y: lam @ cons(y, lag, sel, lim))
            H = jax.lax.map(lambda v: jax.jvp(gr, (x,), (v,))[1], jnp.eye(399), batch_size=133)
            return 0.5 * (H + H.T)
        self.hc = jax.jit(hc)
        self.qp = jax.jit(qp)
        self.cons = jax.jit(lambda x, lag, sel: cons(x, lag, sel, lim))
        self.margins = jax.jit(lambda ex: ge.margins(ex))
        self.viol = jax.jit(lambda ex, x: viol_exact(ex, x, lim))

    def setup(self, x):
        """linking numbers of the coils with the plasma axis (topological, constant during polishing)"""
        c = np.asarray(x)[:396].reshape(4, 3, 33); self.lk = jnp.asarray(np.round(gen.linking(np.swapaxes(c @ gen.F0[::2].T, 1, 2), gen.AXC)))

    def f_eval(self, x):
        J, lag, ex = self._fe(x); return J, dict(lag, lk=self.lk), dict(ex, lk=self.lk)

    def run(self, x, maxit=80, mu=1.0, tol=1e-6, verbose=1, tmax=600, dmax=0.05, soc=True):
        """SQP iterations.  The QP asks for the removal of the fraction beta of the current violation; beta and the
        damping mu are adapted together, so that a rejected step can always be shortened."""
        self.setup(x); x = jnp.asarray(x); t0 = time.time()
        J, lag, ex = self.f_eval(x); J = float(J); vio = np.maximum(np.asarray(self.viol(ex, x)), 0)
        nu = np.array([2., 1., .3, 40., 20., 5., 1., 5.]); hist = [(0, J, float(vio.max()))]; small = 0; beta = 1.0
        lam = None; rej = 0; nsoc = 0
        for it in range(maxit):
            Jr, g, H0, sel, c, C = self.lin(x, lag, J); D = self.met(x)
            if lam is None:       # multiplier estimate from a first QP without constraint curvature
                _, lam, _, _ = self.qp(H0, g, C, c - jnp.maximum(c, 0.0), D, 1.0); lam = jnp.where(jnp.isfinite(lam), lam, 0.0)
            Hc = self.hc(x, lag, sel, lam)
            Hm, wH = absolute(H0 + Hc, D)
            acc = False
            for tries in range(16):
                d, z, k, err = self.qp(Hm, g, C, c - (1 - beta) * jnp.maximum(c, 0.0), D, mu)
                if bool(jnp.all(jnp.isfinite(d))) and float(err) < 1e-3:
                    zs = np.bincount(GID, np.asarray(z), 8)
                    nun = np.maximum(nu, np.minimum(1.5 * zs, 10 * nu + 1))
                    dn = float(jnp.max(jnp.sqrt(jnp.sum(jnp.einsum('iak,qk->iqa', d[:396].reshape(4, 3, 33), self.E.B0) ** 2, -1))))
                    if dn <= dmax:
                        xn = x + d; Jn, lagn, exn = self.f_eval(xn); Jn = float(Jn); vn = np.maximum(np.asarray(self.viol(exn, xn)), 0)
                        phi0 = np.log(J) + nun @ vio; phin = np.log(Jn) + nun @ vn
                        pred = -(float(g @ d) + 0.5 * float(d @ ((H0 + Hc) @ d))) + beta * (nun @ vio)
                        good = np.isfinite(phin) and phi0 - phin > 0.05 * max(pred, 0) - 1e-13
                        if soc and np.isfinite(phin) and (not good or phi0 - phin < 0.7 * pred):
                            # second-order correction: re-linearise the constraint values at the trial point
                            cn = self.cons(xn, lagn, sel)
                            d2, z2, k2, err2 = self.qp(Hm, g, C, cn - C @ d - (1 - beta) * jnp.maximum(c, 0.0), D, mu)
                            if bool(jnp.all(jnp.isfinite(d2))) and float(err2) < 1e-3:
                                xs = x + d2; Js, lags, exs = self.f_eval(xs); Js = float(Js); vs = np.maximum(np.asarray(self.viol(exs, xs)), 0)
                                phis = np.log(Js) + nun @ vs
                                if np.isfinite(phis) and phis < (phin if np.isfinite(phin) else np.inf):
                                    d, z, xn, Jn, lagn, exn, vn, phin = d2, z2, xs, Js, lags, exs, vs, phis; nsoc += 1
                                    good = phi0 - phin > 0.05 * max(pred, 0) - 1e-13
                        if good: acc = True; break
                mu = max(mu, 1e-6) * 4; beta = max(beta * 0.5, 1e-3)
            if not acc:
                rej += 1
                if verbose: print('   no acceptable step, mu %.1e beta %.1e' % (mu, beta))
                if rej > 2: break
                mu = 1.0; beta = 0.5; lam = z if bool(jnp.all(jnp.isfinite(z))) else lam * 0; continue
            dphi = phi0 - phin
            nu = np.maximum(0.8 * nun, np.maximum(1.5 * zs, [.1, .1, .05, 2., 2., .1, .1, .1]))
            x, J, lag, ex, vio, lam = xn, Jn, lagn, exn, vn, z
            if verbose and (it % verbose == 0): print('it %3d J %.6e viol %.1e %s dphi %.2e pred %.2e step %.1e mu %.1e beta %.2g qpit %d mult %s %.1fs' % (
                it, J, vio.max(), GROUPS[int(np.argmax(vio))], dphi, pred, dn, mu, beta, int(k), np.round(zs, 3), time.time() - t0), 'soc', nsoc, 'neg eig', int((wH < -1).sum()), '%.0f' % wH[0], flush=True)
            hist.append((it + 1, J, float(vio.max())))
            if tries == 0: mu = max(mu / (6 if dphi > 0.5 * pred else 2), 1e-3)
            beta = min(1.0, beta * 2)
            small = small + 1 if abs(dphi) < tol and vio.max() < 1e-6 and beta == 1 else 0
            if small >= 2 or time.time() - t0 > tmax: break
        return np.asarray(x), J, vio, dict(zip(GROUPS, np.bincount(GID, np.asarray(lam), 8))), ex, hist

    def restore(self, x, maxit=12, verbose=1):
        """small correction steps until every exact margin is >= 0 (limits of check.py, zero tolerance)"""
        self.setup(x); x = jnp.asarray(x); extra = np.array([1e-8, 1e-8, 1e-8, 1e-10, 1e-10, 1e-10, 1e-9, 1e-13])
        for it in range(maxit):
            J, lag, ex = self.f_eval(x); vio = np.asarray(self.viol(ex, x))
            if verbose: print('   restore', it, 'J %.8e' % float(J), 'max viol', np.array2string(vio, precision=2), flush=True)
            if np.all(vio <= 0): return np.asarray(x), float(J), True
            Jr, g, H0, sel, c, C = self.lin(x, lag, J)
            # minimum-norm correction (weak J term keeps the objective from drifting)
            d, z, k, err = self.qp(H0 * 1e-3, g * 1e-3, C, c + jnp.asarray(extra)[GID], jnp.diag(self.D), 1e6)
            if float(jnp.max(jnp.abs(d))) > 1e-3: return np.asarray(x), float(J), False
            extra = np.where(vio > 0, extra * 2 + 0.3 * vio, extra)
            x = x + d
        J, lag, ex = self.f_eval(x); vio = np.asarray(self.viol(ex, x))
        return np.asarray(x), float(J), bool(np.all(vio <= 0))


if __name__ == '__main__':
    P = Polisher()
    arch = json.load(open(sys.argv[1] + '/archive.json'))
    for i in [int(v) for v in sys.argv[2].split(',')]:
        a = arch[i]; print('--- entry', i, 'F %.3f J %.3e' % (a['F'], a['J']), a['fam'])
        x, J, vio, mult, ex, h = P.run(np.array(a['x']), verbose=10, maxit=int(sys.argv[3]) if len(sys.argv) > 3 else 80)
        print('final J %.6e viol %s mult %s' % (J, vio, {k: round(float(v), 4) for k, v in mult.items()}))
        x, J, ok = P.restore(x); print('restored', ok, 'J %.6e' % J); ex = P.f_eval(jnp.asarray(x))[2]
        c = x[:396].reshape(4, 3, 33); cur = np.concatenate([[1.0], x[396:]])
        m = ge.margins(ex); print('exact margins', {k: '%.2e' % float(v) for k, v in m.items()})
        cb.save_coils('/workspace/runs/polish_test/%d/coils.json' % i, c, cur)
