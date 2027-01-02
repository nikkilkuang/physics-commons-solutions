"""signature of the arrangement of a design: link numbers of every coil pair with the four images, independent of the order of the coils and of the chosen images.
Two designs with different signatures cannot be deformed into each other without coils passing through each other."""
import os, sys, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, linkgpu
P = linkgpu.PAIRS


def sigs(X):
    L = linkgpu.links(X); G = {}
    for k, (i, j, g) in enumerate(P): G.setdefault((min(i, j), max(i, j)), []).append(k)
    out = []
    for l in L: out.append(' '.join(sorted(''.join('%+d' % v for v in sorted(l[k])) for k in G.values())))
    return np.array(out)


if __name__ == '__main__':
    import gen, collections
    z = np.load(sys.argv[1]); F, X = z['F'], z['x']; k = np.where(F < float(sys.argv[2]))[0]; k = k[np.argsort(F[k])]; S = sigs(X[k]); D = gen.desc(X[k]); u = {}
    print(len(k), 'designs,', len(set(S)), 'signatures')
    for n, i in enumerate(k): u.setdefault(S[n], []).append(n)
    for s, q in sorted(u.items(), key=lambda a: F[k[a[1][0]]])[:int(sys.argv[3])]: print('F %.3f  n %4d  distance of its best to the overall best %.2f   %s' % (F[k[q[0]]], len(q), gen.ddist(D[0], D[q[:1]])[0], s))
