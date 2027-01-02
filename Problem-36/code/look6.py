"""best member of the deepest funnels of an evo6 run: look6.py DIR [n]"""
import os, sys, json
os.environ['JAX_PLATFORMS'] = 'cpu'; os.environ.setdefault('OPENBLAS_NUM_THREADS', '2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
z = np.load(sys.argv[1] + '/archive.npz'); X = z['x']; M = json.loads(str(z['meta'])); n = int(sys.argv[2]) if len(sys.argv) > 2 else 4; seen = []
for x, m in zip(X, M):
    if m['fid'] in seen: continue
    seen.append(m['fid'])
    if len(seen) > n: break
    c = x[:396].reshape(4, 3, 33); D = gen.desc(x)[0]; g = np.swapaxes(c @ gen.F0.T, 1, 2); lk = np.round(gen.linking(np.swapaxes(c @ gen.Q0.T, 1, 2), gen.AXC)).astype(int); R = np.hypot(g[..., 0], g[..., 1]); cur = np.r_[1, x[396:]]
    print('funnel', m['fid'], m['niche'], 'F %.3f J %.3e' % (m['F'], m['J']), m['op'])
    for i in np.argsort(-D[:, 0]): print('    link %2d L %.2f I %.2f |centroid| (%.2f %.2f %.2f) R %.2f..%.2f z %.2f..%.2f' % (lk[i], D[i, 0], cur[i], *D[i, 1:4], R[i].min(), R[i].max(), g[i, :, 2].min(), g[i, :, 2].max()))
