"""Prediction of the submitted model. Every event is scored on its own: no randomness, no statistics of the batch, float32 on every device.
Score = weighted mean of the outputs of all networks of the run (logarithm of the density ratio signal / background, up to a constant)."""
import os
import numpy as np, torch
from network import PairingNet


class Model:
    def __init__(self, seed, device='cpu', together=8):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'weights_seed{seed}.pt')
        saved = torch.load(path, map_location='cpu', weights_only=True)
        self.device, self.groups = torch.device(device), []
        self.batch = 512 if self.device.type == 'cpu' else 16384                  # only for speed; the result does not depend on it
        for part in saved['structures']:                                            # networks of equal structure
            for i in range(0, part['networks'], together):
                state = {name: v[i:i + together] for name, v in part['state'].items()}
                net = PairingNet(len(next(iter(state.values()))), **part['net'])
                net.load_state_dict(state)
                self.groups.append((net.to(self.device).eval(), part['weight'][i:i + together].double().to(self.device)[:, None]))

    def predict(self, jets, njet):
        x = torch.tensor(np.asarray(jets, np.float32), device=self.device)
        n = torch.tensor(np.asarray(njet, np.int64), device=self.device)
        with torch.no_grad(): out = [sum((net(y[None], m[None]).double() * w).sum(0) for net, w in self.groups) for y, m in zip(x.split(self.batch), n.split(self.batch))]
        return torch.cat(out).cpu().numpy().astype(np.float32)


def load(seed, device='cpu'): return Model(seed, device)
