"""coarse first descent of many designs (Levenberg-Marquardt with penalties, lm_engine3.py at low resolution) before the batched SQP engine takes over: 6-8 times cheaper per iteration and robust far from a solution
pre = PreLM(B); x, F = pre.run(X, ghost=True, n=(40, 60))      (n: iterations with half and with full penalty weights; ghost: coil-coil limit off)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, lm_engine3 as le
RHO = jnp.array([50., 20., 80., 2e5, 5e3, 1e-3, 1e3, 1e2])


class PreLM:
    def __init__(self, B=256):
        self.B = B; E = self.E = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24); lam = E.zero_lam()
        def one(x, con, mu, f, n):
            r = (RHO * f).at[3].multiply(con); s = E.run(E.init_state(x, r, lam, mu0=mu), r, lam, n); q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
            v = m(q['L']) + 0.7 * jnp.max(m(q['M'])) + 0.4 * jnp.max(m(q['K'])) + 30 * con * jnp.max(m(q['cc'])) + 15 * jnp.max(m(q['cs'])) + 5 * jnp.max(m(0.13 - i['vmin'])) + 5 * jnp.max(m(i['d4'] - 1)) + 3 * jnp.max(m(q['N'])); return s['x'], jnp.log(s['J']) + 2 * v, jnp.minimum(s['mu'], 10.0)
        self.one = one; self.go = jax.jit(jax.vmap(one, (0, None, 0, None, None)), static_argnums=(4,))
    def run(self, X, ghost=True, n=(40, 60)):
        m = len(X); Y = np.concatenate([X, np.repeat(X[:1], self.B - m, 0)]) if m < self.B else X; x = jnp.asarray(Y); con = 0.0 if ghost else 1.0; x, F, mu = self.go(x, con, jnp.full(self.B, 0.5), 0.5, n[0]); x = jnp.where(jnp.all(jnp.isfinite(x), 1, keepdims=True), x, Y); x, F, mu = self.go(x, con, mu * 5, 1.0, n[1])
        return np.asarray(x)[:m], np.nan_to_num(np.asarray(F)[:m], nan=99.0, posinf=99.0)


if __name__ == '__main__':                                                        # calibration: children of ghost minima, coarse F against the later values of deep.py without any cuts
    import ghosthop, deep, time, json, collections; out, seed = sys.argv[1], int(sys.argv[2]); H = ghosthop.Hop(seed, 0, ['runs/gr_a'], 'runs/gr_a/pool.npz'); P = PreLM(256); C = [H.make(i) for i in range(512)]; X = np.array([c[0] for c in C]); S0 = [c[1].split()[2] for c in C]; t = time.time(); R = [P.run(X[a:a + 256]) for a in (0, 256)]; print('coarse descent %.0f s' % (time.time() - t)); t = time.time(); P.run(X[:256]); print('256 designs, 100 iterations: %.1f s' % (time.time() - t), flush=True)
    Y = np.concatenate([r[0] for r in R]); F = np.concatenate([r[1] for r in R]); A = collections.defaultdict(list); [A[s].append(f) for s, f in zip(S0, F)]
    for s in A: print('%-6s %4d  F quartiles %s best %.2f' % (s, len(A[s]), np.round(np.percentile(A[s], [25, 50, 75]), 1), min(A[s])))
    o = np.argsort(F); pick = np.r_[o[:256:4], o[256:448:3]][:128]; D = deep.Deep(); S = D.init(Y[pick], -1.0, 0.0); T = [F[pick]]
    for k in range(12): S, Q = D.run(S, 50); T.append(np.asarray(Q['phi'][-1])); print(50 * (k + 1), np.round(np.percentile(T[-1], [0, 10, 25, 50, 75]), 2), '%.0f s' % (time.time() - t), flush=True)
    np.savez(out, T=np.array(T), x=np.asarray(S['x']), x0=Y[pick], kind=np.array([S0[i] for i in pick]), F=F)
