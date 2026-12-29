"""x-y position from the S2 top-array hit pattern, with a light-response model calibrated on the training patterns themselves.

The release gives no PMT coordinates. The channel index of the 127 top PMTs runs around concentric rings of 36, 30, 24, 18, 12, 6
and 1 PMTs (visible in the patterns), so the geometry is described by the ring radii. The expected share of PMT j for an event
at position r is

    p_j(r) = g_j exp(F(|r - c_j|)) / sum_i g_i exp(F(|r - c_i|)),

with one radial function F (cubic B-spline), one relative gain g_j per PMT and the PMT centres c_j. Radii, gains and F are fitted
together with the event positions, without labels. The length unit is conventional: the second ring has radius 41.
ln sum_j g_j exp(F) is the predicted top-array light collection at a position. It contains the shadow of the dead PMTs and is
used as a term of the S2 detector map (density.py)."""
import numpy as np
import torch
from scipy.interpolate import BSpline

RINGS = ((0, 36), (36, 66), (66, 90), (90, 108), (108, 120), (120, 126), (126, 127))     # channel ranges of the rings
KNOTS = np.array([0, 3, 6, 9, 12, 16, 20, 26, 34, 44, 56, 72, 92.0])                     # knots of F
FULL_KNOTS = np.concatenate([[KNOTS[0]] * 3, KNOTS, [KNOTS[-1]] * 3])
N_COEF = len(KNOTS) + 2
R_START = np.array([45.5, 41.0, 32.5, 24.4, 16.3, 8.15, 0.0])                            # start values of the ring radii
MAX_RADIUS = 46.0


def ring_and_angle():
    ring, angle = np.zeros(127, int), np.zeros(127)
    for k, (a, b) in enumerate(RINGS):
        ring[a:b] = k
        angle[a:b] = 2 * np.pi * np.arange(b - a) / (b - a)
    return ring, angle


def piecewise_polynomial(coef):
    """Spline F as polynomial coefficients [interval, power]."""
    out = np.zeros((len(KNOTS) - 1, 4))
    spline = BSpline(FULL_KNOTS, coef, 3)
    factorial = [1, 1, 2, 6]
    for m in range(4):
        out[:, m] = spline.derivative(m)(KNOTS[:-1]) / factorial[m] if m else spline(KNOTS[:-1])
    return out


class TopLRF:
    """The fitted response. Parameters: live [127] flags, R [7] ring radii, lg [127] log gains, F [15] spline coefficients."""

    def __init__(self, par):
        self.live = par["live"].astype(bool)
        ring, angle = ring_and_angle()
        radius = par["R"][ring]
        self.centre = np.column_stack([radius * np.cos(angle), radius * np.sin(angle)])[self.live]
        self.log_gain = par["lg"][self.live]
        self.poly = piecewise_polynomial(par["F"])

    def log_light(self, xy, gradient=False):
        """ln g_j + F(d_j) for all live PMTs; optionally the derivatives with respect to x and y."""
        dx = xy[:, None, 0] - self.centre[None, :, 0]
        dy = xy[:, None, 1] - self.centre[None, :, 1]
        dist = np.sqrt(dx * dx + dy * dy + 1e-12)
        d = np.minimum(dist, KNOTS[-1] - 1e-9)
        i = np.searchsorted(KNOTS, d, side="right") - 1
        u = d - KNOTS[i]
        c = self.poly[i]
        value = c[..., 0] + u * (c[..., 1] + u * (c[..., 2] + u * c[..., 3])) + self.log_gain
        if not gradient:
            return value
        slope = (c[..., 1] + u * (2 * c[..., 2] + 3 * u * c[..., 3])) / dist
        return value, slope * dx, slope * dy

    def positions(self, hits, start=None, n_newton=25, chunk=2000):
        """Maximum-likelihood position of every event on its own: best point of a coarse grid, then damped Fisher scoring.
        Chunks only limit the memory; no quantity is shared between events."""
        h = hits[:, self.live]
        total = h.sum(1)
        out = np.zeros((len(h), 2))
        if start is None:
            g = np.arange(-44, 44.1, 2.0)
            grid = np.array([(a, b) for a in g for b in g if a * a + b * b < 44.5 ** 2])
            log_p = self.log_light(grid)
            log_p = log_p - np.log(np.exp(log_p).sum(1, keepdims=True))
        for a in range(0, len(h), chunk):
            s = slice(a, a + chunk)
            share = h[s] / np.maximum(total[s], 1e-9)[:, None]
            xy = grid[np.argmax(share @ log_p.T, 1)].copy() if start is None else start[s].copy()
            damp = np.full(len(xy), 1e-3)
            lam, gx, gy = self.log_light(xy, True)
            norm = np.log(np.exp(lam).sum(1))
            like = (share * lam).sum(1) - norm
            for _ in range(n_newton):
                p = np.exp(lam - norm[:, None])
                resid = share - p
                ex, ey = (p * gx).sum(1), (p * gy).sum(1)
                bx, by = (resid * gx).sum(1), (resid * gy).sum(1)                       # score vector
                ixx = (p * gx * gx).sum(1) - ex * ex                                    # Fisher information
                iyy = (p * gy * gy).sum(1) - ey * ey
                ixy = (p * gx * gy).sum(1) - ex * ey
                ax, ay = ixx * (1 + damp) + 1e-9, iyy * (1 + damp) + 1e-9
                det = ax * ay - ixy * ixy
                step = np.column_stack([(ay * bx - ixy * by) / det, (ax * by - ixy * bx) / det])
                step *= np.minimum(1, 4.0 / np.maximum(np.hypot(step[:, 0], step[:, 1]), 1e-9))[:, None]
                new = xy + step
                new *= np.minimum(1, MAX_RADIUS / np.maximum(np.hypot(new[:, 0], new[:, 1]), 1e-9))[:, None]
                lam2, gx2, gy2 = self.log_light(new, True)
                norm2 = np.log(np.exp(lam2).sum(1))
                like2 = (share * lam2).sum(1) - norm2
                ok = like2 >= like
                xy[ok], lam[ok], gx[ok], gy[ok], norm[ok], like[ok] = new[ok], lam2[ok], gx2[ok], gy2[ok], norm2[ok], like2[ok]
                damp = np.where(ok, damp * 0.2, np.minimum(damp * 10, 1e6))
            out[s] = xy
        out[total <= 0] = 0.0
        return out

    def light(self, xy):
        """ln of the predicted top-array light collection at xy."""
        return np.concatenate([np.log(np.exp(self.log_light(xy[a:a + 4000])).sum(1)) for a in range(0, len(xy), 4000)])


