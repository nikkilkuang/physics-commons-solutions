"""Exact polishing, version 6: version 5 with multipliers that belong to the present list of constraints (the lists are ordered by value, so the multipliers of the step before belong to other peaks;
they are estimated by a QP at the new point), smaller floor of the Hessian, and state (damping, penalty weights) carried from call to call:
version 5 (version 4 with curved steps: gradient of J and constraints are evaluated again at the trial point and the step is corrected with the same Hessian, up to ROUNDS times;
J has a narrow curved valley: a displacement of 1 mm already changes the normal field in second order by as much as the whole residual):
version 4 (as version 3, but every curvature peak is one smooth constraint: its shift along the coil enters the second derivatives (envelope term), so that longer steps are possible): SQP on  min J  subject to the guarded admission bounds of check.py, with a constraint model that IS the function of check.py.

polish2.py sampled the curvature at 1,024 nodes and carried the difference to the exact bound (32,768 nodes, polygon distances) along as a lagged constant.  Its gradient therefore belongs
to the nearest sample, not to the true peak, and the iteration jams before a minimum is reached.  Here every constraint is one of the checker's own expressions:
* curvature, |x''| and |x'''|: the highest local maxima on the checker's 32,768-node grid; q(s) at the peak plus q_s^2 / (2 |q_ss|), which has the value, gradient and Hessian of the moving maximum;
* coil-coil: distances of the segments of the checker's 1,024-gons, for every segment the two nearest partners, the 512 smallest bounds;
* length, mean-square curvature: sums over 1,024 nodes (spectrally converged; the difference to 32,768 nodes, about 1e-12, is carried along);  A >= |x''| + W h, W >= |x'''| + D4 h are variables.
Everything runs with deterministic GPU operations: the same start gives the same result bit for bit."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
if 'deterministic_ops' not in os.environ.get('XLA_FLAGS', ''): os.environ['XLA_FLAGS'] = (os.environ.get('XLA_FLAGS', '') + ' --xla_gpu_deterministic_ops=true').strip()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine2 as le, geom_exact as ge, gen, polish2
from geom_exact import cross, PI, PJ, PG, T, YS, V1, V2, V3, P0
from polish2 import qp, metric, over, nrm, pad, absolute, viol_exact, G0, G1, G2, G3, K4, GROUPS, g_

GN, PN, NM = ge.GEOM_N, ge.POLY_N, 1024; hG = np.pi / GN; STEP = 2 * np.pi / PN
KK, KG, KC, KS, KV = 32, 32, 512, 16, 4; WIN = jnp.arange(-160, 161); CAP = 0.02                         # peaks per coil, window (nodes) in which a peak is searched at a trial point, smallest |q_ss| / q
GID = np.concatenate([[0], [1] * 4, [2] * (4 * KK), [3] * KC, [4] * KS, [5] * (8 * KV), [6] * 4, [7] * 10, [8] * (4 * KG), [9] * (4 * KG)]).astype(int)


def peaks(q, P):
    """nodes of the P highest local maxima; second derivative along the coil (from nodes at distance 12)"""
    n = q.shape[0]; m = (q > jnp.roll(q, 1)) & (q >= jnp.roll(q, -1)); _, i = jax.lax.top_k(jnp.where(m, q, -jnp.inf), P); d = 12; r = (q[(i + d) % n] - 2 * q[i] + q[(i - d) % n]) / (d * 2 * np.pi / n) ** 2; return i, jnp.maximum(-r, CAP * 100 * jnp.abs(q[i]))


def amps(c): return jnp.sqrt(jnp.sum(c[..., 1::2] ** 2, -2) + 1e-300) + jnp.sqrt(jnp.sum(c[..., 2::2] ** 2, -2) + 1e-300)


def coil(c):
    """check.py's bounds of one coil and the selected nodes"""
    d4 = amps(c) @ K4 + g_; v, a, w = V1 @ c.T, V2 @ c.T, V3 @ c.T; sp, na, nw = nrm(v), nrm(a), nrm(w)
    W = jnp.max(nw) + d4 * hG + g_; A = jnp.max(na) + W * hG + g_; lo = sp - A * hG - g_; up = sp + A * hG + g_; khi = (nrm(cross(v, a)) + up * W * hG + g_) / lo ** 3 + g_
    L = 2 * np.pi * jnp.mean(sp); err = np.pi ** 2 * A / GN + g_; M = 2 * np.pi * jnp.mean(khi ** 2 * up) / (L - err) + g_
    ex = dict(d4=d4, vmin=jnp.min(lo), vmax=jnp.max(up), mono=jnp.min(lo) - A * STEP - g_, kmax=jnp.max(khi), msc=M, L=L + err, cover=jnp.max(up) * STEP / 2 + g_, sag=A * STEP ** 2 / 8 + g_, acc=A, jerk=W)
    (ik, rk), (iw, rw), (ia, ra) = peaks(khi, KK), peaks(nw, KG), peaks(na, KG); return ex, dict(ik=ik, rk=rk, iw=iw, rw=rw, ia=ia, ra=ra, iv=jax.lax.top_k(-sp[::8], KV)[1] * 8, iu=jax.lax.top_k(sp[::8], KV)[1] * 8)


