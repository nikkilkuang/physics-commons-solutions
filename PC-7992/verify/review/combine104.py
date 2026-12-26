import sys, numpy as np
from flint import nmod_mat
files = sys.argv[1:]
D = [np.load(f) for f in files]
p = int(D[0]['p']); assert all(int(d['p']) == p for d in D)
gens = D[0]['gens']  # 15 x 625
for d in D: assert np.array_equal(d['gens'], gens)
def rank(M): return nmod_mat((np.asarray(M) % p).tolist(), p).rank()
Tc = np.hstack([d['Tc'] for d in D]); SW = np.hstack([d['SW'] for d in D])
orb = gens.T
r_orb = rank(orb.T)
r_T = rank(np.hstack([Tc, orb]).T) - r_orb
r_graph = rank(np.vstack([np.hstack([Tc, orb]), np.hstack([SW, np.zeros((25, orb.shape[1]), dtype=np.int64)])]).T) - r_orb
r_SW = rank(SW.T)
print('files', files)
print('orbit rank', r_orb, '| T-values span (mod orbit):', r_T, '| graph rank (T,SW):', r_graph, '| SW-values span:', r_SW)
print('SW is a function of T across labels:', r_graph == r_T, '| C invertible (rank 25):', r_SW == 25 and r_T == 25)
