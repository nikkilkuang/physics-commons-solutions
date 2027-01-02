"""experiment: limits relaxed, design converged, limits restored slowly (ramp) or at once (quench).  anneal_test.py ARCHIVE.npz OUT.json nfunnels"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evo5
from evo5 import *
EB = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24)


def make(E):
    def step(s, lam, X, first, setl, rl, upd, rho):
        def w(m, a, b): return jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
        ini = {k: jnp.zeros_like(lam[k]) - (rl[:, i].reshape((-1,) + (1,) * (lam[k].ndim - 1)) if i >= 0 else 0.0) for k, i in (('L', 0), ('M', 1), ('K', 2), ('cc', 3), ('cs', -1))}
        ini['I'] = rl[:, 4]; ini['lw'] = jnp.zeros_like(lam['lw']); ini['N'] = jnp.zeros_like(lam['N']) - rl[:, 4:5]
        up = {k: jnp.maximum(lam[k] + s['cons'][k], 0.0) if k in s['cons'] else lam[k] for k in lam}
        lam = {k: w(setl, w(upd, lam[k], up[k]), ini[k]) for k in lam}; s = dict(s); s['x'] = w(first, s['x'], X); re = first | setl | upd
        s['F'] = jnp.where(re, jnp.inf, s['F']); s['g'] = w(re, s['g'], jnp.zeros_like(s['g'])); s['H'] = w(re, s['H'], jnp.zeros_like(s['H'])); s['mu'] = jnp.where(first, 0.5, jnp.where(re, jnp.minimum(s['mu'], 10.0) * 5, s['mu'])); s['nu'] = jnp.where(re, 2.0, s['nu'])
        s = jax.vmap(lambda s, r, l: E.run(s, r, l, CH))(s, rho, lam); q, i = s['cons'], s['info']; m = lambda z: jnp.maximum(z, 0.0)
        v = (m(q['L']) + 0.7 * jnp.max(m(q['M']), -1) + 0.4 * jnp.max(m(q['K']), (-1, -2)) + 30 * jnp.max(m(q['cc']), (-1, -2)) + 15 * jnp.max(m(q['cs']), (-1, -2)) + 5 * jnp.max(m(0.13 - i['vmin']), -1) + 5 * jnp.max(m(i['d4'] - 1), -1) + 3 * jnp.max(m(q['N']), -1))
        return s, lam, jnp.log(s['J']) + 2 * v
    return jax.jit(step)


def main():
    z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); nf = int(sys.argv[3]); seen = {}
    for i in np.argsort([m['F'] for m in M]):
        if M[i]['fid'] not in seen and len(seen) < nf: seen[M[i]['fid']] = i
    par = list(seen.values()); V = []                                           # variants: L M K cc I, hold, ramp
    for rl in ([2, 0, 0, 0, 0], [4, 0, 0, 0, 0], [8, 0, 0, 0, 0], [2, 1, 2, 0.04, 0.3], [4, 3, 4, 0.04, 0.3], [8, 3, 4, 0.08, 1.0], [0, 0, 0, 0.08, 0], [0, 3, 0, 0, 0], [0, 0, 0, 0, 1.0], [-3, 0, 0, 0, 0]):
        for hold, ramp in ((40, 0), (40, 160), (120, 0), (120, 160)): V.append((rl, hold, ramp))
    jobs = [(p, v) for p in par for v in range(len(V))]; B = 192; step = make(EB); P = Pool(EB, B); out = []; t0 = time.time()
    for a in range(0, len(jobs), B):
        J = jobs[a:a + B]; J = J + [J[-1]] * (B - len(J)); X = np.array([z['x'][p] for p, _ in J]); rl0 = np.array([V[v][0] for _, v in J], float); hold = np.array([V[v][1] for _, v in J]); ramp = np.array([V[v][2] for _, v in J]); s, lam = P.s, P.lam; T = hold + ramp; tr = []
        for it in range(0, int(T.max()) + 210, CH):
            sc = np.where(it < hold, 1.0, np.where(ramp > 0, np.clip(1 - (it - hold + CH) / np.maximum(ramp, 1), 0, 1), 0.0)); setl = (it == 0) | ((it >= hold) & (it <= T)); k = it - T; upd = (k >= 50) & ((k - 50) % 30 == 0) & (k < 200); f = np.where(k < 40, 1.0, 3.0)
            s, lam, F = step(s, lam, jnp.asarray(X), jnp.asarray(np.full(B, it == 0)), jnp.asarray(setl), jnp.asarray(rl0 * sc[:, None]), jnp.asarray(upd), jnp.asarray(RHO[None] * f[:, None])); tr.append(np.asarray(F))
        tr = np.array(tr); x = np.asarray(s['x'])
        for b in range(min(B, len(jobs) - a)):
            p, v = J[b]; e = min(int(T[b] + 200) // CH, len(tr) - 1); out.append(dict(p=int(p), v=v, F0=M[p]['F'], F=float(tr[e, b]), Fr=float(tr[max(hold[b] // CH - 1, 0), b]), x=x[b].tolist()))
    json.dump(dict(V=V, out=out), open(sys.argv[2], 'w')); print('time', round(time.time() - t0), 'runs', len(out))
    for v in range(len(V)):
        d = np.array([o['F'] - o['F0'] for o in out if o['v'] == v]); print(V[v], 'better by 0.02: %.2f' % (d < -0.02).mean(), 'same %.2f' % (np.abs(d) <= 0.02).mean(), 'median %.3f' % np.median(d), 'best', np.round(np.sort(d)[:4], 3))


main()
