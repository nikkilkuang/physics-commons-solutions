"""Composition of the held-out background that uses the 1e-5 / 1e-4 budget of a final model (scores from evaluate.py --scores)."""
import sys, json; sys.path.insert(0, '/workspace/code'); sys.path.insert(0, '/workspace/code/dev')
import numpy as np, torch, data, synth
from cats import masks
torch.set_num_threads(4)
s = np.load(sys.argv[1]); o = np.argsort(-s, kind='stable'); x = np.load('/workspace/scratch/ho_bkg.npy', mmap_mode='r')
def desc(ix):
    X = torch.from_numpy(np.array(x[np.sort(ix)])); c = data.clean(X); pt, eta, phi = c[:, 3::3], c[:, 4::3], c[:, 5::3]; on = pt[:, :8] > 0
    d = synth.dr2(eta[:, :8], phi[:, :8], eta[:, 8:], phi[:, 8:]); nj = ((d < 0.16) & (pt[:, None, 8:] > 0)).any(2)
    l = synth.dr2(eta[:, :8], phi[:, :8], eta[:, :8], phi[:, :8]) + 100 * torch.eye(8)[None]; nl = ((l < 0.04) & (pt[:, None, :8] > 0)).any(2)
    iso = (on & ~nj & ~nl).sum(1); njet = (pt[:, 8:] > 0).sum(1); m = masks(X); f = lambda b: round(100 * float(b.float().mean()), 1)
    return {'events': len(ix), 'isolated leptons 0-1 [%]': f(iso <= 1), '2 [%]': f(iso == 2), '>=3 [%]': f(iso >= 3), 'isolated e + mu [%]': f(m[:, 1]), 'Z candidate [%]': f(m[:, 0]), '>=4 jets [%]': f(njet >= 4), 'MET > 100 GeV [%]': f(c[:, 0] > 100),
            'median leading lepton pT [GeV]': round(float(pt[:, :8].max(1).values.median()), 1), 'median HT [GeV]': round(float(pt[:, 8:].sum(1).median()), 1)}
r = {'top 20 (1e-5)': desc(o[:20]), 'top 200 (1e-4)': desc(o[:200]), 'all': desc(np.random.default_rng(0).choice(len(s), 200000, replace=False))}
print(json.dumps(r, indent=1)); json.dump(r, open(sys.argv[2], 'w'), indent=1)
