"""Training file only: mass of the rest of the event when one or two particles are taken away. Are the D and D* visible as peaks, and does it say something the pair masses do not?"""
import sys, numpy as np
sys.path.insert(0, '/workspace/final')
from features import TRK, CLU
N = 600000
D = '/workspace/cache/train/'
L = lambda k: np.load(D + k + '.npy', mmap_mode='r')
nt, nc, y = np.array(L('nt')[:N]).astype(int), np.array(L('nc')[:N]).astype(int), np.array(L('y')[:N])
T, C = np.array(L('trk')[:nt.sum()]).astype(float), np.array(L('clu')[:nc.sum()]).astype(float)
at = {k: i for i, k in enumerate(TRK)}
trk = np.zeros((N, 10, T.shape[1])); clu = np.zeros((N, 20, C.shape[1]))
mt, mc = np.arange(10) < nt[:, None], np.arange(20) < nc[:, None]
trk[mt], clu[mc] = T, C
ids = np.clip(trk[..., [at[k] for k in ('e_id', 'mu_id', 'pi_id', 'K_id', 'p_id')]], 0, 1)
ids /= np.maximum(ids.sum(-1, keepdims=True), 1e-6)
m2 = ids @ np.array([.000511, .10566, .13957, .49368, .93827]) ** 2
P, Pc = trk[..., 1:4], clu[..., :3]
E, Ec = np.sqrt((P ** 2).sum(-1) + m2) * mt, np.sqrt((Pc ** 2).sum(-1)) * mc
Ps, Es = P.sum(1) + Pc.sum(1), E.sum(1) + Ec.sum(1)
q = trk[..., 0]
M = np.sqrt(np.clip(Es ** 2 - (Ps ** 2).sum(-1), 0, None))
print('visible mass: fraction within 60 MeV of the B', np.mean(abs(M - 5.279) < .06), ' net charge 0:', np.mean(q.sum(1) == 0), ' both', np.mean((abs(M - 5.279) < .06) & (q.sum(1) == 0)))
R = np.sqrt(np.clip((Es[:, None] - E) ** 2 - ((Ps[:, None] - P) ** 2).sum(-1), 0, None))
b = np.array([.0411, .0001, .2730]); g = 1 / np.sqrt(1 - b @ b)
Estar = g * (E - P @ b); ps = np.sqrt(np.clip(Estar ** 2 - m2, 0, None))
lep = (ids[..., 0] + ids[..., 1] > .9) & (ps > 1.2) & mt
had = (ids[..., 2] > .8) & (ps > 1.9) & mt
right = (q * (2 * y[:, None] - 1))
for n, s in (('leptons p*>1.2', lep), ('pions p*>1.9', had), ('leptons 0.4<p*<1.0', (ids[..., 0] + ids[..., 1] > .9) & (ps > .4) & (ps < 1.0) & mt), ('kaons', (ids[..., 3] > .9) & mt & (ps > .3)), ('pions p*<0.2', (ids[..., 2] > .8) & (ps < .2) & mt)):
    r, w = R[s], right[s]
    h, e = np.histogram(r, bins=np.arange(1.7, 2.2, .02))
    print(n, s.sum()); print('  counts', h.tolist()); print('  charge asymmetry', [round(float(w[(r >= a) & (r < a + .02)].mean()), 2) for a in e[:-1]])
    big = np.histogram(r, bins=[0, .5, 1, 1.5, 1.8, 1.92, 1.98, 2.04, 2.2, 2.6, 3, 4, 6]); print('  coarse', big[0].tolist(), [round(float(w[(r >= a) & (r < c)].mean()), 2) for a, c in zip(big[1][:-1], big[1][1:])])
