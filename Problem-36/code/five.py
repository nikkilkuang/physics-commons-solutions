"""What is a fifth independent coil worth at the same total length?   five.py ARCHIVE.npz OUT.npz ndesigns nchild DCC [iterations]
Every design gets one more coil (chosen by the residual after a linear fit of the currents) and is optimised with five coils under the unchanged limits (total length 24.085 m)."""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen, screen, starts, jax, jax.numpy as jnp
from evo5 import Pool, make_step, le
import lm_engine_n as ln
true = dict(M0=5.345, K0=5.24)
if sys.argv[1] == 'test':                                                  # NC = 4: identical to the validated engine; NC = 5: gradient against differences
    z = np.load(sys.argv[2]); x = jnp.asarray(z['x'][5]); a = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, **true); b = ln.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, NC=4, **true); rho = jnp.asarray(evo5.RHO)
    x = x + 0.01 * jnp.asarray(np.random.default_rng(0).normal(size=399)) * np.r_[np.tile(np.r_[1.0, 1 / np.repeat(np.arange(1, 17), 2) ** 2.5], 12), np.ones(3)]
    A, B = (jax.jit(lambda x, E=E: E.model(x, rho, E.zero_lam())[:3])(x) for E in (a, b)); print('NC = 4: F %.12f / %.12f, max diff of gradient %.1e, Hessian %.1e' % (A[0], B[0], jnp.abs(A[1] - B[1]).max(), jnp.abs(A[2] - B[2]).max()))
    e = ln.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, NC=5, **true); y = z['x'][6]; x5 = jnp.asarray(np.r_[np.asarray(x[:396]), y[:99] + np.r_[0.02, np.zeros(98)], np.asarray(x[396:]), 0.8]); f = jax.jit(lambda x: e.model(x, rho, e.zero_lam())[:2]); F, g = f(x5); r = np.random.default_rng(1)
    for _ in range(4):
        d = r.normal(size=e.n) / np.r_[np.tile(np.r_[1.0, np.repeat(np.arange(1, 17), 2) ** 2.0], 15), np.ones(4)]; h = 1e-6; print('NC = 5: directional derivative %.8e, differences %.8e' % (float(g @ d), float(f(x5 + h * d)[0] - f(x5 - h * d)[0]) / (2 * h)))
    sys.exit()
z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); nd, nc, dcc = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); nit = int(sys.argv[6]) if len(sys.argv) > 6 else 300; F = np.array([m['F'] for m in M]); D = gen.desc(z['x']); keep = []
for i in np.argsort(F):
    if not keep or gen.ddist(D[i], D[keep]).min() > 0.25: keep.append(i)
    if len(keep) >= nd: break
rng = np.random.default_rng(1); L = z['x'][np.argsort(F)[:400], :396].reshape(-1, 3, 33); C = list(L[rng.permutation(len(L))[:900]])
for k in range(700): q = starts.draw_params(rng); q['big'] = 0.0; C.append(gen.coil_random(rng, str(rng.choice(list('SWE'), p=[0.55, 0.4, 0.05])), q))
S = screen.Candidates(np.array(C)); X = []; src = []
for i in keep:
    x = z['x'][i]; c = x[:396].reshape(4, 3, 33); b = screen.bn_cpu(c); l = screen.links(c)
    for r in range(nc):
        ci, I, J, k = S.choose(rng, b, l, float(rng.choice([0.4, 0.8, 1.6])), D[i]); C5 = np.concatenate([c, ci[None]]); I = np.maximum(I, I.max() / 2.95); o = [a for a in range(5) if I[a] * 1.49 >= I.max() and I[a] * 0.505 <= I.min()]; q = o[rng.integers(len(o))] if o else int(np.argsort(I)[3]); p = [q] + [a for a in range(5) if a != q]
        X.append(np.r_[C5[p].ravel(), np.clip(I[p][1:] / I[q], 0.505, 1.495)]); src.append(i)
X = np.array(X); src = np.array(src); E = ln.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, NC=5, dcc=dcc, **true); step = make_step(E); B = 128; P = Pool(E, B); R, XR = np.full(len(X), 9.0), X.copy(); t = time.time()
for a in range(0, len(X), B):
    m = min(B, len(X) - a); P.clear(); P.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
    for _ in range(nit // 10): P.dispatch(step); f = P.collect()
    R[a:a + m] = f[:m]; XR[a:a + m] = np.asarray(P.s['x'])[:m]; print('%d of %d, %.0f it/s, best %s' % (a + m, len(X), (a + m) * nit / (time.time() - t), np.round(np.sort(R[:a + m])[:6], 2)), flush=True)
np.savez(sys.argv[2], x=XR, F=R, F4=F[src], src=src); len5 = np.sqrt((np.matmul(XR[:, :495].reshape(-1, 5, 3, 33), gen.F1[::2].T) ** 2).sum(2)).mean(-1) * 2 * np.pi; best = np.array([R[src == i].min() for i in keep])
print('designs with four coils: best %.2f median %.2f; the same with a fifth coil after %d iterations: best child of each: best %.2f median %.2f; better than with four coils: %.2f of the designs; all children: 10%% %.2f 50%% %.2f' % (F[keep].min(), np.median(F[keep]), nit, best.min(), np.median(best), np.mean(best < F[keep]), np.quantile(R, 0.1), np.quantile(R, 0.5)))
for i in np.argsort(R)[:12]: print('F %.2f (four coils %.2f) lengths %s currents %s links %s' % (R[i], F[src[i]], np.round(np.sort(len5[i])[::-1], 2), np.round(np.r_[1, XR[i, 495:]], 2), screen.links(XR[i, :495].reshape(5, 3, 33)).astype(int)))
