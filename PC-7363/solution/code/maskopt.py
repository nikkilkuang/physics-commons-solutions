"""Optimized patterns of empty bins as starts for the maximization of B_0(alpha;.).
For a weight that is constant on its support S the number N of wrong positions compatible with all Poisson(2 alpha) neighbours has the mean
   EN(S) = sum_{t != 0} exp(-2 alpha (1 - c(t)/|S|)),   c(t) = |S intersected with S+t|,      and  B_0 = log p - alpha log(p/|S|) - E log(1+N) >= log p - alpha log(p/|S|) - log(1+EN).
The pattern of k empty pairs (|a| > d) is chosen by simulated annealing so that EN is minimal; then the values of all other bins are optimized as in maskscan.py (mirror ascent, exact gradient).
usage: maskopt.py p alpha k seed moves N iters out        (iters = 0: annealing only)"""
import sys, json, time, numpy as np
from bound0 import B0
p, alpha, k, seed, moves, N, iters, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
import os; d = p//int(os.environ.get("QD", 20)); half = p//2; rng = np.random.default_rng(9000+seed); t0 = time.time(); free = np.arange(d+1, half)      # the bin at pi (unpaired) is left out so that |S| is fixed
def auto(s): F = np.fft.rfft(s); return np.rint(np.fft.irfft(F*np.conj(F), p))
def EN(c, n): return float(np.exp(-2*alpha*(1-c[1:]/n)).sum())
def make(E): s = np.ones(p); s[:d] = 0; s[p-d+1:] = 0; s[E] = 0; s[p-E] = 0; return s
rand = [EN(auto(make(rng.choice(free, k, replace=False))), p-2*d+1-2*k) for _ in range(200)]
E = rng.choice(free, k, replace=False); s = make(E); n = int(s.sum()); c = auto(s); e = EN(c, n); best = (e, E.copy()); t = np.arange(p)
for m in range(moves):
    i = rng.integers(k); a = E[i]; b = free[rng.integers(len(free))]
    if m % 3 == 0: b = min(max(a+rng.integers(-3, 4), d+1), half-1)          # small shifts of one pair
    if s[b] == 0: continue
    x = np.array([a, p-a, b, p-b]); w = np.array([1., 1., -1., -1.]); s2 = np.r_[s, s]; dc = np.zeros(p)
    for xi, wi in zip(x, w): dc += 2*wi*s2[xi:xi+p]
    np.add.at(dc, (x[None, :]-x[:, None]).ravel() % p, np.outer(w, w).ravel()); c1 = c+dc; e1 = EN(c1, n); T = .02*e*(1-m/moves)**2+1e-9
    if e1 < e or rng.random() < np.exp((e-e1)/T): s[a] = s[p-a] = 1; s[b] = s[p-b] = 0; E[i] = b; c, e = c1, e1
    if e < best[0]: best = (e, E.copy())
E = np.sort(best[1]); s = make(E); e = EN(auto(s), n); low = np.log(p)-alpha*np.log(p/n); rec = dict(p=p, alpha=alpha, kind="opt", k=k, seed=seed, empty=[int(x) for x in E], EN=e, ENrandom=[float(np.mean(rand)), float(np.min(rand))], Jlow=low-np.log1p(e), Jlow_random=low-np.log1p(float(np.mean(rand))))
print("p=%d a=%g k=%d seed %d: EN optimized %.4f, random mean %.4f, best of 200 random %.4f; lower bound of B_0: %.4f against %.4f (t %.0f)" % (p, alpha, k, seed, e, rec["ENrandom"][0], rec["ENrandom"][1], rec["Jlow"], rec["Jlow_random"], time.time()-t0), flush=True)
if iters:
    f = s.copy(); f[d] = f[p-d] = 2.5; f /= f.mean(); al = f > 0; g2 = np.random.default_rng(seed); first = None
    for it in range(iters):
        v, er, D, G, f = B0(f, alpha, N, g2); first = v if first is None else first; g = np.where(al, np.log(np.maximum(f, 1e-12))-2*G, 0); g -= np.sum(f*g)/p
        f = np.where(al, f*np.exp(np.clip(.4*g, -.5, .5)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f = f/f.mean()
    v, er, D, G, f = B0(f, alpha, 8*N, g2, grad=False); rec.update(Bstart=first, B0=v, err=er, D=D, N=N, iters=iters, f=[round(float(x), 4) for x in f[:half+1]])
    print("  p=%d a=%g k=%d seed %d: B0 start %.3f -> %.4f(%.4f)  (t %.0f)" % (p, alpha, k, seed, first, v, er, time.time()-t0), flush=True)
open(out, "a").write(json.dumps(rec)+"\n")
