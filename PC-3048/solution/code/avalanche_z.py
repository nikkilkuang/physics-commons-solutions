"""Duration of the largest avalanche against system size, both kinetics (output of avalanche.py).
Durations t90-t10, t90-t50 (between fixed fractions of the drop) and t10 (incubation), recorded during the run (array T; the curves C are stored on a grid that is too coarse at late times),
are averaged over samples; effective exponents log2(D(2L)/D(L)) with bootstrap errors.
Second table: the same for samples whose drop exceeds 1.2 (system-spanning events).   usage: avalanche_z.py av16.npz av32.npz av64.npz ..."""
import sys, numpy as np
rng = np.random.default_rng(3); R = {}
for f in sys.argv[1:]:
    z = np.load(f); T = z['T']; J = z['J2']; D = np.stack([T[..., 2]-T[..., 0], T[..., 2]-T[..., 1], T[..., 0]], -1)
    R[int(z['L'])] = (D, J)
Ls = sorted(R); nm = ('t90-t10', 't90-t50', 't10'); kn = ('equation (U)', 'relaxation')
for cut in (0.0, 1.2):
    print(f'samples with drop > {cut}: ' + ', '.join(f'L={L}: {(R[L][1] > cut).sum()}' for L in Ls))
    for k in (0, 1):
        for i in range(3):
            X = [R[L][0][R[L][1] > cut, k, i] for L in Ls]; m = [x.mean() for x in X]; e = [x.std()/np.sqrt(len(x)-1) for x in X]; B = np.array([[x[rng.integers(0, len(x), len(x))].mean() for x in X] for _ in range(400)]); ex = np.log2(B[:, 1:]/B[:, :-1]).std(0)
            print(f'  {kn[k]:13s} {nm[i]:8s} '+'  '.join(f'L={L}: {a:.1f}({b:.1f})' for L, a, b in zip(Ls, m, e))+'   exponents '+' '.join(f'{np.log2(b/a):.2f}({s:.2f})' for a, b, s in zip(m, m[1:], ex)))
