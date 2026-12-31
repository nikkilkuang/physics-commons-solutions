"""Data access, the fixed background-only split and object cleaning for the L1 anomaly score.

Only /data/public/train_background.npy (float32 [N,57] = (pT, eta, phi) x 19 slots: MET, 4 e, 4 mu, 10 jets) is read.
"""
import hashlib
import math

import numpy as np
import torch

PT_MIN = (4.0, 5.0, 15.0)      # object thresholds of the data set: electron, muon, jet
ETA_MAX = (3.0, 2.1, 4.0)
LEPTON_FILTER = 23.0           # every event of the data set has an electron or muon above this pT
SLOT_KIND = torch.tensor([1] * 4 + [2] * 4 + [3] * 10)   # kinds of the 18 visible slots: 1 = e, 2 = mu, 3 = jet
KIND_SLOTS = (4, 4, 10)


def split_hash(x57):
    """int(key[8:16], 16) % 100 with key = sha256(57 float32 values): digits not used by the task's official split."""
    x = np.ascontiguousarray(np.asarray(x57, dtype=np.float32))
    mv = memoryview(x).cast("B")
    w = x.shape[1] * 4
    sha = hashlib.sha256
    out = np.empty(len(x), np.int8)
    for i in range(len(x)):
        out[i] = int(sha(mv[i * w:(i + 1) * w]).hexdigest()[8:16], 16) % 100
    return out


def parts(h):
    """Held-out (HO), validation (VA) and fit (FIT) masks, see plan.md section 2."""
    return h < 30, (h >= 30) & (h < 35), h >= 35


def wrap(dphi):
    return dphi - 2 * math.pi * torch.round(dphi / (2 * math.pi))


def lepton_jet_mask(pt, eta, phi):
    """True for jets that are only a lepton seen as a jet: dR < 0.1 and pT_jet < 1.2 x (sum of lepton pT within 0.1).

    pt, eta, phi: [B, 18] visible slots (4 e, 4 mu, 10 jets). Returns bool [B, 10].
    """
    de = eta[:, :8, None] - eta[:, None, 8:]
    dp = wrap(phi[:, :8, None] - phi[:, None, 8:])
    near = ((de * de + dp * dp) < 0.01) & (pt[:, :8, None] > 0)
    lsum = (pt[:, :8, None] * near).sum(1)
    return (pt[:, 8:] > 0) & (pt[:, 8:] < 1.2 * lsum)


def clean(x):
    """x: float32 [B,57]. Removes lepton-jets and re-packs the jets (pT-ordered). Used to build the object pools."""
    pt, eta, phi = x[:, 0::3], x[:, 1::3], x[:, 2::3]
    m = lepton_jet_mask(pt[:, 1:], eta[:, 1:], phi[:, 1:])
    kind = SLOT_KIND.expand(len(x), 18).clone()
    kind[pt[:, 1:] <= 0] = 0
    kind[:, 8:][m] = 0
    return pack(x[:, 0], x[:, 2], pt[:, 1:], eta[:, 1:], phi[:, 1:], kind)


def pack(met, metphi, pt, eta, phi, kind):
    """Object list [B,M] with kinds (0 = empty) -> the data set's 57-value format (pT-ordered, zero-padded, capped)."""
    b = len(met)
    out = torch.zeros(b, 57)
    out[:, 0] = met
    out[:, 2] = metphi
    s = 1
    for k, n in enumerate(KIND_SLOTS):
        p = torch.where(kind == k + 1, pt, torch.zeros(()))
        m = min(n, p.shape[1])
        v, i = torch.topk(p, m, dim=1)
        on = v > 0
        out[:, 3 * s:3 * (s + m):3] = v
        out[:, 3 * s + 1:3 * (s + m):3] = torch.gather(eta, 1, i) * on
        out[:, 3 * s + 2:3 * (s + m):3] = torch.gather(phi, 1, i) * on
        s += n
    return out
