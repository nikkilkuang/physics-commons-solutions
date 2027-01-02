"""slow closings with every combination of the sides of all crossings, for all different ghost minima of every family; then the best combinations again with every position of the two coils that lie closest to each other.
The survey (ghostramp.py) had tried at most 24 combinations per ghost minimum; minima with five and more crossings have 32 to 1,024.
CUDA_VISIBLE_DEVICES=g python enum_closings.py OUT.npz NMAX NR N1 KEEP N2 TOP DIR[,DIR]
NMAX: combinations per ghost minimum (all of them if there are not more; otherwise all with up to two changes and a random choice of the others); N1 iterations each (limit closed slowly over NR); second round: the TOP best combinations of every
family, shorter coil of each of the two closest pairs moved by 0.08 m to one of six sides; the KEEP best of each family go on to N2 iterations. 
Progress is kept in OUT.npz (restart: finished batches are skipped)."""
import os, sys, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, deep, ghosthop, ghostramp as gr, gen, twin_closings as tc
B = 128; K = np.load('/workspace/runs/tabu_r_known.npz', allow_pickle=True)


def combos(x, nmax, rng, dflip=0.03, dmin=0.024):
    """as ghostramp.variants, up to nmax combinations"""
    c = x[:396].reshape(4, 3, 33); ks, pa = gr.crossings(c); ks = ks[:10]; pa = pa[:6]; n = len(ks); S = [s for r in range(n + 1) for s in itertools.combinations(range(n), r)]
    if len(S) > nmax: m = sum(len(s) <= 2 for s in S); S = S[:m] + [S[i] for i in sorted(m + rng.permutation(len(S) - m)[:max(nmax - m, 0)])]
    return [(s, np.r_[(gr.place(c, ks + pa, [-dflip if i in s else max(k['d'], dmin) for i, k in enumerate(ks + pa)])[0] if len(ks + pa) else c).ravel(), x[396:]]) for s in S]


if __name__ == '__main__':
    out, nmax, NR, N1, keep, N2, top = sys.argv[1], *(int(v) for v in sys.argv[2:8]); X, P, F = list(K['x']), list(K['phi']), list(K['fam']); nf = max(F) + 1
    if len(sys.argv) > 8:
        Y, Q, _ = ghosthop.load(sys.argv[8].split(','))
        for y, p in zip(Y, Q): d = [k for k in range(len(X)) if F[k] >= nf and gen.ddist(gen.desc(y[None])[0], gen.desc(X[k][None])).min() < ghosthop.DFAM]; X.append(y); P.append(p); F.append(F[d[0]] if d else max(F) + 1)
    X, P, F = np.array(X), np.array(P), np.array(F); J = []; nm = 0
    for k in range(F.max() + 1):
        sel = []
        for i in [i for i in np.argsort(P) if F[i] == k]:
            if all(gen.ddist(gen.desc(X[i][None])[0], gen.desc(X[q][None])).min() > 0.03 for q in sel): sel.append(i)
        n0 = len(J); nm += len(sel)
        for i in sel: J += [(k, int(i), str(s), 'none', y) for s, y in combos(X[i], nmax, np.random.default_rng([17, i]))]
        print('family %d: %d different ghost minima, %d closings' % (k, len(sel), len(J) - n0), flush=True)
    print(nm, 'ghost minima', len(J), 'closings', flush=True); D = deep.Deep(); CC = D.lim['cc']; t = time.time(); R = dict(phi=[], viol=[], x=[], its=[]); J0 = len(J)
    if os.path.exists(out): z = np.load(out, allow_pickle=True); R = dict(phi=list(z['phi']), viol=list(z['viol']), x=list(z['x']), its=list(z['its']))
    def save(): np.savez(out + '.tmp.npz', phi=np.array(R['phi']), viol=np.array(R['viol']), x=np.array(R['x']), its=np.array(R['its']), fam=np.array([j[0] for j in J[:len(R['phi'])]]), ghost=np.array([j[1] for j in J[:len(R['phi'])]]), flips=np.array([j[2] for j in J[:len(R['phi'])]]), side=np.array([j[3] for j in J[:len(R['phi'])]])); os.replace(out + '.tmp.npz', out)
    def batch(x, its, cc, dcc):
        m = len(x); x = np.concatenate([x, np.repeat(x[:1], B - m, 0)]); S = D.init(x, np.full(B, cc), np.full(B, dcc))
        for it in range(0, its, 50): S, H = D.run(S, 50)
        return np.asarray(S['x'])[:m], np.nan_to_num(np.asarray(H['phi'][-1])[:m], nan=99.0), np.nan_to_num(np.asarray(H['viol'][-1])[:m], nan=9.0)
    def go(n):
        while len(R['phi']) < n:
            b = len(R['phi']); q = J[b:min(b + B, n)]; x, p, v = batch(np.array([j[4] for j in q]), N1, gr.CC0, (CC - gr.CC0) / NR); R['x'] += list(x); R['phi'] += p.tolist(); R['viol'] += v.tolist(); R['its'] += [N1] * len(q); save(); g = np.array(R['phi']); print('%d/%d  %.0f s  best %.4f' % (len(g), n, time.time() - t, np.where(np.array(R['viol']) < 3e-3, g, 99).min()), flush=True)
    go(J0); fam = np.array([j[0] for j in J[:J0]]); p1 = np.array(R['phi'][:J0]); v1 = np.array(R['viol'][:J0]); E = []
    for k in range(fam.max() + 1):
        for i in [i for i in np.argsort(p1) if fam[i] == k and v1[i] < 3e-2][:top]:
            y = J[i][4]; c = y[:396].reshape(4, 3, 33); L = gen.lengths(y[None])[0]
            for n_, a, b, G in [p for p in tc.pairs(c) if p[0] > 0.3][:2]:
                m = a if L[a] < L[b] else b
                for s, (u, sg) in enumerate([(u, sg) for u in tc.sides(c, m) for sg in (1, -1)]): d = c.copy(); d[m][:, 0] += sg * 0.08 * u; E.append((k, J[i][1], J[i][2], '%d-%d-%d side %d' % (a, b, G, s + 1), np.r_[d.ravel(), y[396:]]))
    print(len(E), 'closings with moved coils', flush=True); J = J[:J0] + E; go(len(J)); fam = np.array([j[0] for j in J]); p1 = np.array(R['phi']); sel = np.concatenate([[i for i in np.argsort(p1) if fam[i] == k and p1[i] < -20][:keep] for k in range(fam.max() + 1)]).astype(int)
    for b in range(0, len(sel), B):
        q = sel[b:b + B]; q = [i for i in q if R['its'][i] < N2]
        if not q: continue
        x, p, v = batch(np.array([R['x'][i] for i in q]), N2 - N1, CC, 0.0)
        for i, a, c_, d in zip(q, x, p, v): R['x'][i], R['phi'][i], R['viol'][i], R['its'][i] = a, float(c_), float(d), N2
        save(); print('second stage %d/%d  %.0f s' % (min(b + B, len(sel)), len(sel), time.time() - t), flush=True)
    p1, v1 = np.array(R['phi']), np.array(R['viol'])
    for k in range(fam.max() + 1):
        m = [i for i in sel if fam[i] == k and v1[i] < 3e-3]; m = sorted(m, key=lambda i: p1[i])[:3]; print('family %2d  ghost %.3f  best closed %s' % (k, P[F == k].min(), ' | '.join('%.4f (minimum %d, crossings %s, %s)' % (p1[i], J[i][1], J[i][2], J[i][3]) for i in m) or 'none'))
