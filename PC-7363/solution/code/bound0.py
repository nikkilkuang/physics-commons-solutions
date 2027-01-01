"""Maximize over ALL admissible weights (every bin free) the explicit one-generation upper bound of the complexity
   B0(alpha;f) = log p - alpha D(f) - E H(x | exact positions of its Poisson(2 alpha) neighbours)   >=  Sigma(alpha;f).
Counts of neighbours per bin are independent Poisson(2 alpha f_b/p); posterior mu(x) ~ prod_b f(x-b)^count.   p dB0/df_a = alpha (log f_a - 2 G_a - 1),  G_a = E log sum_x mu(x) f(x-a).
usage: bound0.py alpha start N iters eta seed out [p]   start: flatA | opt | file.npy | wild:k | holes:k | spike:b1,b2:A"""
import sys, json, time, numpy as np
def xlogx(z): return np.where(z > 0, z*np.log(np.maximum(z, 1e-300)), 0.0)
def B0(f, alpha, N, rng, grad=True, chunk=8192):
    p = len(f); f = f/f.mean(); sup = f > 0; lf = np.where(sup, np.log(np.where(sup, f, 1)), 0.0); fk = np.fft.rfft(f).real; lk = np.fft.rfft(lf).real; zk = np.fft.rfft((~sup).astype(float)).real
    h = []; G = np.zeros(p); D = float(np.mean(xlogx(f)))
    for s in range(0, N, chunk):
        n = min(chunk, N-s); C = np.fft.rfft(rng.poisson(2*alpha*f/p, (n, p)).astype(float), axis=1)
        bad = np.fft.irfft(C*zk, n=p, axis=1) > .5; L = np.fft.irfft(C*lk, n=p, axis=1); L[bad] = -1e9; L -= L.max(1)[:, None]; mu = np.exp(L); mu /= mu.sum(1)[:, None]; h.append(-xlogx(mu).sum(1))
        if grad: G += np.log(np.maximum(np.fft.irfft(np.fft.rfft(mu, axis=1)*fk, n=p, axis=1), 1e-12)).sum(0)
    h = np.concatenate(h); G = G/N; G[1:] = (G[1:]+G[1:][::-1])/2
    return np.log(p)-alpha*D-h.mean(), alpha*0+h.std()/N**.5, D, G, f
def start(spec, p, d):
    from pdlib import flat
    half = p//2; a = np.arange(half+1)
    if spec == "opt": return np.array(json.load(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","data","fopt_p200.json")))["f"])
    if spec.endswith(".npy"): return np.load(spec)
    if spec.startswith("wild") or spec.startswith("holes"):
        k = int(spec.split(":")[1]); r = np.random.default_rng(77+k); h = np.exp(np.convolve(r.normal(size=half+11), np.ones(3)/3**.5, 'same')[5:half+6]*0.7); h[d] = r.uniform(1.5, 6)*h[d+1:].mean()
        if spec.startswith("holes"): h[d+1:][r.random(half-d) < r.uniform(.05, .3)] = 1e-3
        h[:d] = 0; return np.r_[h, h[1:half][::-1]]
    if spec.startswith("spike"):      # spike:b1,b2,..:A   flat weight with the bins +-b multiplied by A
        _, bs, A = spec.split(":"); h = np.ones(half+1); h[:d] = 0; h[[int(b) for b in bs.split(",")]] = float(A); return np.r_[h, h[1:half][::-1]]
    return flat(p, d, contact=float(spec))
if __name__ == "__main__":
    alpha, sp, N, iters, eta, seed, out = float(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), sys.argv[7]; p = int(sys.argv[8]) if len(sys.argv) > 8 else 200; d = p//20
    f = start(sp, p, d); f = f/f.mean(); al = np.zeros(p, bool); al[d:p-d+1] = True; rng = np.random.default_rng(seed); t0 = time.time(); best = (-9, None)
    for it in range(iters):
        v, er, D, G, f = B0(f, alpha, N, rng); g = np.where(al, np.log(np.maximum(f, 1e-12))-2*G, 0); g -= np.sum(f*g)/p
        if it % 10 == 0: print("a=%.2f %s it %d B0=%.4f(%.4f) D=%.5f f %s min %.3g t %.0f" % (alpha, sp, it, v, er, D, " ".join("%.2f" % x for x in f[d:d+12]), f[al].min(), time.time()-t0), flush=True)
        f = np.where(al, f*np.exp(np.clip(eta*g, -.5, .5)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f = f/f.mean()
    v, er, D, G, f = B0(f, alpha, 8*N, rng); from pdlib import ks
    print("FINAL a=%.2f %s B0=%.4f(%.4f) D=%.5f KS %.1f f %s min %.3g" % (alpha, sp, v, er, D, ks(f)[0], " ".join("%.2f" % x for x in f[d:d+12]), f[al].min()), flush=True)
    open(out, "a").write(json.dumps(dict(alpha=alpha, start=sp, p=p, N=N, iters=iters, B0=v, err=er, D=D, KS=ks(f)[0], f=[round(float(x), 5) for x in f[:p//2+1]]))+"\n")
