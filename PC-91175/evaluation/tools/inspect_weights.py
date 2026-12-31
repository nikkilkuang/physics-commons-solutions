"""Inside a container (no data mounted): structure of a weights file, loaded with weights_only=True.  python -I inspect_weights.py FILE [FILE ...]
Lists the keys, counts tensors and parameters, and compares the state of every structure with the parameters and buffers of PairingNet."""
import sys, collections
sys.path.insert(0, '/sub/model')
import torch
from network import PairingNet
for f in sys.argv[1:]:
    s = torch.load(f, map_location='cpu', weights_only=True)
    print(f, 'top-level keys', list(s), 'structures', len(s['structures']))
    tot = nets = 0; extra = collections.Counter(); consts = set(); wsum = 0.
    for z in s['structures']:
        keys = set(z); net = PairingNet(z['networks'], **z['net']); ref = net.state_dict()
        if set(z['state']) != set(ref) or any(z['state'][k].shape != ref[k].shape for k in ref): print('   MISMATCH with PairingNet in a structure', z['net'])
        for k in keys - {'net', 'networks', 'weight', 'group', 'state'}: extra[k] += 1
        tot += sum(v.numel() for k, v in z['state'].items() if k != 'constants'); nets += z['networks']; wsum += float(z['weight'].sum())
        consts.add(tuple(round(float(x), 6) for x in z['state']['constants'][0]))
        dt = {str(v.dtype) for v in z['state'].values()}
    print(f'   networks {nets}, parameters {tot} ({tot / nets:.0f} per network), sum of weights {wsum:.6f}, dtypes {dt}, other keys {dict(extra)}')
    print(f'   constants buffer (calibration): {consts}; weights per network: {sorted({round(float(w), 8) for z in s["structures"] for w in z["weight"]})}; groups {sorted({int(g) for z in s["structures"] for g in z["group"]})[:5]}... ({len({int(g) for z in s["structures"] for g in z["group"]})} groups)')
