"""Representation of the fitted coefficient in the task's table format.

The correction  dk = c(eta, pt, relPtErr, dxyErr) * reach(|d|, dxyErr) * sign(d),  d = dxybs,  depends on five quantities; a table has at most four
binning features. It is written as a sum of three tables that are applied one after the other (after the Rochester table), each binned in three of
the four quantities and in dxybs:

  N (pt, relPtErr, dxyErr),   A2 (eta, pt, relPtErr),   and last   A (eta, pt, relPtErr) with other edges than A2.

The eta edges are the same on both sides of the detector, the contents of the bins are not.

Reach (`SumOfTables.reach`): |d| itself up to `cap_pull` expected widths s_d of dxybs, then constant, and from `fade_pull[0]` to `fade_pull[1]` widths
falling to zero. In the data the pairs with a muon at 5 to 10 widths ask for a constant of 5 to 6 widths (explained by hits that are wrong by more than
their error). Further out hardly any Z peak is left (background 95 % or more) and the data can hardly decide; the fall to zero is a choice made on
physical grounds: such muons do not come from the beam line, their d is not a measurement of the track error. The tables, with their finite bins,
follow the fall only roughly: beyond 18 widths they still apply 0.1 to 0.2 relPtErr on average.

In every table, with its own |d| edges d_1 < ... < d_n (d_n <= cap_cm):

  |d| < d_1:                 k -> k + C d
  d_1 <= |d| < d_n:          k -> k + C d + sign(d) [ b + sum_x p_x x ]       (x: the slope features of the table)
  |d| >= d_n:                k -> k +       sign(d) [ b + sum_x p_x x ]       (bounded for any d)

So the tables hold constants b, and slopes p_x in pt, relPtErr, dxyErr and |eta|, in the outer |d| bins. They are needed because the product c * reach is not
linear inside a bin. Every table is exactly odd in d by construction: the bins of +d and -d have the same C and opposite b, p (`oddness` checks
this on the written tables), and the bin around d = 0 has neither. For muons of a given true momentum both signs of d are almost equally frequent (the mean of
charge * d is 0.5 to 4.5 % of its width, see bsc/model.py), so a term that changes its sign with d shifts their average momentum by no more than a few
1e-4. (At a given measured pt the average correction need not be zero: where more muons were measured too high than too low, their own d shows it.)

All coefficients are free in every bin and come from one weighted least-squares fit of the sum of the tables to the smooth function above. The masses
enter only through that function, through the selection of the Z pairs and through the weights: the weight of a muon is the information that it carries on
the position of the Z peak, with the resolution and background model fitted in bsc/model.py. Badly measured muons, and muons with a |d| of many standard
deviations, get large corrections, but hardly influence the width of the peak, and must not attract the bins (`weight`).

Order: a table bins (and takes slopes) in the pt that the tables before it have already changed. N and A2 therefore come first and are
kept small by a ridge penalty (they carry only what A cannot: the dxyErr dependence and corrections to the bins of A), and the fit is repeated
with the pt that each table really gets. Because of this chain the complete correction has a small part that is even in d (rms 3e-4 of k).

A curvature may never change its sign (the checker would refuse the whole table), for any input: hence the limit on the target, no slopes
in open last bins, the bound on the last pt bin of every table, and the exhaustive checks `make_safe` and `check_document`.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import cg

from . import density

KEYS = ("abseta", "pt", "relPtErr", "dxyErr")
NAME = {"abseta": "eta", "pt": "pt", "relPtErr": "relPtErr", "dxyErr": "dxyErr"}
UNIT = {"abseta": (1.2, 0.1), "pt": (45.0, 10.0), "relPtErr": (0.015, 0.003), "dxyErr": (17e-4, 3e-4)}      # (centre, unit) of the slope features
D_UNIT = 30e-4                                                                                                # unit of |d| in the fit (cm)
M_HALF = 0.5 * 91.19                                                                                          # d m / d ln(k) of one muon, at the Z peak (GeV)
RESOLUTION, PARTNER, WIDTH = 1.1, 0.0165, 1.8                                                                  # typical: sigma(k)/k over relPtErr; the same for the other muon of a pair (a constant); width of the Z peak (GeV)
STEP = 1.06                                                                                                    # margin: the response test moves pt by 5 %


class Layer:
    """One table: cells in three quantities times bins of |d|. Parameters par[cell, |d| bin] = (C, b, slopes...). "abseta" stands for bins
    in |eta|, separately for the two signs of eta (x["side"]); its slope acts on |eta|."""

    def __init__(self, spec):
        self.features, self.slopes = tuple(spec["features"]), tuple(spec["slopes"])
        self.edges = {f: np.array(spec["edges"][f], float) for f in self.features}
        self.shape = [(len(self.edges[f]) - 1) * (2 if f == "abseta" else 1) for f in self.features]
        self.n, self.p = int(np.prod(self.shape)), 2 + len(self.slopes)
        self.de = np.r_[0.0, np.array(spec["dxybs_edges_um"], float) * 1e-4]
        self.nd = len(self.de)                                                                                 # |d| bins, the last one open

    def cell(self, x):
        i = 0
        for f in self.features:
            e = self.edges[f]
            j, n = np.clip(np.searchsorted(e, x[f], side="right") - 1, 0, len(e) - 2), len(e) - 1
            i = i * n + j if f != "abseta" else i * 2 * n + np.where(x["side"] < 0, n - 1 - j, n + j)
        return i

    def dbin(self, ad):
        return np.clip(np.searchsorted(self.de, ad, side="right") - 1, 0, self.nd - 1)

    def slope_on(self, get, last):
        """where the slopes act: not in the open last pt and relPtErr bins, and not in the open last bin of the slope feature itself"""
        g = True
        for f in ("relPtErr", "pt"):
            if f in self.edges:
                g = g & (get(f) < last(f))
        return [g & (get(f) < last(f)) if (f in self.edges and f != "abseta") else g for f in self.slopes]

    def columns(self, x, ad):
        """bin index (cell, |d| bin) and the regressors (|d|, 1, slopes) of every muon"""
        j = self.dbin(ad)
        on = self.slope_on(lambda f: x[f], lambda f: self.edges[f][-2])
        r = [np.where(j < self.nd - 1, ad / D_UNIT, 0.0), np.where(j > 0, 1.0, 0.0)]
        r += [np.where((j > 0) & g, (x[f] - UNIT[f][0]) / UNIT[f][1], 0.0) for f, g in zip(self.slopes, on)]
        return self.cell(x) * self.nd + j, np.stack(r, -1)

    def cells(self):
        """bin number of every feature, for all cells"""
        return dict(zip(self.features, np.unravel_index(np.arange(self.n), self.shape)))

    def set_par(self, coef):
        """from the units of the fit to the units of the table"""
        c = coef.reshape(self.n, self.nd, self.p)
        ix = self.cells()
        on = np.stack(self.slope_on(lambda f: ix[f], lambda f: self.shape[self.features.index(f)] - 1), -1)[:, None]
        self.par = np.zeros_like(c)
        self.par[..., 0] = c[..., 0] / D_UNIT
        self.par[:, -1, 0] = 0.0
        s = c[..., 2:] * on / np.array([UNIT[f][1] for f in self.slopes])
        s[:, 0] = 0.0
        self.par[..., 2:] = s
        self.par[:, 1:, 1] = c[:, 1:, 1] - (s[:, 1:] * np.array([UNIT[f][0] for f in self.slopes])).sum(-1)

    def value(self, x, ad):
        """|dk| in the direction of d"""
        p = self.par[self.cell(x), self.dbin(ad)]
        return p[:, 0] * ad + p[:, 1] + sum(p[:, 2 + a] * x[f] for a, f in enumerate(self.slopes))


class SumOfTables:
    def __init__(self, layout, cfg, coef, info):
        """info(sigma): Fisher information on a mass shift (1/GeV^2) for a mass resolution sigma (bsc/lineshape.py)"""
        self.cfg, self.coef, self.info = cfg, coef, info
        self.layers = [Layer(s) for s in layout["tables"]]
        self.D = cfg["cap_cm"]
        self.last_pt = max(L.edges["pt"][-2] for L in self.layers if "pt" in L.edges)
        self.d_union = np.unique(np.concatenate([L.de for L in self.layers] + [[self.D]]))

    # ---- target and weights
    def limit(self, pt):
        """largest |dk|: `cap` times the curvature itself, for the open last pt bin at pt_design"""
        return self.cfg["cap"] / (STEP * np.where(pt < self.last_pt, pt, self.cfg["pt_design"]))

    def cap(self, x):
        """|d| above which the correction does not grow any more"""
        return np.minimum(self.cfg["cap_pull"] * self.coef.d_error(x["dxyErr"]), self.D)

    def reach(self, x, ad):
        """the |d| that enters the correction (see the top of this file)"""
        u0, u1 = self.cfg["fade_pull"]
        return np.minimum(ad, self.cap(x)) * np.clip((u1 - ad / self.coef.d_error(x["dxyErr"])) / (u1 - u0), 0.0, 1.0)

    def target(self, x, ad, fade=True):
        """the correction |dk|; without the fade it is the measure of how much a point matters in the sample (`density.draw`), so that muons with a target of zero are sampled too"""
        c = np.maximum(self.coef.value(x["side"] * x["abseta"], x["pt"], x["relPtErr"], x["dxyErr"]), 0.0)
        return np.minimum(c * (self.reach(x, ad) if fade else np.minimum(ad, self.cap(x))), self.limit(x["pt"]))

    def importance(self, x, ad):
        return self.weight(x, ad) * self.target(x, ad, fade=False) ** 2

    def resolution(self, x, ad):
        """typical mass resolution (GeV) of a Z pair that contains this muon (after the correction)"""
        return M_HALF * np.sqrt((RESOLUTION * self.coef.widening(ad, x["dxyErr"]) * x["relPtErr"]) ** 2 + PARTNER ** 2)

    def weight(self, x, ad):
        """weight * (error of k)^2 = expected loss in 2 ln L of the Z line shape"""
        return self.info(np.minimum(self.resolution(x, ad), 8.9)) * self.coef.prompt(ad, x["dxyErr"]) * (M_HALF * np.minimum(x["pt"], 120.0)) ** 2

    # ---- the fit
    def pt_seen(self, x, ad, s):
        """the inputs as every table gets them: pt after the tables before it (s = charge * sign(dxybs))"""
        k, out = 1 / x["pt"], []
        for L in self.layers:
            xl = dict(x, pt=1 / k)
            out.append(xl)
            k = np.maximum(k + s * L.value(xl, ad), 1e-5)
        return out, k

    def fit(self, x, ad, s, extra, log=print):
        """x: inputs of all muons of the declared runs (pt after the Rochester table), ad = |dxybs|, s = charge * sign(dxybs), extra: weights. The fit
        uses a sample of the density of these muons (bsc/density.py)."""
        cfg = self.cfg["density"]
        pulls = density.PullShape(x["dxyErr"], ad, cfg["dxyErr_classes_um"])
        X, d, sgn, wt = density.draw(x, extra, pulls, self.importance, self.weight, self.d_union, cfg["points"], cfg, self.D)
        y = self.target(X, d)
        seen = [X] * len(self.layers)
        for it in range(self.cfg["passes"]):
            self.solve(seen, d, wt, y)
            seen, k = self.pt_seen(X, d, sgn)
            e = sgn * (k - 1 / X["pt"]) - y
            log(f"  tables, pass {it}: rms relative error {np.sqrt((wt * e ** 2).sum() / (wt * y ** 2).sum()):.4f} ({len(d)} points)")

    def solve(self, seen, d, w, y):
        """least squares for all tables together: columns made orthonormal inside every bin, conjugate gradients"""
        w = w / (w * y ** 2).mean() * np.mean(y) ** 2
        N, sq, cfg = len(d), np.sqrt(w), self.cfg
        cols, vals, prow, pcol, pval, info, off, npen, ridge = [], [], [], [], [], [], 0, 0, []
        for k, L in enumerate(self.layers):
            i, raw = L.columns(seen[k], d)
            m, p = L.n * L.nd, L.p
            G = np.zeros((m, p, p))
            for a in range(p):
                for b in range(a, p):
                    G[:, a, b] = G[:, b, a] = np.bincount(i, w * raw[:, a] * raw[:, b], minlength=m)
            dia = np.einsum("naa->na", G)                                                                        # penalties relative to the bin's own sums
            pen = cfg["penalty"] * dia + 1e-6 * dia.mean(0) + 1e-12
            pen[:, 2:] += cfg["slope_points"] * (dia[:, 1] / np.maximum(np.bincount(i, minlength=m), 1))[:, None]                    # slopes only where a bin has points enough
            Li = np.linalg.inv(np.linalg.cholesky(G + np.einsum("na,ab->nab", pen, np.eye(p))))
            Q = np.einsum("nij,nj->ni", Li[i], raw)
            for a in range(p):
                cols.append((off + i * p + a).astype(np.int32)), vals.append(Q[:, a] * sq)
                for b in range(p):                                                                               # penalty rows sqrt(pen_a) * coefficient_a
                    prow.append(npen + np.arange(m) * p + a), pcol.append(off + np.arange(m) * p + b), pval.append(np.sqrt(pen[:, a]) * Li[:, b, a])
            info.append((off, m, p, Li))
            ridge.append(np.full(m * p, cfg["ridge"] if k == len(self.layers) - 1 else cfg["ridge_first_tables"]))
            npen, off = npen + m * p, off + m * p
        M = sp.csr_matrix((np.stack(vals, 1).ravel(), np.stack(cols, 1).ravel(), np.arange(0, N * len(vals) + 1, len(vals))), shape=(N, off))
        M.eliminate_zeros()
        P = sp.csr_matrix((np.concatenate(pval), (np.concatenate(prow), np.concatenate(pcol))), shape=(npen, off))
        A = ((M.T @ M) + (P.T @ P) + sp.diags(np.concatenate(ridge))).tocsr()
        rhs, th, fixed = M.T @ (sq * y), np.zeros(off), np.zeros(off, bool)
        cap = cfg["cap_last_pt"] / (STEP * cfg["pt_design"])
        for _ in range(8):
            f0, f1 = np.flatnonzero(~fixed), np.flatnonzero(fixed)
            A0 = A[f0]
            Aff = A0[:, f0].tocsr()
            pc = 1 / np.sqrt(Aff.diagonal())
            z, failed = cg((sp.diags(pc) @ Aff @ sp.diags(pc)).tocsr(), pc * (rhs[f0] - A0[:, f1] @ th[f1]), x0=th[f0] / pc, rtol=1e-8, maxiter=6000)
            if failed:
                raise SystemExit("the least-squares fit of the tables did not converge")
            th[f0] = pc * z
            new = False
            for L, (o, m, p, Li) in zip(self.layers, info):                                                      # bound for the open last pt bins
                t = th[o:o + m * p].reshape(m, p)
                L.set_par(np.einsum("ki,kij->kj", t, Li))
                hi = np.r_[L.de[1:], self.D]
                v = np.abs(np.stack([L.par[..., 0] * h + L.par[..., 1] for h in (L.de, hi)], -1)).max(-1)
                bad = (L.cells()["pt"] == L.shape[L.features.index("pt")] - 1)[:, None] & (v > cap * 1.001)
                bad = bad.ravel() & ~fixed[o:o + m * p].reshape(m, p)[:, 0]
                if bad.any():
                    t[bad] *= (cap / v.ravel()[bad])[:, None]
                    fixed[o:o + m * p].reshape(m, p)[bad] = True
                    new = True
            if not new:
                break

    def quality(self, x, ad, s, isz, log=print):
        """representation error of the final tables, applied one after the other, for the muons themselves; `isz` selects the Z muons"""
        _, k = self.pt_seen(x, ad, s)
        w, y = self.weight(x, ad) * isz, self.target(x, ad)
        r2, y2, inside = w * (s * (k - 1 / x["pt"]) - y) ** 2, w * y ** 2, ad < self.cap(x)
        self.rms, self.rms_outer = (float(np.sqrt(r2[t].sum() / y2[t].sum())) for t in (inside, ~inside))
        # expected loss in 2 ln L per million Z pairs (saturating for errors larger than the width of the peak: outliers do not count more and more)
        big = (M_HALF * x["pt"] * (s * (k - 1 / x["pt"]) - y)) ** 2 / (4 * (self.resolution(x, ad) ** 2 + WIDTH ** 2))
        self.loss_quad, self.loss = (float(t.sum() / (isz.sum() / 2e6)) for t in (r2, r2 / (1 + big)))
        self.gain = float(y2.sum() / (isz.sum() / 2e6))
        log(f"  tables as applied: rms relative error {self.rms:.4f} below the cap in |d|, {self.rms_outer:.4f} above; expected loss in 2 ln L per 1e6 pairs {self.loss:.0f} "
            f"({self.loss_quad:.0f} without saturation) of {self.gain:.0f}")

    # ---- no curvature may change its sign
    def corners(self):
        """corners of all cells of the union of the edges (both sides of every edge, and the middle of every pt interval), |d| at both ends of its bins"""
        ax = []
        for f, lo, hi in zip(KEYS, (0, 4.0, 1e-3, 1e-4), (2.4, self.cfg["pt_design"], 1.0, 1.0)):
            e = np.unique(np.clip(np.concatenate([L.edges[f] for L in self.layers if f in L.edges]), lo, hi))
            ax.append(np.unique(np.clip(np.r_[e * (1 + 1e-9), e * (1 - 1e-9), 0.5 * (e[1:] + e[:-1]) if f == "pt" else e[:1]], lo, hi)))
        e = self.d_union[1:]
        ax.append(np.unique(np.r_[e * (1 + 1e-9), e * (1 - 1e-9)]))
        return ax

    def make_safe(self, x, ad, extra, log=print, bound=0.80, max_iter=60):
        """Scan all corners. Where a partial sum of the tables exceeds `bound` of the curvature (with the 5 % pt step), shrink the bin that matters
        least for the muons of the declared runs among the bins that contribute with the sign of the sum. Such combinations of cells contain
        no muons (the target itself is limited to `cap`). Returns the largest remaining value."""
        gain = self.weight(x, ad) * extra * self.target(x, ad) ** 2
        use = [np.bincount(L.cell(x) * L.nd + L.dbin(ad), gain, minlength=L.n * L.nd).reshape(L.n, -1) for L in self.layers]
        tot, touched = use[0].sum(), [np.zeros((L.n, L.nd), bool) for L in self.layers]
        ax = self.corners()
        P, R, X, A = (v.ravel() for v in np.meshgrid(*ax[1:], indexing="ij"))
        for it in range(max_iter):
            worst, n_bad, shrink = 0.0, 0, [np.ones((L.n, L.nd)) for L in self.layers]
            for e in np.r_[-ax[0], ax[0]]:
                xe = {"abseta": np.full(P.shape, abs(e)), "side": np.full(P.shape, -1.0 if np.signbit(e) else 1.0), "pt": P, "relPtErr": R, "dxyErr": X}
                v = np.stack([L.value(xe, A) * P * STEP for L in self.layers])
                part = np.cumsum(v, 0)
                kk = np.argmax(np.abs(part), 0)
                top = np.take_along_axis(part, kk[None], 0)[0]
                worst = max(worst, float(np.abs(top).max()))
                b = np.flatnonzero(np.abs(top) > bound)
                if len(b):
                    n_bad += len(b)
                    xb = {f: a[b] for f, a in xe.items()}
                    ix = [(L.cell(xb), L.dbin(A[b])) for L in self.layers]
                    imp = np.stack([np.where((v[k, b] * top[b] > 0.1 * bound * np.abs(top[b])) & (k <= kk[b]), use[k][ix[k]], np.inf) for k in range(len(ix))])
                    c = np.argmin(imp, 0)
                    for k in range(len(ix)):
                        t = c == k
                        need = 1 - (np.abs(top[b]) - 0.97 * bound) / np.maximum(np.abs(v[k, b]), 1e-9)
                        np.minimum.at(shrink[k], (ix[k][0][t], ix[k][1][t]), np.maximum(need[t], 0.0))
            if not n_bad:
                break
            for L, sh, t in zip(self.layers, shrink, touched):
                L.par *= sh[..., None]
                t |= sh < 1
        share = sum(float(u[t].sum()) for u, t in zip(use, touched)) / tot
        log(f"  sign safety: largest |dk| / |k| after any table {worst:.3f} (bound {bound}); {sum(int(t.sum()) for t in touched)} of "
            f"{sum(t.size for t in touched)} bins shrunk in {it} rounds; they carry {share:.5f} of the correction")
        return worst

    def limit_b(self, x, ad, extra, log=print, b_max=0.0099):
        """range allowed by the task for the additive term: reduce the slopes of a bin around the mean of its muons where necessary"""
        w, n_b, share = self.weight(x, ad) * extra, 0, 0.0
        gain = w * self.target(x, ad) ** 2
        for L in self.layers:
            i = L.cell(x) * L.nd + L.dbin(ad)
            sw, m = np.bincount(i, w, minlength=L.n * L.nd), L.par.reshape(-1, L.p)
            mean = np.stack([np.where(sw > 0, np.bincount(i, w * x[f], minlength=len(sw)) / np.maximum(sw, 1e-300), UNIT[f][0]) for f in L.slopes], -1)
            shift = (m[:, 2:] * mean).sum(-1)
            at_mean = m[:, 1] + shift
            bad = np.abs(m[:, 1]) > b_max
            fac = np.where(bad, np.clip((b_max - np.abs(at_mean)) / np.maximum(np.abs(shift), 1e-300), 0, 1), 1.0)
            m[:, 2:] *= fac[:, None]
            m[:, 1] = np.where(bad, np.clip(at_mean - fac * shift, -b_max, b_max), m[:, 1])
            n_b, share = n_b + int(bad.sum()), share + float(np.bincount(i, gain, minlength=len(sw))[bad].sum() / gain.sum())
        log(f"  slopes reduced in {n_b} bins to keep |b| < 0.01 / GeV (they carry {share:.4f} of the correction)")

    # ---- documents
    def table(self, k, a0=1.0):
        L = self.layers[k]
        sign = np.r_[1.0, -np.ones(L.p - 1)]
        v = np.concatenate([sign * L.par[:, :0:-1], L.par], 1)                                                   # |d| bins -> signed bins, odd
        v = v.reshape(L.shape + [2 * L.nd - 1, L.p])
        fe = []
        for f in L.features:
            e = L.edges[f]
            if f == "abseta":                                                                                    # first axis; slope in |eta| -> slope in eta
                if "abseta" in L.slopes:
                    v[:len(e) - 1, ..., 2 + L.slopes.index("abseta")] *= -1
                e = np.r_[-e[::-1], e[1:]]
            fe.append({"name": NAME[f], "edges": [float(t) for t in e]})
        e = np.r_[L.de[1:], 1.0]
        fe.append({"name": "dxybs", "edges": [float(t) for t in np.r_[-e[::-1], e]]})
        v = v.reshape(-1, L.p)
        lin = {"dxybs": v[:, 0]}
        lin.update({NAME[f]: v[:, 2 + a] for a, f in enumerate(L.slopes)})
        return {"features": fe, "a": [float(a0)] * len(v), "b": [float(t) for t in v[:, 1]],
                "linear": {f: [float(t) for t in c] for f, c in lin.items()}}

    def tables(self, a0=1.0):
        """the beam-spot tables; the global scale a0 sits in the last one"""
        n = len(self.layers)
        return [self.table(k, a0 if k == n - 1 else 1.0) for k in range(n)]

    def check_document(self, D, tables, log=print):
        """apply the written tables with the task's own code to every corner of the union grid, for both signs of d and both charges (d -> -d with
        q -> -q is the same case), and return the smallest k' / k; dimuon.apply_tables raises an error if any curvature changes its sign"""
        ax = self.corners()
        P, R, X, A = (v.ravel() for v in np.meshgrid(*ax[1:], indexing="ij"))
        doc, low = {"format": D.TABLE_FORMAT, "tables": tables}, np.inf
        for e in np.r_[-ax[0], ax[0]]:
            for s in (1.0, -1.0):
                f = {"eta": np.full(P.shape, e), "phi": np.zeros(P.shape), "charge": np.ones(P.shape), "pt": P, "relPtErr": R, "dxyErr": X, "dxybs": s * A}
                low = min(low, float((P / D.apply_tables(doc, f)).min()))
        log(f"  written tables on all {4 * len(ax[0]) * len(P)} cell corners: smallest k'/k = {low:.3f}")
        return low


def oddness(D, tables, n=200000, seed=1000):
    """largest |dk(d) + dk(-d)| / |k| of each beam-spot table over random inputs (zero up to rounding)"""
    r = np.random.default_rng(seed)
    f = {"eta": r.uniform(-2.4, 2.4, n), "phi": np.zeros(n), "charge": np.where(r.random(n) < 0.5, -1.0, 1.0), "pt": np.exp(r.uniform(np.log(10), np.log(200), n)),
         "relPtErr": np.exp(r.uniform(np.log(0.007), np.log(0.06), n)), "dxyErr": np.exp(r.uniform(np.log(1e-3), np.log(5e-3), n)), "dxybs": r.normal(0, 25e-4, n)}
    res = []
    for t in tables:
        doc, m = {"format": D.TABLE_FORMAT, "tables": [t]}, dict(f)
        m["dxybs"] = -f["dxybs"]
        dev = f["charge"] / D.apply_tables(doc, f) + f["charge"] / D.apply_tables(doc, m) - 2.0 * t["a"][0] * f["charge"] / f["pt"]
        res.append(float(np.max(np.abs(dev) * f["pt"])))
    return res
