"""Class-conditional density of ln S2 given everything else, and the S1-side odds of the classes.

    ln S2 = m_c(ln N) + M(dt, x, y, light) + interactions + residual

  m_c        yield curve of class c (ER, NR): cubic B-spline in ln N, N = number of detected S1 photons;
  M          detector map shared by both classes: electron loss and light collection against drift time, radius and azimuth,
             the predicted top-array light collection, and a local map of Gaussian bumps in x-y (gas gain, dead PMTs);
  residual   mixture of two Gaussians per class; its width, the offset, relative width and weight of the second Gaussian vary
             smoothly with (ln N, dt) and are bounded, so that no Gaussian can collapse onto a few events.
All coefficients are fitted together by penalised maximum likelihood (Gaussian priors) with a damped Newton method and the exact
second derivatives, from a fixed start and to full convergence; no random numbers are used. The likelihood of a mixture has several
optima: distant starts can end in one with a slightly better penalised likelihood on the training events. On held-out events these
are not better (about two leaking events apart on the proxy), so the fixed start is kept."""
import numpy as np
import torch
from scipy.interpolate import BSpline

N_YIELD_KNOTS = 9
BUMP_SPACING = 7.0                      # distance between the bumps of the local map
# widths of the Gaussian priors of the coefficients
SIGMA = {"yield": 3.0, "dt": 0.3, "radius": 0.1, "interaction": 0.1, "azimuth": 0.05, "bump": 0.03, "light": 0.3,
         "width": 0.5, "shape": 0.5, "shape_slope": 0.2}
# shape functions: ln width of the first Gaussian (+1.5), offset, ln relative width and ln relative weight of the second
SHAPE_START = np.array([0.0, -0.8, 0.2, 0.0])
OFFSET_MAX, REL_WIDTH_MAX, WEIGHT_MAX = 3.0, 1.2, 4.0
HALF_LOG_2PI = 0.5 * np.log(2 * np.pi)


def bspline(x, knots):
    full = np.concatenate([[knots[0]] * 3, knots, [knots[-1]] * 3])
    return np.asarray(BSpline.design_matrix(np.clip(x, knots[0], knots[-1] - 1e-9), full, 3).todense())


def quantile_knots(v, n):
    knots = np.quantile(v, np.linspace(0, 1, n))
    knots[0] -= 0.05
    knots[-1] += 0.05
    return knots


def coordinates(U):
    """Scaled drift time, squared radius and ln N, clipped to the range of the training events."""
    z = np.clip((U["dt"] - 330.0) / 250.0, -1.2, 1.2)
    r2 = np.clip((U["x"] ** 2 + U["y"] ** 2) / 1500.0, 0, 1.2)
    v = np.clip((U["lN"] - 3.0) / 1.2, -2.5, 1.6)
    return z, r2, v


def bump_centres(h):
    """Hexagonal lattice covering the detector."""
    g = np.arange(-49, 50, h)
    c = np.array([(a + (0.5 * h if j % 2 else 0), b * 0.8660254) for j, b in enumerate(np.arange(-56, 57, h)) for a in g])
    return c[np.hypot(c[:, 0], c[:, 1]) < 40 + 0.6 * h]


def shape_parameters(q):
    """Bounded shape parameters from the linear predictors q [N, 4]."""
    bounded = lambda v, limit: limit * torch.tanh(v / limit)
    return q[:, 0] - 1.5, bounded(q[:, 1], OFFSET_MAX), bounded(q[:, 2], REL_WIDTH_MAX), bounded(q[:, 3], WEIGHT_MAX)


def residual_logpdf(r, q):
    """ln density of the residual r for linear predictors q."""
    log_width, offset, log_rel, log_weight = shape_parameters(q)
    u = r * torch.exp(-log_width)
    first = -0.5 * u * u
    second = log_weight - 0.5 * ((u - offset) * torch.exp(-log_rel)) ** 2 - log_rel
    softplus = torch.nn.functional.softplus                 # torch.logaddexp has no finite second derivative far from equality
    return first + softplus(second - first) - softplus(log_weight) - log_width - HALF_LOG_2PI


