"""Smooth weights of the training signal events.
The weights of the simulated signal are noisy (8% are negative; events of 2018 count double, because half of that sample is missing). For the training only the mean weight of an event with given jets matters. Small boosted trees estimate it from the training signal events, cross-fitted: the trees that give the weight of an event have not seen it."""
import numpy as np
import lightgbm as lgb

PAIRINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


def observables(jets, njet):
    """Per pairing (sorted by the distance of the two masses from 125 and 120 GeV): masses, transverse momenta and opening angles; then jet momenta, |eta|, four-jet system, other jets, jet masses."""
    x = jets.astype(np.float64)
    pt, eta, phi, m = [x[..., i] for i in range(4)]
    v = np.stack([np.sqrt((pt * np.cosh(eta)) ** 2 + m ** 2), pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)], -1)
    mass = lambda q: np.sqrt(np.maximum(q[:, 0] ** 2 - (q[:, 1:] ** 2).sum(1), 0))
    transverse = lambda q: np.hypot(q[:, 1], q[:, 2])
    angle = lambda i, j: np.hypot(eta[:, i] - eta[:, j], np.angle(np.exp(1j * (phi[:, i] - phi[:, j]))))
    r = []
    for (a, b), (c, d) in PAIRINGS:
        p, q = v[:, a] + v[:, b], v[:, c] + v[:, d]
        f = np.stack([mass(p), mass(q), transverse(p), transverse(q), angle(a, b), angle(c, d)], 1)
        swap = f[:, 2] < f[:, 3]
        f[swap] = f[swap][:, [1, 0, 3, 2, 5, 4]]
        r.append(np.c_[np.hypot(f[:, 0] - 125, f[:, 1] - 120), f])          # only to sort the pairings: rough masses in GeV of the harder and the softer Higgs candidate, set by hand
    r = np.stack(r, 1)
    r = np.take_along_axis(r, np.argsort(r[:, :, 0], 1, kind='stable')[:, :, None], 1).reshape(len(x), -1)
    t = v[:, :4].sum(1)
    return np.c_[r, -np.sort(-pt[:, :4], 1), np.sort(abs(eta[:, :4]), 1), mass(t), transverse(t), np.ptp(eta[:, :4], 1), pt.sum(1), njet, x[:, 4:, 0], (pt > 0).sum(1), m[:, :4] / np.maximum(pt[:, :4], 1)].astype(np.float32)


def smooth(jets, njet, weight, part, seed):
    """Expected weight (relative to the mean) of each signal event given its jets."""
    F, w, out = observables(jets, njet), weight / weight.mean(), np.zeros(len(weight))
    settings = dict(objective='l2', learning_rate=.03, num_leaves=8, min_data_in_leaf=500, verbose=-1, num_threads=4, seed=seed % 2 ** 31, deterministic=True, force_col_wise=True)
    for k in np.unique(part):
        i = part == k
        out[i] = lgb.train(settings, lgb.Dataset(F[~i], w[~i]), 100).predict(F[i])
    return out.clip(.3, 3.)
