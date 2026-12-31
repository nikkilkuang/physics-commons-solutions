"""Diagnosis: is a final network better on training events because it recognises their exact masses? eps on 1,024,000 training events and on the validation events, with noise on the momenta and impact
points that enter the pair and triple features (in units of the detector resolution: tracks 0.4%, photons 2.5% of the momentum). If only the training events lose, the exact values served as a fingerprint.
   python fingerprint_final.py --network net.pt --code CODE_FOLDER --out FILE.json SIZE [SIZE ...]"""
import argparse, json, sys
from concurrent.futures import ProcessPoolExecutor
ap = argparse.ArgumentParser(); ap.add_argument('--network', required=True); ap.add_argument('--code', required=True); ap.add_argument('--out', required=True); ap.add_argument('--groups', type=int, default=10); ap.add_argument('sizes', type=float, nargs='+'); a = ap.parse_args()
sys.path.insert(0, a.code)
import numpy as np, torch
import features, metrics
from data import Store
from train import build, predict
KEYS = ['trk', 'clu', 'evt', 'nt', 'nc', 'y']; size = 0.0
def part(path, n):
    with ProcessPoolExecutor(5) as pool: parts = list(pool.map(features.one_group, [(path, g, True, False) for g in range(n)]))
    return {k: np.concatenate([p[i] for p in parts]) for i, k in enumerate(KEYS)}
whole = Store.batch
def noisy(self, idx, n, sign=None):
    x, k, m, g, bits = whole(self, idx, n, sign)
    if size:
        s = torch.randn(k.shape, device=g.device) * size * ((k == 1) * 0.004 + (k == 2) * 0.025); r = torch.randn(*k.shape, 3, device=g.device) * (size * g[..., 8] * (k == 1))[..., None].clamp(max=0.01)
        g = torch.cat([g[..., :3] * (1 + s)[..., None], g[..., 3:6] + r, g[..., 6:]], -1)
    return x, k, m, g, bits
if __name__ == '__main__':
    torch.backends.cuda.matmul.allow_tf32 = True
    f = torch.load(a.network, map_location='cpu', weights_only=True); c = f['config']; S = {'training': Store(part('/data/TFlaT_training_samples.parquet', a.groups), 'cuda', c), 'validation': Store(part('/data/TFlaT_validation_samples.parquet', a.groups), 'cuda', c)}
    net = build(c, S['training'], 'cuda'); net.load_state_dict(f['state']); Store.batch = noisy; rows = []
    for size in a.sizes:
        torch.manual_seed(1); e = {k: float(metrics.fast(predict(net, s, c) * f['k'], s.y)['eps']) for k, s in S.items()}; rows.append({'noise': size, **e, 'gap': e['training'] - e['validation']}); print(rows[-1], flush=True)
    json.dump({'network': a.network, 'events': {k: s.n for k, s in S.items()}, 'rows': rows}, open(a.out, 'w'), indent=1)