def fit(hits, rng, n_fit=8000, rounds=12, verbose=False):
    """Calibration on a random subset of the training patterns: alternate positions given the response and response given the
    positions (L-BFGS on the multinomial likelihood)."""
    live = hits.sum(0) > 0
    good = np.flatnonzero(hits.sum(1) > 300)
    subset = np.sort(rng.choice(good, min(n_fit, len(good)), replace=False))
    h = hits[subset]
    ring, angle = ring_and_angle()
    greville = np.array([FULL_KNOTS[i + 1:i + 4].mean() for i in range(N_COEF)])
    par = {"live": live, "R": R_START.copy(), "lg": np.zeros(127), "F": 0.7 - 1.25 * np.log1p((greville / 8.0) ** 2) * 1.2}
    basis = torch.tensor(np.stack([piecewise_polynomial(row) for row in np.eye(N_COEF)], -1))     # [interval, power, coef]
    share = torch.tensor(h[:, live] / h[:, live].sum(1, keepdims=True))
    ring_t, angle_t, knots_t = torch.tensor(ring[live]), torch.tensor(angle[live]), torch.tensor(KNOTS)
    zero = torch.zeros((), dtype=torch.float64)
    xy = None
    for r in range(rounds):
        xy = TopLRF(par).positions(h, start=xy, n_newton=25 if r == 0 else 6)
        pos = torch.tensor(xy)
        d_radius = torch.zeros(5, dtype=torch.float64, requires_grad=True)        # rings 0, 2, 3, 4, 5; ring 1 fixes the unit
        log_gain = torch.tensor(par["lg"][live]).requires_grad_(True)
        coef = torch.tensor(par["F"]).requires_grad_(True)
        radius0 = torch.tensor(par["R"])
        opt = torch.optim.LBFGS([d_radius, log_gain, coef], max_iter=30 if r < rounds - 1 else 80, history_size=20,
                                line_search_fn="strong_wolfe", tolerance_change=1e-10)

        def closure():
            opt.zero_grad()
            radius = radius0 + torch.stack([d_radius[0], zero, d_radius[1], d_radius[2], d_radius[3], d_radius[4], zero])
            centre = torch.stack([radius[ring_t] * torch.cos(angle_t), radius[ring_t] * torch.sin(angle_t)], 1)
            d = torch.sqrt(((pos[:, None] - centre[None]) ** 2).sum(-1) + 1e-12).clamp(max=float(KNOTS[-1]) - 1e-6)
            i = (torch.searchsorted(knots_t, d.detach().contiguous(), right=True) - 1).clamp(0, len(KNOTS) - 2)
            u = d - knots_t[i]
            c = (basis @ coef)[i]
            lam = c[..., 0] + u * (c[..., 1] + u * (c[..., 2] + u * c[..., 3])) + log_gain
            roughness = ((coef[2:] - 2 * coef[1:-1] + coef[:-2]) ** 2).sum()
            loss = (-(share * torch.log_softmax(lam, 1)).sum(1).mean() + 1e-3 * (log_gain ** 2).mean() + 1e-5 * roughness
                    + 1e-5 * (d_radius ** 2).sum())
            loss.backward()
            return loss

        opt.step(closure)
        loss = float(closure().detach())
        d_ = d_radius.detach().numpy()
        g = log_gain.detach().numpy()
        par["R"] = par["R"] + np.array([d_[0], 0, d_[1], d_[2], d_[3], d_[4], 0])
        par["lg"] = np.zeros(127)
        par["lg"][live] = g - g.mean()
        par["F"] = coef.detach().numpy() + g.mean()
        if verbose:
            print("  top-array response, round", r, "loss %.6f" % loss, "ring radii", par["R"].round(2), flush=True)
    return {"live": live.astype(np.int8), "R": par["R"], "lg": par["lg"], "F": par["F"]}
