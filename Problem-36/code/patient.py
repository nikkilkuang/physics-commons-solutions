"""patient closings: the most promising slow closings of every family of ghost minima (the ones that came furthest in runs/gr_a, gh_a, rc_a, rc_b) are repeated with a slower increase of the coil-coil limit and followed
to convergence, without any threshold:   CUDA_VISIBLE_DEVICES=g python patient.py OUT.npz PER_FAMILY NR NIT [family numbers, comma separated]
OUT.npz: x, phi, viol, family, name of the closing, history of phi every 50 iterations (written every 100 iterations)"""
import os, sys, json, glob, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax.numpy as jnp, deep, ghosthop, ghostramp as gr, gen
SRC = 'runs/gr_a,runs/gh_test2,runs/gh_t3,runs/gh_a,runs/rc_a,runs/rc_b'.split(','); B = int(os.environ.get('B', '128'))


def closings():
    """every finished closing: family, number of iterations survived, lowest value at its end, name, rank, ghost minimum, variant"""
    X, P, I = ghosthop.load(SRC); H = ghosthop.Hop(1, 0, SRC, 'runs/gr_a/pool.npz', nlib=100); fam = {i: k for k, f in enumerate(H.F) for i in f}; name = {n: i for i, n in enumerate(I)}; R = collections.defaultdict(list)
    for d in SRC:
        n0 = json.load(open(d + '/n0.json')) if os.path.exists(d + '/n0.json') else {}
        for f in glob.glob(d + '/log_*.jsonl'):
            r_ = int(f.split('log_')[-1][:-6])
            for r in map(json.loads, open(f)):
                if r['ph'] != 'r' or r['job'][0] == 'r' and r['g'] < n0.get(str(r_), 0): continue          # first pass of runs/gr_a: the crossings were flipped by a faulty routine, repeated as jobs 'q'
                i = name['%s:g%d:%d' % (d, r_, r['g'])]; R[fam[i]].append((min(r['its'], 300), -r['phi'], '%s:g%d:%s' % (d, r_, r['job']), r_, r['g'], int(r['job'].split(':')[1]), i))
    return X, P, H, R


if __name__ == '__main__':
    out, n, NR, NIT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); X, P, H, R = closings(); F = [int(v) for v in sys.argv[5].split(',')] if len(sys.argv) > 5 else range(len(H.F)); J = []
    for k in F:
        q = sorted(R[k], reverse=True); seen = collections.Counter(); m = 0
        for a in q:
            if seen[a[6]] >= max(2, n // 6): continue                          # several ghost minima of each family
            seen[a[6]] += 1; V, ks = gr.variants(np.asarray(X[a[6]]), np.random.default_rng([a[3], a[4]])); s, y = V[a[5] if a[5] < len(V) else 0]; J.append((k, a[2], s, y, -a[1], a[0])); m += 1
            if m == n: break
    print('%d closings of %d families' % (len(J), len(F)), flush=True); D = deep.Deep(); CC = D.lim['cc']; t = time.time(); res = []
    for b in range(0, len(J), B):
        L = J[b:b + B]; x = np.array([a[3] for a in L] + [L[0][3]] * (B - len(L))); S = D.init(x, np.full(B, gr.CC0), np.full(B, (CC - gr.CC0) / NR)); h = []
        for it in range(0, NIT, 50):
            S, Q = D.run(S, 50); h.append(np.asarray(Q['phi'][-1]))
            if it % 100 == 50 or it + 50 >= NIT:
                p = h[-1][:len(L)]; cur = [dict(x=np.asarray(S['x'])[:len(L)], phi=p, viol=np.asarray(Q['viol'][-1])[:len(L)], h=np.array(h)[:, :len(L)].T)]; al = res + cur; m = [a for a in J[:b + len(L)]]
                np.savez(out, x=np.concatenate([a['x'] for a in al]), phi=np.concatenate([a['phi'] for a in al]), viol=np.concatenate([a['viol'] for a in al]), fam=np.array([a[0] for a in m]), name=np.array([a[1] for a in m]), flips=np.array([str(a[2]) for a in m]), **{'h%d' % i: a['h'] for i, a in enumerate(al)})
                best = {k: round(float(min(p[i] for i in range(len(L)) if L[i][0] == k)), 3) for k in sorted({a[0] for a in L})}; print('batch %d  iteration %d  %.0f s  best by family' % (b // B, it + 50, time.time() - t), best, flush=True)
        res += cur
