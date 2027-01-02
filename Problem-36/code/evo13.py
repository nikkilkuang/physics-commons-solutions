"""Staged search by the number of turns around the plasma, version 13: evo12 with founders from two more generators.  Without the coil-coil limit only the turns of each coil around the plasma are protected
(the turns around the machine axis change freely), so one league per multiset of these numbers is a complete list.  Founder names in the config: '@1,1 1,0 1,0 0,0' (classgen.py), '#1,1/1,1/1,0/0,0'
(compact coils, knots.py), '&' (three short helical coils and a small one, founders.tri), '~...' (one coil in the opposite sense), '%1,0,0,-1' (archived design of a signed class), '$1' (known ghost minimum with one coil replaced).      usage: CUDA_VISIBLE_DEVICES=g python evo13.py OUT SEED HOURS CONFIG.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo12, evo6, gen, knots, founders, classgen
_rs = gen.random_start


def random_start(rng, fam, p):
    if fam[0] == '#':
        q = dict(p, big=0.0); c, cur = knots.make(rng, q, tuple(tuple(int(v) for v in s.split(',')) for s in fam[1:].split('/')))[0]; return c, cur / cur[0]
    if fam[0] == '&': c, cur = founders.tri(rng, dict(p, big=0.0))[0]; return c, cur / cur[0]
    return _rs(rng, fam, p)




def signed_start(rng, fam, p):
    """'~<name>': founder <name> with one of the coils that link the plasma running in the opposite sense (classes with negative turns, missing in all earlier lists); '%<class>': archived design of this signed class (analysis/signed_top.npz)"""
    if fam[0] == '~':
        c, cur = signed_start(rng, fam[1:], p); c = np.array(c, float); j = [i for i in range(4) if classgen.turns(c[i])[0]]
        if j: i = int(rng.choice(j)); c[i] = classgen.reverse(c[i])
        return c, cur
    if fam[0] == '$':                                                         # known ghost minimum (any family with equal chance) with some of its coils replaced by random ones that have the same number of turns around the plasma
        global _known
        if _known is None: z = np.load(KNOWN); _known = [z['x'][z['fam'] == k] for k in range(z['fam'].max() + 1)]; _known = (_known, [X for X in _known if sum(abs(classgen.turns(q)[0]) for q in X[0][:396].reshape(4, 3, 33)) == 1])          # all families; '$1a': only those with one coil around the plasma
        L = _known[fam[-1] == 'a']; X = L[int(rng.integers(len(L)))]; x = X[int(rng.integers(len(X)))]; c = np.array(x[:396]).reshape(4, 3, 33).copy(); cur = np.r_[1.0, x[396:]]; w = [classgen.turns(q)[0] for q in c]; s = 1 if sum(a * b for a, b in zip(w, cur)) >= 0 else -1
        for i in rng.permutation(4)[:int(fam[1])]:
            t = (1, int(rng.choice([-1, 0, 1, 1, 2]))) if w[i] else (0, int(rng.choice([0, 0, 0, 1]))); d = None
            while d is None: d = classgen.coil(rng, t, p)
            c[i] = classgen.reverse(d) if w[i] * s < 0 else d; cur[i] *= np.exp(0.3 * rng.normal())
        return gen.finish(rng, c, cur)
    if fam[0] == '%':
        global _top
        if _top is None: z = np.load('analysis/signed_top.npz'); _top = {k: z['x'][z['cls'] == k] for k in set(z['cls'])}
        X = _top[fam[1:]]; x = X[min(int(rng.exponential(12.0)), len(X) - 1)]; c = np.array([gen.noise(rng, q, float(rng.choice([0.01, 0.05, 0.1])), 6, 1.5) for q in x[:396].reshape(4, 3, 33)]); return c, np.r_[1.0, x[396:]]
    return random_start(rng, fam, p)


_top = None; _known = None; KNOWN = '/workspace/runs/tabu_r_known.npz'
gen.random_start = signed_start


def main(): evo6.Bandit = evo12.Classes; evo6.main()


if __name__ == '__main__': main()
