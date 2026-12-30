"""Sample on which the tables are fitted to the smooth coefficient: the density of the declared-run muons in (|eta|, pt, relPtErr, dxyErr, |d|).

The coefficient c is a known function, so the least-squares fit of the tables need not rely on the few recorded muons with large |d|. Every
muon of the declared runs is combined with all values of |d| that it could have had: |d| / dxyErr follows the distribution observed for
muons with similar dxyErr. From this product density a fixed number of points is drawn with systematic (not random) sampling, with
a probability proportional to the importance of a point, weight * (c |d|)^2 (|d| up to its cap), so that all points count equally in the relative
error of the correction. The inputs are smeared by a small kernel; a few percent of the points use a wider kernel and keep the tables close
to the smooth function in the surroundings of the data. Only inputs are used, no masses.
"""
import numpy as np

KEYS = ("abseta", "pt", "relPtErr", "dxyErr")
GOLD = np.array([0.7548776662466927, 0.5698402909980532, 0.8566748838545029, 0.7338918566271260, 0.6287067210378087])      # irrational steps: evenly spread points


class PullShape:
    """distribution of u = |d| / dxyErr in classes of dxyErr, as quantile tables"""

    def __init__(self, dxe, ad, edges_um):
        self.e = np.array(edges_um, float) * 1e-4
        k, u = np.clip(np.searchsorted(self.e, dxe, side="right") - 1, 0, len(self.e) - 2), ad / dxe
        self.p = np.r_[np.linspace(0, 0.98, 246), 1 - np.exp(np.linspace(np.log(0.02), np.log(1e-5), 60))[1:], 1.0]
        self.q = np.maximum.accumulate(np.stack([np.quantile(u[k == j], self.p) for j in range(len(self.e) - 1)]) + 1e-9 * np.arange(len(self.p)), 1)

    def cls(self, dxe):
        return np.clip(np.searchsorted(self.e, dxe, side="right") - 1, 0, len(self.e) - 2)

    def cdf(self, u, k):
        r = np.empty(len(u))
        for j in range(len(self.q)):
            s = k == j
            r[s] = np.interp(u[s], self.q[j], self.p, left=0.0, right=1.0)
        return r

    def ppf(self, p, k):
        r = np.empty(len(p))
        for j in range(len(self.q)):
            s = k == j
            r[s] = np.interp(p[s], self.p, self.q[j])
        return r


def draw(x, w, pulls, importance, weight, d_edges, n, cfg, d_max):
    """n points (x, |d|, sign, weight) from the density of the muons x, with weights w * weight(x, |d|), sampled in proportion to w * importance(x, |d|);
    |d| bins `d_edges` (the last one open) are sampled separately"""
    k, out = pulls.cls(x["dxyErr"]), []
    lo, hi = np.r_[d_edges], np.r_[d_edges[1:], np.inf]
    F = [pulls.cdf(np.minimum(e / x["dxyErr"], 1e9), k) for e in np.r_[lo, np.inf]]
    imp = []
    for j in range(len(lo)):
        mid = np.sqrt((lo[j] ** 2 + min(hi[j], 2 * d_max) ** 2) / 2) if j < len(lo) - 1 else 1.01 * d_max
        mid = np.full(len(w), mid)
        imp.append(w * (F[j + 1] - F[j]) * importance(x, mid))
    tot = sum(i.sum() for i in imp)
    for wide, share in ((False, 1 - cfg["wide_share"]), (True, cfg["wide_share"])):
        h = cfg["kernel_wide"] if wide else cfg["kernel"]
        for j in range(len(lo)):
            nj = int(round(n * share * imp[j].sum() / tot)) + 1
            c = np.cumsum(imp[j])
            i = np.minimum(np.searchsorted(c, (np.arange(nj) + 0.5) / nj * c[-1]), len(w) - 1)
            v = np.stack([((np.arange(nj) + 0.5) * a) % 1.0 for a in GOLD])
            p = F[j][i] + v[4] * (F[j + 1][i] - F[j][i])
            ad = np.minimum(pulls.ppf(p, k[i]) * x["dxyErr"][i], 0.25)
            ad = np.clip(ad, lo[j], hi[j] * (1 - 1e-12) if j < len(lo) - 1 else 0.25)
            g = {"abseta": np.abs(x["abseta"][i] + (2 * v[0] - 1) * h["abseta"])}
            g["abseta"] = np.where(g["abseta"] > 2.4, 4.8 - g["abseta"], g["abseta"])
            for m, f in enumerate(KEYS[1:]):
                g[f] = x[f][i] * np.exp((2 * v[m + 1] - 1) * h["ln_" + f])
            g.update({f: x[f][i] for f in x if f not in KEYS})
            wt = share * imp[j].sum() / tot / nj * w[i] * weight({f: x[f][i] for f in x}, ad) * (F[j + 1][i] - F[j][i]) / imp[j][i] * tot
            out.append((g, ad, np.where(np.arange(nj) % 2 == 0, 1.0, -1.0), wt))
    X = {f: np.concatenate([o[0][f] for o in out]) for f in x}
    return X, *(np.concatenate([o[m] for o in out]) for m in (1, 2, 3))
