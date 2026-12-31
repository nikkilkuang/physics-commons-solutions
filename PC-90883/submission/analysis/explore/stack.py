"""Diagnosis: is there simple physics information that a trained network does not use? Boosted trees get the output of the network and many physics features of the event, and are fitted on one half of
the validation file and tested on the other. Every event is turned by charge conjugation so that the network says B0; the trees correct the probability that this is right."""
import sys, time, numpy as np, torch, lightgbm as lgb
sys.path.insert(0, '/workspace/code'); torch.set_num_threads(8)
from data import Store, triple_vertex, pair_features, composites, SPOT, MK, MPI, cms, EBEAM
from features import TRK
name, n = sys.argv[1], int(sys.argv[2])
c = dict(pairs=True, vertex=True, no_id=False, comp=False, spot=True, sig=True, vfit=True, pid_log=True, zx=True)
S = Store.cached('/workspace/cache/val', 'cpu', c, n)
z = torch.from_numpy(np.load(f'/workspace/runs/trials/{name}/val_logit.npy')[:n]).double()
y = S.y.double() * 2 - 1; s = torch.where(z >= 0, 1.0, -1.0)
F, names = [], []
def add(nm, x): F.append(x.float().numpy()); names.append(nm)
t0 = time.time()
out = {}
for part in torch.arange(n).split(20000):
    x, kd, m, g, _ = S.batch(part, 31)
    sp = s[part].float(); f0, nt = S.dims[0], S.dims[1]
    T = x[:, 1:11, f0:f0 + nt].float() * (kd[:, 1:11] == 1)[..., None]; tr = kd[:, 1:11] == 1
    q = T[..., 0] * sp[:, None]
    cl = kd == 2
    pc = g[..., :3]
    m2 = g[..., 7]; E = torch.sqrt((pc ** 2).sum(-1) + m2) * (tr_all := (kd == 1) | cl)
    Ps, Es = (pc * tr_all[..., None]).sum(1), E.sum(1)
    R = torch.sqrt(((Es[:, None] - E[:, 1:11]) ** 2 - ((Ps[:, None] - pc[:, 1:11]) ** 2).sum(-1)).clamp(min=0)) * tr
    e, mu, K, pi, p = (T[..., 38 + i] for i in range(5)); ps = T[..., 1]
    o = {}
    for i in range(7):
        o[f'q{i}'] = q[:, i]
        for nm, v in (('p', ps), ('cos', T[..., 3]), ('pt', T[..., 6]), ('e', e), ('mu', mu), ('K', K), ('pr', p), ('d0', T[..., 51]), ('dz', T[..., 54]), ('dsig', T[..., nt - 9]), ('vsig', T[..., nt - 7]), ('rec', R)):
            o[f'{nm}{i}'] = v[:, i]
    o['Q'] = q.sum(1)
    for nm, w in (('K', K), ('e', e), ('mu', mu), ('pr', p), ('slow', torch.exp(-(ps / .15) ** 2) * pi), ('fast', torch.sigmoid((ps - 1.8) / .2) * pi), ('p', ps), ('Kp', K * ps), ('ep', e * ps), ('mup', mu * ps), ('elow', e * (ps < 1)), ('mulow', mu * (ps < 1))):
        o['sum_' + nm] = (q * w).sum(1); o['abs_' + nm] = (w * tr).sum(1)
    i, j = torch.combinations(torch.arange(6), 2).T
    P = pc[:, 1:11]; p2 = (P ** 2).sum(-1)
    for nm, a, b in (('Kpi', MK, MPI), ('piK', MPI, MK), ('pipi', MPI, MPI)):
        ea, eb = torch.sqrt(p2[:, i] + a * a), torch.sqrt(p2[:, j] + b * b)
        mm = torch.sqrt(((ea + eb) ** 2 - ((P[:, i] + P[:, j]) ** 2).sum(-1)).clamp(min=0)) * (tr[:, i] & tr[:, j])
        for k in range(len(i)): o[f'm{nm}{int(i[k])}{int(j[k])}'] = mm[:, k]
    # charge of displaced vertices of two and three tracks, weighted by their quality
    v = triple_vertex(g[:, :11], kd[:, :11], torch.tensor([*SPOT, 0.0]))[:, 1:, 1:, 1:]
    chi, sg, al, st = torch.exp(v[..., 0] * 3) - .1, torch.exp(v[..., 3] * 3) - .1, torch.sinh(v[..., 4] * 3), torch.exp(v[..., 6] * 3) - .1
    a, b, d = torch.combinations(torch.arange(10), 3).T
    Q3 = q[:, a] + q[:, b] + q[:, d]; use = tr[:, a] & tr[:, b] & tr[:, d]
    for lo in (4., 15., 50.):
        w = use & (chi[:, a, b, d] < 6) & (sg[:, a, b, d] > lo) & (al[:, a, b, d] > 0)
        o[f'v3_{int(lo)}'] = (Q3 * w).sum(1); o[f'n3_{int(lo)}'] = w.sum(1)
    best = torch.where(use & (chi[:, a, b, d] < 10) & (al[:, a, b, d] > 0) & (Q3.abs() < 2), sg[:, a, b, d], torch.zeros(()))
    top = best.max(1); o['v3_best'], o['v3_bestQ'] = top[0], Q3.gather(1, top[1][:, None])[:, 0]
    fe = x[:, 0, :S.dims[0]].float()
    for k in range(1, S.dims[0]): o[f'ev{k}'] = fe[:, k]
    for k, vv in o.items(): out.setdefault(k, []).append(vv.float())
names = list(out); X = np.stack([torch.cat(out[k]).numpy() for k in names], 1)
print(X.shape, f'{time.time() - t0:.0f} s', flush=True)
h = n // 2; t = ((y * s).numpy() > 0).astype(np.float32); a = z.abs().numpy()
ks = np.linspace(.7, 1.1, 41); k = ks[np.argmin([np.logaddexp(0, -(2 * t[:h] - 1) * a[:h] * k).mean() for k in ks])]
base = lambda r: 1 - np.mean((2 * t[h:] - 1 - r) ** 2)
print('network alone, second half', base(np.tanh(k * a[h:] / 2)))
par = dict(objective='binary', learning_rate=.03, num_leaves=31, min_data_in_leaf=2000, feature_fraction=.4, bagging_fraction=.7, bagging_freq=1, lambda_l2=20, num_threads=9, verbose=-1)
for nm, XX in (('only |z| (recalibration)', a[:, None]), ('|z| and the physics features', np.concatenate([a[:, None], X], 1))):
    d = lgb.Dataset(XX[:h], t[:h], init_score=k * a[:h], free_raw_data=False); dv = lgb.Dataset(XX[h:], t[h:], init_score=k * a[h:], reference=d)
    ev = {}
    m = lgb.train(par, d, 400, valid_sets=[dv], callbacks=[lgb.record_evaluation(ev)])
    for it in (50, 100, 200, 400):
        r = np.tanh((k * a[h:] + m.predict(XX[h:], num_iteration=it, raw_score=True)) / 2); print(nm, it, 'trees', base(r), flush=True)
    if XX.shape[1] > 1:
        imp = m.feature_importance('gain'); o = np.argsort(-imp)[:25]; print([(('|z|', *names)[i], int(imp[i])) for i in o])
