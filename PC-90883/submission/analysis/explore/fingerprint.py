"""Diagnosis: is a trained network better on training events because it recognises their exact masses? eps on 1M training events and on validation events with noise on the momenta and impact
points that enter the pair features (option smear, in units of the detector resolution). If only the training events lose, the exact values served as a fingerprint."""
import sys, torch
sys.path.insert(0, '/workspace/code'); torch.backends.cuda.matmul.allow_tf32 = True
import metrics, train as T
from data import Store
name = sys.argv[1]
s = torch.load(f'/workspace/runs/trials/{name}/net.pt', map_location='cpu', weights_only=False); c = {**T.DEFAULT, **s['cfg']}
tr, va = Store.cached('/workspace/cache/train', 'cuda', c, 1000000), Store.cached('/workspace/cache/val', 'cuda', c)
net = T.build(c, tr); net.load_state_dict(s['state'])
plain = T.evaluate
for size in [float(x) for x in sys.argv[2:]]:
    q = {**c, 'aux': 0, 'hide': 0, 'smear': size}
    T.evaluate = (lambda n, st, i, w, sg, cc, **k: plain(n, st, i, w, sg, cc, augment=True, **k)) if size else plain
    torch.manual_seed(1)
    a, b = (metrics.fast(T.predict(net, st, q, False), st.y) for st in (tr, va))
    print(f'{name} smear {size}: training events {a["eps"]:.5f}, validation {b["eps"]:.5f}, gap {a["eps"] - b["eps"]:.5f}', flush=True)