def segmat(a, b):
    """squared distances of all segments of two closed polygons (as segment_dist2 of check.py)"""
    ae, be = jnp.roll(a, -1, 0), jnp.roll(b, -1, 0); best = jnp.minimum(ge.point_seg2(a, b, be), ge.point_seg2(ae, b, be)); best = jnp.minimum(best, jnp.minimum(ge.point_seg2(b, a, ae).T, ge.point_seg2(be, a, ae).T))
    u, v = ae - a, be - b; w = a[:, None] - b[None]; cr = cross(u[:, None], v[None]); det = jnp.sum(cr * cr, -1); den = jnp.where(det > 0, det, 1.0)
    s = jnp.sum(cross(v[None], w) * cr, -1) / den; t = jnp.sum(cross(u[:, None], w) * cr, -1) / den; ins = (det > 0) & (s >= 0) & (s <= 1) & (t >= 0) & (t <= 1)
    d = w + s[..., None] * u[:, None] - t[..., None] * v[None]; return jnp.minimum(best, jnp.where(ins, jnp.sum(d * d, -1), jnp.inf))


def exact(x):
    c = x[:396].reshape(4, 3, 33); ex, sel = jax.vmap(coil)(c); poly = jnp.einsum('iak,qk->iqa', c, P0)
    def pair(q):
        D = segmat(poly[q[0]], poly[q[1]] * T[q[2]]); val, j = jax.lax.top_k(-D, 2); return jnp.sqrt(jnp.min(D)), jnp.sqrt(-val), j
    dm, dn, jn = jax.lax.map(pair, (PI, PJ, PG)); sg = ex['sag'][PI] + ex['sag'][PJ] + g_; _, k = jax.lax.top_k(-(dn - sg[:, None, None]).reshape(-1), KC)
    def selfd(p):
        D = segmat(p, p); gap = jnp.abs(jnp.arange(PN)[:, None] - jnp.arange(PN)[None]); gap = jnp.minimum(gap, PN - gap); return jnp.sqrt(jnp.min(jnp.where(gap <= 1, jnp.inf, D)))
    def clear(p):
        d2 = jnp.sum(p * p, -1)[:, None] + jnp.sum(YS * YS, -1)[None] - 2 * p @ YS.T; j = jnp.argmin(d2, 1); return nrm(p - YS[j]), j
    cd, cj = jax.lax.map(clear, poly); cb_ = cd - ex['cover'][:, None] - ge.SCOV - g_; _, m = jax.lax.top_k(-cb_.reshape(-1), KS)
    ex = dict(ex, cc=dm - sg, cs=jnp.min(cb_, 1), selfm=jax.lax.map(selfd, poly) - 2 * ex['sag'] - g_, Ltot=jnp.sum(ex['L']))
    return ex, dict(sel, ip=k // (2 * PN), ia_=(k // 2) % PN, jb=jn.reshape(-1)[k], cn=m, cy=cj.reshape(-1)[m])


def sums(c, A, W):
    """length and mean-square curvature bounds from 1,024 nodes"""
    v = jnp.einsum('iak,qk->iqa', c, G1); a = jnp.einsum('iak,qk->iqa', c, G2); A, W = A[:, None], W[:, None]; sp = nrm(v); up = sp + A * hG + g_; lo = sp - A * hG - g_
    khi = (nrm(cross(v, a)) + up * W * hG + g_) / lo ** 3 + g_; L = 2 * np.pi * jnp.mean(sp, 1); err = np.pi ** 2 * A[:, 0] / GN + g_; return jnp.sum(L + err), 2 * np.pi * jnp.mean(khi ** 2 * up, 1) / (L - err) + g_


def segd(c, s):
    """distance of the selected segments; the nearest points move with the coils if they lie inside both segments and these are not nearly parallel"""
    i, j, t3 = PI[s['ip']], PJ[s['ip']], T[PG[s['ip']]]; pt = lambda co, n, f: jnp.einsum('kax,kx->ka', c[co], P0[n % PN]) * f
    a0, a1, b0, b1 = pt(i, s['ia_'], 1.0), pt(i, s['ia_'] + 1, 1.0), pt(j, s['jb'], t3), pt(j, s['jb'] + 1, t3); u, v, w = a1 - a0, b1 - b0, a0 - b0
    uu, vv, uv, uw, vw = (jnp.sum(p * q, -1) for p, q in ((u, u), (v, v), (u, v), (u, w), (v, w))); cl = lambda z: jnp.clip(z, 0.0, 1.0); den = uu * vv - uv ** 2; o, l = jnp.zeros_like(uu), jnp.ones_like(uu)
    p0 = (uv * vw - vv * uw) / jnp.where(den > 1e-14 * uu * vv, den, 1.0); q0 = (uu * vw - uv * uw) / jnp.where(den > 1e-14 * uu * vv, den, 1.0); ok = (den > 1e-14 * uu * vv) & (p0 >= 0) & (p0 <= 1) & (q0 >= 0) & (q0 <= 1)
    P = jnp.stack([jnp.where(ok, p0, 0.0), o, l, cl(-uw / uu), cl((uv - uw) / uu)]); Q = jnp.stack([jnp.where(ok, q0, cl(vw / vv)), cl(vw / vv), cl((vw + uv) / vv), o, l])
    d2 = jnp.sum((w[None] + P[..., None] * u[None] - Q[..., None] * v[None]) ** 2, -1); m = jnp.argmin(d2, 0)[None]; p, q = jnp.take_along_axis(P, m, 0)[0], jnp.take_along_axis(Q, m, 0)[0]; fr = (m[0] == 0) & (den > 0.02 * uu * vv); sg = jax.lax.stop_gradient; p, q = jnp.where(fr, p, sg(p)), jnp.where(fr, q, sg(q)); return nrm(w + p[:, None] * u - q[:, None] * v)


def basis4(n):
    t = n[..., None] * (2 * np.pi / GN) * jnp.arange(1, 17); k4 = jnp.arange(1, 17) ** 4.0; m = jnp.zeros(n.shape + (33,)); return m.at[..., 1::2].set(jnp.sin(t) * k4).at[..., 2::2].set(jnp.cos(t) * k4)


def cons(y, lag, s, lim, trial=False):
    """selected constraints c(y) <= 0 in the order of GID; y = (x, W / W_base - 1, A / A_base - 1)"""
    x, W, A = y[:399], lag['Wb'] * (1 + y[399:403]), lag['Ab'] * (1 + y[403:407]); c = x[:396].reshape(4, 3, 33); I = x[396:]; at = lambda V, n: jnp.einsum('iqk,iak->iqa', V[n], c)
    L, M = sums(c, A, W)
    def kh(v, a, sh=lambda q: q[:, None]):
        sp = nrm(v); up = sp + sh(A) * hG + g_; lo = sp - sh(A) * hG - g_; return (nrm(cross(v, a)) + up * sh(W) * hG + g_) / lo ** 3 + g_
    if trial:                                                              # the constraints at a trial point: highest value in a window around the old peak
        wn = lambda i: (i[..., None] + WIN) % GN; at3 = lambda V, n: jnp.einsum('iqmk,iak->iqma', V[n], c); khi = jnp.max(kh(at3(V1, wn(s['ik'])), at3(V2, wn(s['ik'])), lambda q: q[:, None, None]), -1); qw = jnp.max(nrm(at3(V3, wn(s['iw']))), -1); qa = jnp.max(nrm(at3(V2, wn(s['ia']))), -1)
    else:
        v, a, w = at(V1, s['ik']), at(V2, s['ik']), at(V3, s['ik']); cr = cross(v, a); nc, sp = nrm(cr), nrm(v); ks = jnp.sum(cr * cross(v, w), -1) / nc / sp ** 3 - 3 * nc * jnp.sum(v * a, -1) / sp ** 5; ks = ks - jax.lax.stop_gradient(ks); khi = kh(v, a) + ks ** 2 / (2 * s['rk'])
        w, u = at(V3, s['iw']), jnp.einsum('iqk,iak->iqa', basis4(s['iw']), c); qw = nrm(w); ws = jnp.sum(w * u, -1) / qw; ws = ws - jax.lax.stop_gradient(ws); qw = qw + ws ** 2 / (2 * s['rw']); a, w = at(V2, s['ia']), at(V3, s['ia']); qa = nrm(a); as_ = jnp.sum(a * w, -1) / qa; as_ = as_ - jax.lax.stop_gradient(as_); qa = qa + as_ ** 2 / (2 * s['ra'])
    sag = A * STEP ** 2 / 8 + g_; dc = lim['cc'] + (sag[PI] + sag[PJ])[s['ip']] + g_ - segd(c, s); co, no = s['cn'] // PN, s['cn'] % PN; dS = lim['cs'] + lag['cover'][co] + ge.SCOV + g_ - nrm(jnp.einsum('kax,kx->ka', c[co], P0[no]) - YS[s['cy']])
    vf = jnp.maximum(lim['vmin'], A * STEP + g_) + A * hG + g_; V = jnp.concatenate([vf[:, None] - nrm(at(V1, s['iv'])), nrm(at(V1, s['iu'])) + (A * hG + g_)[:, None] - lim['vmax']], 1); d4 = amps(c) @ K4 + g_
    cG = (qw + (d4 * hG + g_ - W)[:, None]) / lag['Wb'][:, None]; cA = (qa + (W * hG + g_ - A)[:, None]) / lag['Ab'][:, None]
    return jnp.concatenate([(L + lag['dL'] - lim['L'])[None], M + lag['dM'] - lim['M'], (khi - lim['K']).reshape(-1), dc, dS, V.reshape(-1), (d4 - lim['d4']) / 5000.0, I - 1.5, 0.5 - I, over(I, lag['lk']), cG.reshape(-1), cA.reshape(-1)])


class Polisher(polish2.Polisher):
    def __init__(self, fine=False, floor=0.003):
        self.met = jax.jit(metric); self.floor = floor; self.E = E = le.Engine(nq=512, nphi=64, nth=128, qshift=0.5, tshift=0.5) if fine else le.Engine(nq=256, nphi=32, nth=64); self.D = E.D
        self.lim = lim = dict(L=24.1 - 1e-9, M=5.35 - 1e-9, K=5.25 - 1e-9, cc=0.095 + 1e-11, cs=0.2 + 1e-10, vmin=0.1 + 1e-9, vmax=4.0 - 1e-9, d4=5000.0 - 1e-5)
        def fe(x):
            ex, sel = exact(x); L, M = sums(x[:396].reshape(4, 3, 33), ex['acc'], ex['jerk']); J, gJ = jax.value_and_grad(E.J_only)(x); return J, dict(gJ=gJ, A=ex['acc'], W=ex['jerk'], Ab=ex['acc'], Wb=ex['jerk'], dL=ex['Ltot'] - L, dM=ex['msc'] - M, cover=ex['cover'], sel=sel), ex
        def lin(x, lag, Jk):
            J, gJ, HJ = E.hess_J(x); y0 = jnp.concatenate([x, jnp.zeros(8)]); f = lambda y: cons(y, lag, lag['sel'], lim); return J, gJ / Jk, HJ / Jk, lag['sel'], f(y0), jax.jacfwd(f)(y0)
        def hc(x, lag, sel, lam):
            gr = jax.grad(lambda y: lam @ cons(y, lag, sel, lim)); y0 = jnp.concatenate([x, jnp.zeros(8)]); H = jax.lax.map(lambda v: jax.jvp(gr, (y0,), (v,))[1], jnp.eye(407), batch_size=128); return 0.5 * (H + H.T)
        self._fe, self.lin, self.hc, self.qp = jax.jit(fe), jax.jit(lin), jax.jit(hc), jax.jit(qp); self.cons = jax.jit(lambda y, lag, sel: cons(y, lag, sel, lim)); self.trial = jax.jit(lambda y, lag, sel: cons(y, lag, sel, lim, True)); self.viol = jax.jit(lambda ex, x: viol_exact(ex, x, lim)); self.margins = jax.jit(ge.margins)
        self.dspl = jax.jit(lambda d: jnp.max(nrm(jnp.einsum('iak,qk->iqa', d[:396].reshape(4, 3, 33), E.B0))))

    def run(self, x, maxit=80, mu=1.0, tol=1e-7, verbose=1, tmax=1e9, dmax=0.05, mumin=1e-3, rounds=2, state=None):
        """SQP iterations; beta (fraction of the violation to be removed) and the damping mu are adapted together.  Stops after two steps that gain less than tol."""
        self.setup(x); x = jnp.asarray(x); t0 = time.time(); J, lag, ex = self.f_eval(x); J = float(J); vio = np.maximum(np.asarray(self.viol(ex, x)), 0); nu = np.array([2., 1., .3, 40., 20., 5., 1., 5.]); hist = [(0, J, float(vio.max()))]; small = rej = nsoc = 0; beta = 1.0; lam = Hp = None
        if state: mu, nu = state
        for it in range(maxit):
            Jr, g, H0, sel, c, C = self.lin(x, lag, J); H0, g, D = pad(H0, g, self.met(x), lag); y0 = jnp.concatenate([x, jnp.zeros(8)])
            for _ in range(2 if Hp is None else 1):                             # multipliers of the present list of constraints
                if Hp is None: Hp, _ = absolute(H0, D, self.floor)
                _, l2, _, _ = self.qp(Hp, g, C, c - jnp.maximum(c, 0.0), D, mu); lam = jnp.where(jnp.isfinite(l2), l2, 0.0)
            Hc = self.hc(x, lag, sel, lam); Hm, wH = absolute(H0 + Hc, D, self.floor); Hp = Hm; acc = False
            for tries in range(16):
                d, z, k, err = self.qp(Hm, g, C, c - (1 - beta) * jnp.maximum(c, 0.0), D, mu)
                if bool(jnp.all(jnp.isfinite(d))) and float(err) < 1e-3:
                    zs = np.bincount(GID, np.asarray(z), 8)[:8]; nun = np.maximum(nu, np.minimum(1.5 * zs, 10 * nu + 1)); dn = float(self.dspl(d))
                    if dn <= dmax:
                        xn = x + d[:399]; Jn, lagn, exn = self.f_eval(xn); Jn = float(Jn); vn = np.maximum(np.asarray(self.viol(exn, xn)), 0); phi0 = np.log(J) + nun @ vio; phin = np.log(Jn) + nun @ vn; pred = -(float(g @ d) + 0.5 * float(d @ ((H0 + Hc) @ d))) + beta * (nun @ vio); good = np.isfinite(phin) and phi0 - phin > 0.05 * max(pred, 0) - 1e-13
                        best = phin if np.isfinite(phin) else np.inf
                        for _ in range(rounds):                                # curved step: J gradient and constraint values of the trial point, Hessian and Jacobian of the base point
                            if not np.isfinite(phin) or (good and phi0 - phin > 0.8 * pred): break
                            gt = jnp.concatenate([lagn['gJ'] / J, jnp.zeros(8)]) - H0 @ d; cn = self.trial(y0 + d, dict(lagn, Wb=lag['Wb'], Ab=lag['Ab']), sel); d2, z2, k2, err2 = self.qp(Hm, gt, C, cn - C @ d - (1 - beta) * jnp.maximum(c, 0.0), D, mu)
                            if not bool(jnp.all(jnp.isfinite(d2))) or float(err2) >= 1e-3: break
                            xs = x + d2[:399]; Js, lags, exs = self.f_eval(xs); Js = float(Js); vs = np.maximum(np.asarray(self.viol(exs, xs)), 0); phis = np.log(Js) + nun @ vs; nsoc += 1
                            if not np.isfinite(phis) or phis >= phin: break
                            gain = phin - phis; d, z, xn, Jn, lagn, exn, vn, phin = d2, z2, xs, Js, lags, exs, vs, phis; good = phi0 - phin > 0.05 * max(pred, 0) - 1e-13
                            if gain < 0.1 * max(pred, 1e-12): break
                        if good: acc = True; break
                mu = max(mu, 1e-6) * 4; beta = max(beta * 0.5, 1e-3)
            if not acc:
                rej += 1
                if verbose: print('   no acceptable step, mu %.1e beta %.1e' % (mu, beta))
                if rej > 1: break
                mu = 1.0; beta = 0.5; Hp = None; continue
            dphi = phi0 - phin; nu = np.maximum(0.8 * nun, np.maximum(1.5 * zs, [.1, .1, .05, 2., 2., .1, .1, .1])); x, J, lag, ex, vio, lam = xn, Jn, lagn, exn, vn, z
            if verbose and it % verbose == 0: print('it %3d J %.8e viol %.1e %s dphi %.2e pred %.2e step %.1e mu %.1e beta %.2g qpit %d mult %s %.1fs' % (it, J, vio.max(), GROUPS[int(np.argmax(vio))], dphi, pred, dn, mu, beta, int(k), np.round(zs, 3), time.time() - t0), 'soc', nsoc, 'neg eig', int((wH < -self.floor).sum()), '%.0f' % wH[0], flush=True)
            hist.append((it + 1, J, float(vio.max())))
            if tries == 0: mu = max(mu / (6 if dphi > 0.5 * pred else 2), mumin)
            beta = min(1.0, beta * 2); small = small + 1 if abs(dphi) < tol and vio.max() < 1e-6 and beta == 1 else 0
            if small >= 2 or time.time() - t0 > tmax: break
        self.state = (mu, nu); return np.asarray(x), J, vio, dict(zip(GROUPS, np.bincount(GID, np.asarray(lam), 8)[:8])), ex, hist

    def restore(self, x, maxit=12, verbose=1):
        """small correction steps until every exact bound is met with zero tolerance"""
        self.setup(x); x = jnp.asarray(x); extra = np.array([1e-9, 1e-9, 1e-9, 1e-11, 1e-10, 1e-10, 1e-9, 1e-13])
        for it in range(maxit + 1):
            J, lag, ex = self.f_eval(x); vio = np.asarray(self.viol(ex, x))
            if verbose: print('   restore', it, 'J %.8e' % float(J), 'max viol', np.array2string(vio, precision=2), flush=True)
            if np.all(vio <= 0): return np.asarray(x), float(J), bool(jnp.min(ex['selfm']) > 0)
            Jr, g, H0, sel, c, C = self.lin(x, lag, J); H0, g, Dp = pad(H0, g, jnp.diag(self.D), lag, 1e-6); d, z, k, err = self.qp(H0 * 1e-3, g * 1e-3, C, c + jnp.asarray(np.r_[extra, 1e-13, 1e-13])[GID], Dp, 1e6)
            if not bool(jnp.all(jnp.isfinite(d))) or float(jnp.max(jnp.abs(d[:399]))) > 1e-3: break
            extra = np.where(vio > 0, extra * 2 + 0.3 * vio, extra); x = x + d[:399]
        return np.asarray(x), float(J), False


def load(f): f = json.load(open(f)); cur = np.array(f['currents']); return np.r_[np.array(f['coils']).ravel(), cur[1:] / cur[0]]


if __name__ == '__main__':                                                    # polish6.py IN.json OUT.json [maxit]
    P = Polisher(); x, J, vio, mult, ex, h = P.run(load(sys.argv[1]), verbose=5, maxit=int(sys.argv[3]) if len(sys.argv) > 3 else 200); x, J, ok = P.restore(x); print('J %.8e ok %s its %d' % (J, ok, len(h))); cb.save_coils(sys.argv[2], x[:396].reshape(4, 3, 33), np.r_[1.0, x[396:]])
