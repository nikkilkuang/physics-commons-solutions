import sys, os, json
os.environ['CUDA_VISIBLE_DEVICES'] = ''
sys.path.insert(0, 'code')
import numpy as np, coilbase as cb, topo
arch = json.load(open(sys.argv[1] + '/archive.json')); n = int(sys.argv[2])
print('F list', [round(a['F'], 3) for a in arch[:40]])
for a in arch[:n]:
    x = np.array(a['x']); c = x[:396].reshape(4, 3, 33); cur = np.concatenate([[1], x[396:]])
    ds = topo.describe(c, cur)
    b = [cb.basis(256)[d] for d in (1, 2)]
    v = np.einsum('iak,qk->iqa', c, b[0]); ac = np.einsum('iak,qk->iqa', c, b[1]); sp = np.linalg.norm(v, axis=-1)
    kap = np.linalg.norm(np.cross(v, ac), axis=-1) / sp ** 3; M = (kap ** 2 * sp).mean(1) / sp.mean(1)
    print('%.3f %.2e' % (a['F'], a['J']), a['fam'], a['counter'], ' '.join('%s=%s' % (k, ds[k]) for k in ('L', 'cur', 'axis', 'links', 'phi_out', 'phi_in', 'Rin', 'Rout', 'zmax')), 'M', np.round(M, 2), 'K', np.round(kap.max(1), 2))
