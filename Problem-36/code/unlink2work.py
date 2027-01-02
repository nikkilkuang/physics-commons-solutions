"""worker of unlink2.py (NumPy only; must not import JAX)"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '1'
import heapq, itertools, numpy as np, gen


def width(k): return 0.18 if k['d'] < 0.11 else 0.3


def singles(a):
    """crossings of a design (closest first) and the designs with one of them flipped"""
    x, dmax, nmax = a; c = x[:396].reshape(4, 3, 33); ks = [k for k in gen.contacts(c, dmax) if k['ang'] > 12]; ks.sort(key=lambda k: k['d']); ks = ks[:nmax]
    return ks, np.array([np.r_[gen.flip(c, k, width(k), share=0.5).ravel(), x[396:]] for k in ks]) if ks else np.zeros((0, 399))


def combos(a):
    """the cheapest sets of flips that undo every link: x, crossings, link vector l0 [36], change of the link vector by every single flip dl [nk, 36], number wanted, seed"""
    x, ks, l0, dl, target, want, seed = a; rng = np.random.default_rng(seed); c = x[:396].reshape(4, 3, 33); cost = np.array([max(k['d'], 0.02) + 0.08 for k in ks]); opts = []
    for p in np.where(l0 != target)[0]:                                         # every linked pair on its own: subsets of its crossings whose changes add up to the wanted one
        cand = [i for i in range(len(ks)) if dl[i, p] != 0][:9]; need = target[p] - l0[p]; o = []
        for r in range(1, 5):
            for s in itertools.combinations(cand, r):
                if dl[list(s), p].sum() == need: o.append((float(cost[list(s)].sum()), s))
        if not o: return np.zeros((0, 399)), []
        o.sort(); opts.append(o[:12])
    H, seen, sets = [(sum(o[0][0] for o in opts), (0,) * len(opts))], {(0,) * len(opts)}, []            # cheapest combinations over all pairs, in order of cost
    while H and len(sets) < want:
        q, ix = heapq.heappop(H); sets.append((q, sorted({i for o, k in zip(opts, ix) for i in o[k][1]})))
        for d in range(len(ix)):
            j = ix[:d] + (ix[d] + 1,) + ix[d + 1:]
            if ix[d] + 1 < len(opts[d]) and j not in seen: seen.add(j); heapq.heappush(H, (q - opts[d][ix[d]][0] + opts[d][ix[d] + 1][0], j))
    out, inf = [], []
    for q, s in sets:
        for v in range(2):                                                       # two versions of every set: standard bumps, and random widths, gaps and shares
            d = c
            for i in s: d = gen.flip(d, ks[i], width(ks[i]) if v == 0 else float(rng.choice([0.12, 0.2, 0.3, 0.45])), 0.1 if v == 0 else float(rng.choice([0.08, 0.1, 0.13])), 0.5 if v == 0 else float(rng.choice([0.0, 0.5, 1.0])))
            out.append(np.r_[d.ravel(), x[396:]]); inf.append((round(q, 3), len(s)))
    return np.array(out), inf
