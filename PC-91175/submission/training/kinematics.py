"""Four-vectors and the selection of the signal region. Jets x (..., 10, 4): pT, eta, phi, m. The first four are the Higgs decay candidates."""
import math
import torch

PAIRINGS = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))


def wrap(a): return torch.remainder(a + math.pi, 2 * math.pi) - math.pi


def vectors(pt, eta, phi, m):
    px, py, pz = pt * torch.cos(phi), pt * torch.sin(phi), pt * torch.sinh(eta)
    return torch.stack([torch.sqrt(px * px + py * py + pz * pz + m * m), px, py, pz], -1)


def mass(p): return torch.sqrt((p[..., 0] ** 2 - (p[..., 1:] ** 2).sum(-1)).clamp(min=1e-4))


def in_region(x):
    """Signal region as in prepare.py of the task (arXiv:2403.20241, equations 2 and 3). For each pairing of the four candidate jets: number of fulfilled conditions on the opening angles, and position of the two masses. An event is inside if a pairing with the highest number of fulfilled conditions has its masses near ZZ, ZH or HH.
    Mixed events outside are rejected, because the selection would not have kept them. Of the real training events 95% are inside by this calculation; the others are used in the training like all events, but no mixed events stand for them."""
    pt, eta, phi, m = x[..., :4, :].unbind(-1)
    v = vectors(pt, eta, phi, m)
    m4 = mass(v.sum(-2))
    angle = lambda i, j: torch.hypot(eta[..., i] - eta[..., j], wrap(phi[..., i] - phi[..., j]))
    fulfilled, inside = [], []
    for a, b, c, d in PAIRINGS:
        A, B = v[..., a, :] + v[..., b, :], v[..., c, :] + v[..., d, :]
        first = (A[..., 1:3] ** 2).sum(-1) >= (B[..., 1:3] ** 2).sum(-1)     # the pair with the larger transverse momentum is the leading one
        ma, mb, ra, rb = mass(A), mass(B), angle(a, b), angle(c, d)
        m1, m2 = torch.where(first, ma, mb), torch.where(first, mb, ma)
        r1, r2 = torch.where(first, ra, rb), torch.where(first, rb, ra)
        one = (r1 > 360 / m4 - .5) & (r1 < (650 / m4 + .5).clamp(min=1.5))
        two = (r2 > 235 / m4) & (r2 < (650 / m4 + .7).clamp(min=1.5))
        fulfilled.append(one.int() + two.int())
        distance = lambda p, q: torch.sqrt(((m1 - 1.02 * p) / (.1 * m1)) ** 2 + ((m2 - .98 * q) / (.1 * m2)) ** 2)
        inside.append((distance(91, 91) < 2.6) | (distance(91, 125) < 1.9) | (distance(125, 91) < 1.9) | (distance(125, 125) < 1.9))
    fulfilled, inside = torch.stack(fulfilled, -1), torch.stack(inside, -1)
    return (inside & (fulfilled == fulfilled.max(-1, keepdim=True)[0])).any(-1)
