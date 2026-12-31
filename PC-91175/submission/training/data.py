"""Training and validation events of the task (prep/public). There is no code that reads test events."""
import os
import numpy as np, torch

PARTS = 5                                                  # parts of the training events, for cross-fitting: smooth signal weights, density ratio of the mixed events
UNIT = 2. ** 24                                            # weights are stored as integers in units of 2^-24 events


class Data:
    """Training events: jets x (N, 10, 4), number of selected jets n, label y (0 three-tag data, 1 top, 2 signal), weight w.
    part: number of the event modulo 5, for cross-fitting. val: the same four arrays for the validation events, used only to print the loss."""
    def __init__(self, path, device):
        self.device = device
        self.x, self.n, self.y, self.w = self.read(path, 'train')
        self.val = self.read(path, 'val')
        self.part = torch.arange(len(self.y), device=device) % PARTS
        # 0.3% of the three-tag events and some top events have negative weights (0.06% of the yield). With them the loss would have no lower bound. They are set to zero.
        self.w = torch.where(self.y < 2, self.w.clamp(min=0), self.w)

    def read(self, path, name):
        jets, njet, label, weight = [np.load(os.path.join(path, f'{name}_{k}.npy')) for k in ('jets', 'njet', 'label', 'weight')]
        put = lambda a, t: torch.tensor(a, dtype=t, device=self.device)
        return put(jets, torch.float32), put(njet.astype(np.int64), torch.int64), put(label.astype(np.int64), torch.int64), put(weight / UNIT, torch.float32)
