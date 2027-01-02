"""parents and children for the search among parametrisations of the best arrangement (bandwidth of 16 modes is a real limit for the large coils: analysis of 1 Jan, 05:25 UTC)"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, deepstat, deepgen
N = 512; tt = np.arange(N) * 2 * np.pi / N; k = np.arange(1, 17); BN = np.zeros((N, 33)); BN[:, 0] = 1; BN[:, 1::2] = np.sin(np.outer(tt, k)); BN[:, 2::2] = np.cos(np.outer(tt, k)); FIT = np.linalg.pinv(BN)


def canon(x):
    """order of the coils: large 1 (current 2/3 of the largest), outer small, large 2, inner small; currents relative to the first"""
    c = x[:396].reshape(4, 3, 33); cur = np.r_[1.0, x[396:]]; L = gen.lengths(x[None])[0]; u = cur / cur.max(); o = [int(np.argmin(np.abs(u - v) + 10 * (np.abs(L - l) > 1.5))) for v, l in ((.667, 8.35), (1.0, 3.89), (.333, 8.44), (.39, 3.41))]
    return None if sorted(o) != [0, 1, 2, 3] else np.r_[c[o].ravel(), (cur[o] / cur[o[0]])[1:]]


def parents(pmax=-22.845, dirs=('runs/deep_d', 'runs/rc_d'), mdirs=('hop_b', 'hop_t', 'gr_a', 'rc_a', 'rc_b')):
    A = []
    for d in dirs: R, X = deepstat.load(d); A += [(r['phi'], x) for r, x in zip(R, X) if r['viol'] < 1e-3 and -22.9 < r['phi'] < pmax]
    for d in mdirs:
        for f in glob.glob('runs/%s/min_*.npz' % d): z = np.load(f); A += [(float(p), x) for x, p in zip(z['x'], z['phi']) if -22.9 < p < pmax]
    for f in sorted(glob.glob('runs/finish_*/p_*.npz')): z = np.load(f); A.append((float(np.log(z['J'])), z['x'])) if float(z['J']) < np.exp(pmax) and float(z['J']) > 1.1e-10 else None
    A = [(p, canon(np.asarray(x, float))) for p, x in A]; A = [a for a in A if a[1] is not None]; A.sort(key=lambda a: a[0]); return [a[1] for a in A]


def warp(c, a, f):
    u = tt + sum(a[m] * np.sin((m + 1) * tt + f[m]) / (m + 1) for m in range(len(a))); q = np.outer(u, k); B = np.ones((N, 33)); B[:, 1::2] = np.sin(q); B[:, 2::2] = np.cos(q); return (FIT @ (c @ B.T).T).T


def child(rng, V):
    """one or both large coils (sometimes a small one) with another parametrisation: u(t) = t + sum a_m sin(m t + f_m) / m, u' > 0.2"""
    i = int(min(len(V) - 1, rng.exponential(len(V) / 4))); x = V[i].copy(); c = x[:396].reshape(4, 3, 33).copy(); who = rng.random(4) < np.array([0.8, 0.1, 0.5, 0.1]); who[0 if rng.random() < 0.7 else 2] = True; amp = 0.0
    for j in np.where(who)[0]:
        while True:
            n = int(rng.integers(1, 7)); a = rng.normal(size=n); s = float(np.exp(rng.uniform(np.log(0.03), np.log(0.9)))); a *= s / np.sqrt((a ** 2).sum()); f = rng.uniform(0, 2 * np.pi, n)
            if (1 + sum(a[m] * np.cos((m + 1) * tt + f[m]) for m in range(n))).min() > 0.2: break
        c[j] = warp(c[j], a, f); amp = max(amp, s)
    return np.r_[c.ravel(), x[396:]], amp, i