class Density:
    """Parameters: knots (yield curves), light_m / light_s (scaling), centre (of ln S2), shared, yield [2, .], shape [2, 4, 6]."""

    def __init__(self, par=None):
        self.p = par

    def design(self, U):
        """Design matrices of the shared terms, the class terms and the shape functions, with the prior widths of the first two."""
        z, r2, v = coordinates(U)
        x, y = U["x"], U["y"]
        rho, phi = np.hypot(x, y) / 40.0, np.arctan2(y, x)
        q = np.clip((U["light"] - self.p["light_m"]) / self.p["light_s"], -5, 5)
        C = bump_centres(BUMP_SPACING)
        dist2 = (x[:, None] - C[None, :, 0]) ** 2 + (y[:, None] - C[None, :, 1]) ** 2
        harmonics = [rho ** k * f(k * phi) * w for k in (1, 2, 3) for f in (np.cos, np.sin) for w in (np.ones_like(z), z)]
        shared = [
            (np.column_stack([z, z * z, z ** 3, z ** 4]), SIGMA["dt"]),
            (np.column_stack([r2, r2 ** 2, r2 ** 3, r2 * z, r2 ** 2 * z, r2 * z * z]), SIGMA["radius"]),
            (np.column_stack([v * z, v * z * z, v * r2, v * v * z]), SIGMA["interaction"]),
            (np.column_stack(harmonics), SIGMA["azimuth"]),
            (np.exp(-0.5 * dist2 / (0.75 * BUMP_SPACING) ** 2), SIGMA["bump"]),
            (np.column_stack([q, q * v, q * z]), SIGMA["light"])]
        by_class = [(bspline(U["lN"], self.p["knots"]), SIGMA["yield"]),
                    (np.column_stack([z, z * z, r2, v * z]), SIGMA["interaction"])]
        shape = np.column_stack([np.ones_like(v), v, v * v, z, v * z, z * z])
        join = lambda blocks: (np.hstack([b for b, _ in blocks]), np.concatenate([np.full(b.shape[1], s) for b, s in blocks]))
        return join(shared), join(by_class), shape

    def fit(self, U, t, c, tolerance=1e-9, max_iter=300):
        """U: conditions, t: ln S2, c: class (0 = ER, 1 = NR)."""
        self.p = {"knots": quantile_knots(U["lN"], N_YIELD_KNOTS), "centre": float(t.mean()),
                  "light_m": float(U["light"].mean()), "light_s": float(U["light"].std())}
        (S, s_shared), (D, s_class), H = self.design(U)
        ns, nd, nq, nh = S.shape[1], D.shape[1], len(SHAPE_START), H.shape[1]
        start = np.zeros((2, nq, nh))
        start[:, :, 0] = SHAPE_START
        s_shape = np.full((nq, nh), SIGMA["shape_slope"])
        s_shape[:, 0] = SIGMA["shape"]
        s_shape[0] = SIGMA["width"]
        prior_mean = torch.tensor(np.concatenate([np.zeros(ns + 2 * nd), start.ravel()]))
        precision = torch.tensor(np.concatenate([s_shared, s_class, s_class, s_shape.ravel(), s_shape.ravel()]) ** -2.0)
        parts = []                                         # per class: ln S2, mean design, shape design, places in theta
        for j in (0, 1):
            k = c == j
            mean_index = np.r_[0:ns, ns + j * nd:ns + (j + 1) * nd]
            shape_index = ns + 2 * nd + j * nq * nh + np.arange(nq * nh).reshape(nq, nh)
            parts.append([torch.tensor(a) for a in (t[k] - self.p["centre"], np.hstack([S[k], D[k]]), H[k], mean_index, shape_index)])

        def loss(theta):
            data = sum(residual_logpdf(tj - X @ theta[a], Z @ theta[b].T).sum() for tj, X, Z, a, b in parts)
            return float(-data + 0.5 * (precision * (theta - prior_mean) ** 2).sum())

        def derivatives(theta):
            """Gradient and exact Hessian: second derivatives with respect to the five predictors of an event, then chain rule."""
            g, h = precision * (theta - prior_mean), torch.diag(precision).clone()
            for tj, X, Z, a, b in parts:
                o = torch.cat([(X @ theta[a])[:, None], Z @ theta[b].T], 1).requires_grad_(True)
                f = -residual_logpdf(tj - o[:, 0], o[:, 1:]).sum()
                g1, = torch.autograd.grad(f, o, create_graph=True)
                g2 = [torch.autograd.grad(g1[:, k].sum(), o, retain_graph=True)[0] for k in range(nq + 1)]
                blocks = [(X, a)] + [(Z, b[k]) for k in range(nq)]
                for k, (A, i) in enumerate(blocks):
                    g[i] += A.T @ g1[:, k].detach()
                    for l, (B, m) in enumerate(blocks):
                        h[i[:, None], m[None]] += A.T @ (B * g2[k][:, l:l + 1])
            return g, h

        theta, value, damping = prior_mean.clone(), loss(prior_mean), 1e-2
        for n_iter in range(1, max_iter + 1):
            g, h = derivatives(theta)
            scale = torch.diagonal(h).abs().clamp(min=1.0)
            while True:
                if damping > 1e12 or not (torch.isfinite(g).all() and torch.isfinite(h).all()):
                    raise RuntimeError("density fit: no descent step found")
                L, not_positive = torch.linalg.cholesky_ex(h + torch.diag(damping * scale))
                if not int(not_positive):
                    step = -torch.cholesky_solve(g[:, None], L)[:, 0]
                    new = loss(theta + step)
                    if new <= value + 1e-10:
                        break
                damping = 4 * max(damping, 1e-8)
            decrement = -float(g @ step)
            theta, value, damping = theta + step, new, damping / 5 if damping > 1e-10 else 0.0
            if decrement < tolerance:
                break
        else:
            raise RuntimeError("density fit: not converged after %d steps" % max_iter)
        theta = theta.numpy()
        self.p.update(loss=value, n_iter=n_iter, decrement=decrement)
        self.p["shared"] = theta[:ns]
        self.p["yield"] = theta[ns:ns + 2 * nd].reshape(2, nd)
        self.p["shape"] = theta[ns + 2 * nd:].reshape(2, nq, nh)
        return self

    def _predictors(self, U):
        """For each class: conditional location of ln S2 and the shape predictors."""
        (S, _), (D, _), H = self.design(U)
        shared = self.p["centre"] + S @ self.p["shared"]
        return [(shared + D @ self.p["yield"][j], torch.tensor(H @ self.p["shape"][j].T)) for j in (0, 1)]

    def logpdf(self, U, t):
        """[ln p(ln S2 | conditions, ER), ln p(ln S2 | conditions, NR)] of every event."""
        return np.array([residual_logpdf(torch.tensor(t - location), q).numpy() for location, q in self._predictors(U)])

    def mean(self, U, c):
        """Conditional mean of ln S2 for the given class. Used in training only (fit of the S2 charge correction)."""
        out = []
        for location, q in self._predictors(U):
            log_width, offset, _, log_weight = shape_parameters(q)
            out.append(location + (torch.exp(log_width) * torch.sigmoid(log_weight) * offset).numpy())
        return np.where(c == 1, out[1], out[0])


class Prior:
    """ln p(N, x | NR) - ln p(N, x | ER): photon-number spectra of the two classes seen through the position-dependent light
    collection. Logistic regression with 16 terms. Inside an S1 bin it changes slowly; it does not move the bin thresholds."""

    def __init__(self, par=None):
        self.p = par

    def design(self, U):
        z, r2, v = coordinates(U)
        return np.column_stack([bspline(U["lN"], self.p["knots"]), z, r2, z * v, r2 * v, z * z, z * r2])

    def fit(self, U, c, ridge=1.0 / 30):
        self.p = {"knots": quantile_knots(U["lN"], 8)}
        X = self.design(U)
        b = np.zeros(X.shape[1])
        for _ in range(60):
            p = 1 / (1 + np.exp(-X @ b))
            step = np.linalg.solve(X.T @ (X * (p * (1 - p))[:, None]) + ridge * np.eye(len(b)), X.T @ (c - p) - ridge * b)
            b += step
            if np.abs(step).max() < 1e-10:
                break
        self.p["coef"] = b
        return self

    def __call__(self, U):
        return self.design(U) @ self.p["coef"]
