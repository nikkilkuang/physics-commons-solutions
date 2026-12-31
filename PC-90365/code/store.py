"""Pre-computed sparse features (only occupied objects and pairs are stored) so that a training step costs only the MLPs."""
import torch

PAIR_OF = {"ll": ("l", "l"), "lj": ("l", "j"), "jj": ("j", "j")}   # ordered pair keys -> object lists they index


class Store:
    def __init__(self, parts):
        """parts: list of [dict key -> (values [M,F], counts [n], local pair indices or None), fe [n,Fe]]. The list is
        emptied while it is concatenated, so that at most one feature block exists twice in memory."""
        self.fe = torch.cat([p[1] for p in parts])
        for p in parts:
            p[1] = None
        self.v, self.off, self.cnt, self.loc = {}, {}, {}, {}
        for k in list(parts[0][0]):
            z = [p[0].pop(k) for p in parts]
            c = torch.cat([t[1] for t in z])
            self.cnt[k] = c
            self.off[k] = torch.cumsum(c, 0) - c
            if k in PAIR_OF:
                self.loc[k] = torch.cat([t[2] for t in z])
            self.v[k] = torch.cat([t[0] for t in z])
            del z
        for k, v in [("event", self.fe), *self.v.items()]:
            if not bool(torch.isfinite(v).all()):
                raise ValueError(f"non-finite values in the {k} features")

    def __len__(self):
        return len(self.fe)

    def batch(self, idx):
        """Returns dict key -> (values, owner event in the batch[, first object index, second object index]), fe."""
        out, start = {}, {}
        for k, v in self.v.items():
            c = self.cnt[k][idx]
            own = torch.repeat_interleave(torch.arange(len(idx)), c)
            first = torch.cumsum(c, 0) - c
            start[k] = first
            pos = torch.arange(len(own)) - first[own] + self.off[k][idx][own]
            if k in PAIR_OF:
                a, b = PAIR_OF[k]
                l = self.loc[k][pos].long()
                out[k] = (v[pos], own, start[a][own] + l[:, 0], start[b][own] + l[:, 1])
            else:
                out[k] = (v[pos], own)
        return out, self.fe[idx]


def cat_batches(a, b):
    """Concatenate two batches; object and event indices of the second are shifted."""
    fa, ea = a
    fb, eb = b
    n, out = len(ea), {}
    for k in fa:
        t = [torch.cat([fa[k][0], fb[k][0]]), torch.cat([fa[k][1], fb[k][1] + n])]
        if k in PAIR_OF:
            for i, o in enumerate(PAIR_OF[k]):
                t.append(torch.cat([fa[k][2 + i], fb[k][2 + i] + len(fa[o][0])]))
        out[k] = tuple(t)
    return out, torch.cat([ea, eb])


@torch.no_grad()
def build(pre, x, bs=16384, keys=None):
    parts = []
    for i in range(0, len(x), bs):
        f, fe = pre(x[i:i + bs])
        d = {}
        rank = {k: (torch.cumsum((f[k][1] > 0).int(), 1) - 1) for k in ("l", "j")}   # local index of an occupied slot
        for k, (z, m) in f.items():
            if keys is not None and k not in keys:
                continue
            on = m > 0
            loc = None
            if k in PAIR_OF:
                e, a, b = on.nonzero(as_tuple=True)
                loc = torch.stack([rank[PAIR_OF[k][0]][e, a], rank[PAIR_OF[k][1]][e, b]], 1).to(torch.uint8)
            d[k] = (z[on], on.reshape(len(on), -1).sum(1), loc)
        parts.append([d, fe])
    return Store(parts)
