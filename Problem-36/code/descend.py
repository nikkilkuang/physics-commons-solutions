"""long descents with the exact polisher (polish4/5): blocks of iterations, checkpoint after every block (resumable).
usage: CUDA_VISIBLE_DEVICES=g python descend.py OUTDIR NAME START ITERATIONS [MODULE] [SECONDS]      START: coils.json, or results.jsonl:key (key as src|counter), or x.npy
writes OUTDIR/NAME.npz (x, J, history) and OUTDIR/NAME.log"""
import sys, os, json, time, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
out, name, start, nit, mod = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5] if len(sys.argv) > 5 else 'polish5'; tmax = float(sys.argv[6]) if len(sys.argv) > 6 else 1e9
p = importlib.import_module(mod); import numpy as np, jax.numpy as jnp
os.makedirs(out, exist_ok=True); f = '%s/%s.npz' % (out, name); P = p.Polisher(); B = 10
if os.path.exists(f): z = np.load(f); x, hist, X = z['x'], z['hist'].tolist(), list(z['X']); mu = float(z['mu'])
else:
    if ':' in start: g, k = start.split(':', 1); r = [r for r in map(json.loads, open(g)) if '|'.join(map(str, r['key'])) == k][0]; x = np.array(r['x'])
    else: x = np.load(start) if start.endswith('.npy') else p.load(start)
    hist, X, mu = [], [x], 1.0
t0 = time.time(); lg = open('%s/%s.log' % (out, name), 'a')
while len(hist) * B < nit and time.time() - t0 < tmax:
    x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=B, mu=mu, tol=1e-9); hist.append((J, float(vio.max()), time.time() - t0)); X.append(x); E0 = np.asarray(P.E.B0); q = lambda d: np.einsum('iak,qk->iqa', d[:396].reshape(4, 3, 33), E0)
    a = q(X[-1] - X[-2]); b = q(X[-2] - X[-3]) if len(X) > 2 else a; far = q(X[-1] - X[0]); cos = float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum())); mu = 1.0
    print(time.strftime('%H:%M:%S', time.gmtime()), 'it %4d J %.7e viol %.1e  block move rms %.2f mm, cosine to the block before %+.2f, from start rms %.2f max %.1f mm  %.0fs' % (len(hist) * B, J, vio.max(), 1e3 * np.sqrt((a ** 2).sum(-1).mean()), cos, 1e3 * np.sqrt((far ** 2).sum(-1).mean()), 1e3 * np.sqrt((far ** 2).sum(-1).max()), time.time() - t0), file=lg, flush=True); np.savez(f + '.tmp.npz', x=x, J=J, hist=np.array(hist), X=np.array(X), mu=mu); os.replace(f + '.tmp.npz', f)
    if len(h) < 4 or (len(hist) > 12 and hist[-12][0] / J - 1 < 2e-6): break
xr, Jr, ok = P.restore(x, verbose=0); print('restored J %.9e ok %s' % (Jr, ok), file=lg, flush=True); np.savez(f + '.tmp.npz', x=x, J=J, hist=np.array(hist), X=np.array(X), mu=mu, xr=xr, Jr=Jr, ok=ok); os.replace(f + '.tmp.npz', f)
