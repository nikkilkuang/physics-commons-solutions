"""How much of the error is scatter between trainings? eps of single networks and of averages of their logits (diagnosis only; the method has one network). Validation file."""
import sys, numpy as np, torch, itertools
sys.path.insert(0, '/workspace/code')
import metrics
y = torch.from_numpy(np.load('/workspace/cache/val/y.npy')).double()
def ev(z):
    ks = torch.linspace(.7, 1.3, 61); t = 2 * y - 1
    k = ks[torch.stack([torch.nn.functional.softplus(-t * z * k).mean() for k in ks]).argmin()]
    r = torch.tanh(k * z / 2); return float(1 - ((t - r) ** 2).mean()), float(k)
Z = {n: torch.from_numpy(np.load(f'/workspace/runs/trials/{n}/val_logit.npy')).double() for n in sys.argv[1:]}
for n, z in Z.items(): print(f'{n:28s} quadratic eps {ev(z)[0]:.5f} k {ev(z)[1]:.2f}')
for k in range(2, len(Z) + 1):
    for c in itertools.combinations(Z, k):
        if k == len(Z) or k == 2: print(k, ' + '.join(c), f'{ev(sum(Z[n] for n in c) / k)[0]:.5f}  rms difference of the outputs {float((torch.tanh(Z[c[0]] / 2) - torch.tanh(Z[c[1]] / 2)).pow(2).mean().sqrt()):.4f}')
