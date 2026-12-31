"""Constants of the balance fit in network.py, from the training signal by maximum likelihood. Nothing is taken from elsewhere.

For the right pairing of the candidate jets both masses are the mass of the Higgs boson within the resolution, and all jets balance within the resolution and the soft momentum that is not in the listed jets. Events that are not measured well (neutrinos, lost or wrong jets) are described by a second, wide component without resolution model. The likelihood of an event is that of its unbalanced momentum times that of the masses for given unbalanced momentum, summed over the three pairings.
The fit has nine parameters. The first five are the constants that are used later: mass, soft, constant, noise, extra (see `balance` in network.py)."""
import math
import torch
from network import balance, log_mass, mass_covariance, tables, vectors

START = [math.log(v) for v in (125., 20., .01, 50., .001)] + [-1., 0., math.log(.3), math.log(40.)]       # rough values. From nearby starting points the fit ends in the same maximum; a start far away can end in a worse one


def log_likelihood(t, x):
    constants = torch.exp(t[:5])
    share, shift, width, wide = torch.sigmoid(t[5]), t[6], torch.exp(t[7]), torch.exp(t[8])                # wide component: share of the events, masses, unbalanced momentum
    *_, chi2, fit = balance(x, constants)
    v, cv = mass_covariance(fit, constants)
    P, det, d = fit[0], fit[5], fit[6]
    i, j = tables(x.device)[:2]
    p = vectors(x)
    u = log_mass(p[..., i, :] + p[..., j, :]) + .5 * (d[..., i] + d[..., j]) - t[0]                        # logarithm of the masses after the fit, linear in the corrections
    a, b, va, vb = u[..., 0::2], u[..., 1::2], v[..., 0::2], v[..., 1::2]
    dt = va * vb - cv ** 2
    good = torch.logsumexp(-.5 * ((a ** 2 * vb + b ** 2 * va - 2 * a * b * cv) / dt + torch.log(dt)), -1) - .5 * (chi2 + torch.log(det))
    bad = torch.logsumexp(-.5 * ((a - shift) ** 2 + (b - shift) ** 2) / width ** 2, -1) - 2 * torch.log(width) - .5 * (P.sum(-1) ** 2).sum(-1) / wide ** 2 - 2 * torch.log(wide)
    return torch.logaddexp(torch.log1p(-share) + good, torch.log(share) + bad)


def calibrate(x, weight):
    """x: jets of the training signal events (N, 10, 4), weight: their smooth (positive) weights. Returns the five constants."""
    x, w = x.double(), weight.double() / weight.double().sum()
    t = torch.tensor(START, dtype=torch.float64, device=x.device, requires_grad=True)
    fit = torch.optim.LBFGS([t], max_iter=300, history_size=20, line_search_fn='strong_wolfe', tolerance_grad=1e-7, tolerance_change=1e-12)

    def loss():
        fit.zero_grad()
        value = -(w * log_likelihood(t, x)).sum()
        value.backward()
        return value

    fit.step(loss)
    if not (torch.isfinite(t).all() and t.grad.abs().max() < 1e-3): raise RuntimeError('the fit of the constants did not converge')
    return torch.exp(t[:5]).tolist()
