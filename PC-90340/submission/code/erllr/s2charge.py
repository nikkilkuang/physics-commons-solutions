"""Correction of the S2 area to a cleaner measure of the extracted charge.

Part of the area of an S2 does not come from the drifted electrons: after-pulses and stray (photo-ionisation) electrons add a late
tail, 2-7 us after the pulse, and light spread over the whole top array. Both fluctuate from event to event and add noise to
ln S2. Observables, all from the same event:
  late shares     share of the summed S2 waveform in five time bins later than its median by more than two expected widths
                  (the width against drift time is fitted to the training waveforms);
  diffuse share   maximum-likelihood fraction of the top pattern that follows the array-wide average pattern instead of the
                  pattern expected at the event position.
Coefficients: linear regression, on training events, of the ln S2 expected from the S1 side (photon number, drift time, position
and class) on these observables at fixed measured ln S2, drift time and position. The resulting correction is one linear function
for all events. The class is used in the regression only and is never an input of the correction."""
import numpy as np
from scipy.interpolate import BSpline

EDGES = np.array([2.0, 2.5, 3.0, 4.0, 6.0, 60.0])       # time bins after the median, in expected widths
DT = 0.01                                               # length of a waveform sample in us


def waveform_quantiles(w, off):
    """Times (us) at which every waveform reaches 16, 50 and 84 % of its area."""
    out = np.zeros((len(off) - 1, 3))
    for i in range(len(out)):
        c = np.cumsum(w[off[i]:off[i + 1]])
        if len(c) and c[-1] > 0:
            out[i] = np.interp(np.array([0.16, 0.5, 0.84]) * c[-1], np.maximum.accumulate(c), np.arange(1, len(c) + 1)) * DT
    return out


def late_shares(w, off, t_median, width):
    out = np.zeros((len(off) - 1, len(EDGES) - 1))
    for i in range(len(out)):
        c = np.concatenate([[0.0], np.cumsum(w[off[i]:off[i + 1]])])
        if c[-1] > 0:
            out[i] = np.diff(np.interp((t_median[i] + EDGES * width[i]) / DT, np.arange(len(c)), c)) / c[-1]
    return out


def fit_width(quantiles, dt):
    """Half of the 16-84 % range against drift time: sqrt(a + b dt), fitted to training events with outlier rejection."""
    half = (quantiles[:, 2] - quantiles[:, 0]) / 2
    k = (dt > 60) & (dt < 620) & (half > 0.2) & (half < 4)
    A, v = np.column_stack([np.ones(k.sum()), dt[k]]), half[k] ** 2
    for _ in range(5):
        c, *_ = np.linalg.lstsq(A, v, rcond=None)
        r = v - A @ c
        m = np.abs(r - np.median(r)) < 3 * np.std(r)
        A, v = A[m], v[m]
    return c


def expected_width(c, dt):
    return np.sqrt(np.maximum(c[0] + c[1] * np.clip(dt, 0, 700), 0.05))


def diffuse_pattern(top):
    """Top pattern averaged over positions uniform in the detector."""
    g = np.arange(-47, 47.1, 1.5)
    grid = np.array([(a, b) for a in g for b in g if a * a + b * b < 47.0 ** 2])
    e = np.exp(top.log_light(grid))
    return e.sum(0) / e.sum()


def diffuse_share(h, p, d, n_iter=12):
    """Maximum-likelihood a in (1 - a) p + a d for every event: Newton steps on the multinomial likelihood of the pattern h."""
    n = np.maximum(h.sum(1), 1e-9)
    q = d[None] / p - 1.0
    a = np.zeros(len(h))
    for _ in range(n_iter):
        m = np.maximum(1 + a[:, None] * q, 0.05)
        u = q / m
        a = np.clip(a + (h * u).sum(1) / np.maximum((h * u * u).sum(1), 1e-9 * n), -0.05, 0.6)
    return a


def observables(ev, top, xy, par):
    """[five late shares, diffuse share] of every event."""
    dt = ev["ppeakS2"][:, 0] - ev["ppeakS1"][:, 0]
    w, off = ev["s2_hits"], ev["s2_hits_off"]
    late = late_shares(w, off, waveform_quantiles(w, off)[:, 1], expected_width(par["width"], dt))
    h = ev["hits_top"][:, top.live]
    share = np.zeros(len(h))
    for i in range(0, len(h), 4000):
        s = slice(i, i + 4000)
        p = np.exp(top.log_light(xy[s]))
        p /= p.sum(1, keepdims=True)
        share[s] = diffuse_share(h[s], p, par["diffuse"])
    return np.column_stack([late, share])


def _spline_columns(v, n):
    knots = np.quantile(v, np.linspace(0, 1, n)) + np.r_[-0.01 * np.ptp(v), np.zeros(n - 2), 0.01 * np.ptp(v)]
    full = np.concatenate([[knots[0]] * 3, knots, [knots[-1]] * 3])
    return np.asarray(BSpline.design_matrix(np.clip(v, knots[0], knots[-1] - 1e-9), full, 3).todense())[:, 1:]


def fit_coefficients(O, t, mu, U, ridge=5.0):
    """O: observables, t: measured ln S2, mu: ln S2 expected from the S1 side, U: drift time, position, light collection.
    The dependence of O and mu on (t, dt, x, y) is projected out before the regression. Returns the limits, means and
    coefficients of the correction (and their significance)."""
    lo, hi = np.percentile(O, [0.2, 99.8], axis=0)
    X = np.clip(O, lo, hi)
    dt, r2 = U["dt"], U["x"] ** 2 + U["y"] ** 2
    phi, rho = np.arctan2(U["y"], U["x"]), np.sqrt(r2) / 40
    z = lambda v: (v - v.mean()) / v.std()
    cross = [z(t) * z(dt), z(t) * z(r2), z(dt) * z(r2), z(t) ** 2 * z(dt), z(t) * z(dt) ** 2]
    harmonics = [rho ** n * f(n * phi) for n in (1, 2, 3) for f in (np.sin, np.cos)]
    B = np.hstack([np.ones((len(t), 1)), _spline_columns(t, 8), _spline_columns(dt, 8), _spline_columns(r2, 5),
                   _spline_columns(U["light"], 5), np.column_stack(cross + harmonics)])
    Q, _ = np.linalg.qr(B)
    residual = lambda v: v - Q @ (Q.T @ v)
    XR, r = residual(X), residual(mu)
    scale = XR.std(0)
    A = XR / scale
    M = A.T @ A + ridge * np.eye(A.shape[1])
    b = np.linalg.solve(M, A.T @ r) / scale
    slope = np.polyfit(t, mu, 1)[0]                                   # change of the expectation per unit of measured ln S2
    error = np.sqrt(np.diag(np.linalg.inv(M)) * r.var()) / scale
    return {"lo": lo, "hi": hi, "mean": X.mean(0), "coef": b / slope, "z": b / error,
            "r2": float(1 - ((r - XR @ b) ** 2).sum() / (r @ r))}


def correction(O, c):
    """Term to be added to the measured ln S2."""
    return (np.clip(O, c["lo"], c["hi"]) - c["mean"]) @ c["coef"]
