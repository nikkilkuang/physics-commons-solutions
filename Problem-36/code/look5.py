"""describe the best designs per niche of an evo5 island: look5.py DIR [n per niche] [niches]"""
import os, sys, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')      # 16 cores only: never let BLAS take all visible cores
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
z = np.load(sys.argv[1] + '/archive.npz'); X = z['x']; M = json.loads(str(z['meta'])); n = int(sys.argv[2]) if len(sys.argv) > 2 else 1; nn = int(sys.argv[3]) if len(sys.argv) > 3 else 5
seen = {}
def links(c):
    g = np.swapaxes(c @ gen.F0[::2].T, 1, 2); o = {}
    for G in range(4):
        for i in range(4):
            for j in range(i + (G == 0), 4):
                l = int(np.round(gen.linking(g[i][None], g[j] * gen.T4[G])[0]))
                if l: o['%d-%d.%d' % (i, j, G)] = l
    return o
for x, m in zip(X, M):
    k = m['niche']
    if k not in seen and len(seen) >= nn: continue
    seen[k] = seen.get(k, 0) + 1
    if seen[k] > n: continue
    c = x[:396].reshape(4, 3, 33); D = gen.desc(x)[0]; g = np.swapaxes(c @ gen.F0.T, 1, 2); lk = np.round(gen.linking(np.swapaxes(c @ gen.Q0.T, 1, 2), gen.AXC)).astype(int)
    R = np.hypot(g[..., 0], g[..., 1]); print(k, 'F %.3f J %.3e' % (m['F'], m['J']), m['op'], 'n', round(m.get('n', 0)))
    for i in range(4):
        o = g[i, R[i].argmax()]; print('    coil %d link %2d L %.2f I %.2f  centroid (%.2f %.2f %.2f)  R %.2f..%.2f  z %.2f..%.2f  phi at Rmax %.0f' % (i, lk[i], D[i, 0], np.r_[1, x[396:]][i], *c[i, :, 0], R[i].min(), R[i].max(), g[i, :, 2].min(), g[i, :, 2].max(), np.degrees(np.arctan2(o[1], o[0]))))
    print('    coil links', links(c))
