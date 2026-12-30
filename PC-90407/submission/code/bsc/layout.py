"""Choice of the bin edges of the three beam-spot tables (make_layout.py; the result, layout.json, is a stored setting of train.py). The target is the smooth
correction of bsc/tables.py, the weight is the information of a muon on the Z peak position, the sample is the density of the declared muons
(bsc/density.py), and the edges are placed where tables with at most 19,776 bins in total follow the function best. The loss is the expected loss in
2 ln L per million Z pairs. The masses enter only through the fitted function and its noise model; neither S nor the likelihood of any pair is looked at.

Each table has bins in three quantities and in |d|; inside a bin the fit is linear (see bsc/tables.py). The loss of a set of edges is that of
the joint weighted least-squares fit of the three tables. For one table and one quantity, with everything else fixed, the best edges for
any number of bins follow from dynamic programming over a fine grid (`gains`, `best_groups`). The search starts from a few bins, adds the bin
with the largest gain per table bin until the budget is used (`grow`), and then repeatedly removes a random part of the edges and grows again
(`anneal`); improvements are kept.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import cg

from .tables import D_UNIT, UNIT


def lgr(a, b, n):
    return np.exp(np.linspace(np.log(a), np.log(b), n + 1))


FINE = {"abseta": np.r_[np.linspace(0, 1.9, 39), np.linspace(1.9, 2.4, 21)[1:]],
        "pt": np.r_[0, lgr(14, 24, 6), lgr(24, 70, 30)[1:], lgr(70, 130, 5)[1:], 170, 230, 350, 1e4],
        "relPtErr": np.r_[0, lgr(0.0075, 0.09, 56), 0.1, 0.11, 0.125, 0.14, 0.17, 0.2, 0.3, 1],
        "dxyErr": np.r_[0, lgr(1.05e-3, 6e-3, 32), 7e-3, 8e-3, 1e-2, 1.3e-2, 1.8e-2, 3e-2, 1],
        "d": np.r_[0, 6, 8, 10, 12, 14, 17, 20, 25, 30, 37, 45, 55, 65, 75, 90, 105, 120, 135, 150, 175, 200, 250, 300, 1e4] * 1e-4}
SAMPLE_D = np.array([0, 12, 25, 45, 65, 90, 120, 150, 200, 300]) * 1e-4   # |d| bins that are sampled separately
MAX_BINS = {"abseta": 24, "pt": 24, "relPtErr": 40, "dxyErr": 18, "d": 11}
CLOSE = {"pt": 130.0, "relPtErr": 0.09, "dxyErr": 60e-4}               # start: edge of the open last bin
EPS = 1e-3                                                             # penalty relative to the sums of a bin, as in tables.py


class Sample:
    """points of the density with fine-bin indices"""

    def __init__(self, x, ad, w, y):
        self.w, self.y, self.n = w, y, len(ad)
        self.dd = np.minimum(ad, FINE["d"][-2]) / D_UNIT
        self.f = {f: np.clip(np.searchsorted(FINE[f], ad if f == "d" else x[f], side="right") - 1, 0, len(FINE[f]) - 2) for f in FINE}
        self.z = {f: (x[f] - UNIT[f][0]) / UNIT[f][1] for f in UNIT}


class Edges:
    """edges of one table as indices into the fine grids"""

    def __init__(self, features, slopes, edges, d_edges_um, ridge):
        self.features, self.slopes, self.ridge = tuple(features), tuple(slopes), ridge
        self.e = {f: np.unique(np.r_[0, np.asarray(e, int), len(FINE[f]) - 1]) for f, e in edges.items()}
        self.e["d"] = np.unique(np.r_[0, np.searchsorted(FINE["d"], np.array(d_edges_um) * 1e-4 * (1 - 1e-9)), len(FINE["d"]) - 1])

    def shape(self):
        return [len(self.e[f]) - 1 for f in self.features]

    def cells(self):
        return int(np.prod(self.shape()))

    def nd(self):
        return len(self.e["d"]) - 1

    def bins(self):
        """bins of the written table: signed eta, and 2 nd - 1 signed dxybs bins"""
        return (2 if "abseta" in self.features else 1) * self.cells() * (2 * self.nd() - 1)

    def index(self, S, skip=None):
        i = np.zeros(S.n, np.int64)
        for f in self.features:
            if f != skip:
                i = i * (len(self.e[f]) - 1) + np.searchsorted(self.e[f], S.f[f], side="right") - 1
        return i

    def dbin(self, S):
        return np.searchsorted(self.e["d"], S.f["d"], side="right") - 1

    def gate(self, S, skip=None):
        """where the slopes act (see tables.Layer.slope_on); the last bin of the feature `skip` is treated by `gains` itself"""
        g = np.ones(S.n, bool)
        for f in ("relPtErr", "pt"):
            if f in self.e and f != skip:
                g = g & (S.f[f] < self.e[f][-2])
        return [g & ((S.f[f] < self.e[f][-2]) if (f != "abseta" and f in self.e and f != skip) else True) for f in self.slopes]


def total_bins(T):
    return sum(t.bins() for t in T)


def bins_with(T, k, f, dn):
    """total number of bins if table k had dn more bins in f"""
    t = T[k]
    if f == "d":
        return total_bins(T) - t.bins() + t.bins() // (2 * t.nd() - 1) * (2 * (t.nd() + dn) - 1)
    n = len(t.e[f]) - 1
    return total_bins(T) - t.bins() + t.bins() // n * (n + dn)


def joint(T, S, tol=1e-6):
    """weighted least squares for all tables together: contribution of every table, and the loss"""
    N, sq = S.n, np.sqrt(S.w)
    cols, vals, info, rid, pr, pc, pv, off = [], [], [], [], [], [], [], 0
    for t in T:
        j, nd, p, m = t.dbin(S), t.nd(), 2 + len(t.slopes), t.cells() * t.nd()
        i = t.index(S) * nd + j
        raw = np.stack([np.where(j == nd - 1, 0.0, S.dd), (j > 0) * 1.0] + [np.where((j > 0) & g, S.z[f], 0.0) for f, g in zip(t.slopes, t.gate(S))], -1)
        G = np.zeros((m, p, p))
        for a in range(p):
            for b in range(a, p):
                G[:, a, b] = G[:, b, a] = np.bincount(i, S.w * raw[:, a] * raw[:, b], minlength=m)
        dia = np.einsum("naa->na", G)
        pe = EPS * dia + 1e-6 * dia.mean(0) + 1e-15 * S.w.sum()
        Li = np.linalg.inv(np.linalg.cholesky(G + np.einsum("na,ab->nab", pe, np.eye(p))))
        Q = np.einsum("nij,nj->ni", Li[i], raw)
        for a in range(p):
            cols.append((off + i * p + a).astype(np.int32)), vals.append(Q[:, a] * sq)
            for b in range(p):
                pr.append(off + np.arange(m) * p + a), pc.append(off + np.arange(m) * p + b), pv.append(np.sqrt(pe[:, a]) * Li[:, b, a])
        info.append((len(vals) - p, p)), rid.append(np.full(m * p, t.ridge))
        off += m * p
    M = sp.csr_matrix((np.stack(vals, 1).ravel(), np.stack(cols, 1).ravel(), np.arange(0, N * len(vals) + 1, len(vals))), shape=(N, off))
    M.eliminate_zeros()
    P = sp.csr_matrix((np.concatenate(pv), (np.concatenate(pr), np.concatenate(pc))), shape=(off, off))
    A = ((M.T @ M) + (P.T @ P) + sp.diags(np.concatenate(rid))).tocsr()
    th, _ = cg(A, M.T @ (sq * S.y), rtol=tol, maxiter=1500)
    pred = [sum(vals[q + a] * th[cols[q + a]] for a in range(p)) / sq for q, p in info]
    return pred, float((S.w * (S.y - sum(pred)) ** 2).sum())


def cumulate(key, no, nf, w, rw, R):
    """cumulative sums over the fine bins of all products of the regressors R"""
    def cum(v):
        z = np.zeros((nf + 1, no))
        z[1:] = np.bincount(key, v, minlength=nf * no).reshape(nf, no).cumsum(0)
        return z
    return {(a, b): cum(w * R[a] * R[b]) for a in range(len(R)) for b in range(a, len(R))}, [cum(rw * r) for r in R]


def explained(XX, XY, a0, n, ridge, tiny):
    """explained sum of squares of the groups [a0, b), b > a0, after 1, 2, ..., n regressors (Gaussian elimination, all cells at once)"""
    A, b = {q: (v[a0 + 1:] - v[a0]) * (1 + ridge) for q, v in XX.items()}, [v[a0 + 1:] - v[a0] for v in XY]
    for a in range(n):
        A[a, a] = A[a, a] * (1 + EPS) + tiny
    q, out = 0.0, []
    for a in range(n):
        q = q + b[a] * b[a] / A[a, a]
        out.append(q)
        for i in range(a + 1, n):
            f = A[a, i] / A[a, a]
            b[i] = b[i] - f * b[a]
            for k in range(i, n):
                A[i, k] = A[i, k] - f * A[a, k]
    return out


def gains(t, f, S, res):
    """explained sum of squares of every group [a, b) of fine bins of f, the other edges of the table fixed"""
    nf, tiny = len(FINE[f]) - 1, 1e-12 * S.w.sum()
    out = np.zeros((nf + 1, nf + 1))
    if f == "d":
        no, key, one = t.cells(), S.f["d"] * t.cells() + t.index(S), np.ones(S.n)
        sl = [S.z[s] * g for s, g in zip(t.slopes, t.gate(S))]
        XX, XY = cumulate(key, no, nf, S.w, S.w * res, [S.dd])                                       # central bin: C d only
        out[0, 1:] = explained(XX, XY, 0, 1, t.ridge, tiny)[-1].sum(1)
        out[0, nf] = -np.inf
        XX, XY = cumulate(key, no, nf, S.w, S.w * res, [S.dd, one] + sl)
        X3, Y3 = cumulate(key, no, nf, S.w, S.w * res, [one] + sl)                                   # open last bin: no C d
        for a in range(1, nf):
            out[a, a + 1:] = explained(XX, XY, a, 2 + len(sl), t.ridge, tiny)[-1].sum(1)
            out[a, nf] = explained({k: v[[a, nf]] for k, v in X3.items()}, [v[[a, nf]] for v in Y3], 0, 1 + len(sl), t.ridge, tiny)[-1].sum()
        return out
    no, o, jj, gate = t.cells() // (len(t.e[f]) - 1), t.index(S, f), t.dbin(S), t.gate(S, skip=f)
    order = [s for s in t.slopes if s != f] + [s for s in t.slopes if s == f]
    for j in range(t.nd()):
        k = np.flatnonzero(jj == j)
        R = [] if j == t.nd() - 1 else [S.dd[k]]
        if j > 0:
            R += [np.ones(len(k))] + [S.z[s][k] * gate[t.slopes.index(s)][k] for s in order]
        n0 = len(R) - (len(order) if j > 0 else 0)
        XX, XY = cumulate(S.f[f][k] * no + o[k], no, nf, S.w[k], S.w[k] * res[k], R)
        for a in range(nf):
            q = explained(XX, XY, a, len(R), t.ridge, tiny)
            tot = q[-1].sum(1)
            if j > 0:                                                                                # the open last bin has no slopes (pt, relPtErr) or not its own
                if f in ("pt", "relPtErr"):
                    tot[-1] = q[n0 - 1][-1].sum()
                elif f == "dxyErr" and f in t.slopes:
                    tot[-1] = q[-2][-1].sum()
            out[a, a + 1:] += tot
    return out


def best_groups(g, n):
    """dynamic programming: loss of the best k <= n contiguous groups, and their edges"""
    m = g.shape[0] - 1
    cost = np.where(np.triu(np.ones((m + 1, m + 1), bool), 1), -g, np.inf)
    best, arg = np.full((n + 1, m + 1), np.inf), np.zeros((n + 1, m + 1), int)
    best[0, 0] = 0
    for k in range(1, n + 1):
        t = best[k - 1][:, None] + cost
        arg[k], best[k] = t.argmin(0), t.min(0)

    def edges(k):
        e = [m]
        for q in range(k, 0, -1):
            e.append(arg[q][e[-1]])
        return np.array(e[::-1])
    return best[:, m], edges


def rest(S, pred, k):
    return S.y - sum(p for q, p in enumerate(pred) if q != k)


def sweep(T, S, pred):
    """re-optimise the positions of all edges, table by table"""
    L = None
    for k, t in enumerate(T):
        res = rest(S, pred, k)
        for f in t.features + ("d",):
            n = len(t.e[f]) - 1
            if n > 1:
                t.e[f] = best_groups(gains(t, f, S, res), n)[1](n)
        pred, L = joint(T, S)
    return pred, L


def grow(T, S, pred, budget, every=5):
    """add the bin with the largest gain per table bin until the budget is used (gains are re-evaluated only for the leading candidates)"""
    q, step, L = {}, 0, None

    def evaluate(k, f):
        n, b1 = len(T[k].e[f]) - 1, bins_with(T, k, f, 1)
        if n >= MAX_BINS[f] or b1 > budget:
            return None
        v, edges = best_groups(gains(T[k], f, S, rest(S, pred, k)), n + 1)
        return (v[n] - v[n + 1]) / (b1 - total_bins(T)), step, edges(n + 1)

    keys = [(k, f) for k, t in enumerate(T) for f in t.features + ("d",)]
    while True:
        for a in keys:
            if a not in q:
                q[a] = evaluate(*a)
        while True:
            c = [(v[0], a) for a, v in q.items() if v is not None and bins_with(T, *a, 1) <= budget]
            if not c:
                return pred, L if L is not None else joint(T, S)[1]
            _, a = max(c, key=lambda z: z[0])
            if q[a][1] == step:
                break
            q[a] = evaluate(*a)
        T[a[0]].e[a[1]] = q[a][2]
        step += 1
        pred, L = joint(T, S)
        for k in [z for z in q if z[0] == a[0]]:
            del q[k]
        if step % every == 0:
            pred, L = sweep(T, S, pred)
            q = {}


def copy_edges(T):
    return [{f: e.copy() for f, e in t.e.items()} for t in T]


def anneal(T, S, budget, seed, rounds, log=print, keep_each=(0.1, 0.2, 0.35, 0.5)):
    """growth, then rounds of removing a random 10-50 % of the edges (of one or of all tables) and growing again; the best set is kept"""
    rng = np.random.default_rng(seed)
    pred, _ = joint(T, S)
    pred, _ = grow(T, S, pred, budget)
    pred, L = sweep(T, S, pred)
    best, keep = L, copy_edges(T)
    log(f"  seed {seed}, start: {total_bins(T)} bins, loss {L:.1f}, {[t.shape() + [t.nd()] for t in T]}")
    for r in range(rounds):
        p, only = keep_each[rng.integers(len(keep_each))], rng.integers(-1, len(T))
        for k, t in enumerate(T):
            if only >= 0 and k != only:
                continue
            for f, e in t.e.items():
                stay = rng.random(len(e) - 2) > p
                if len(stay) and (f in ("pt", "relPtErr", "dxyErr") or (f == "d" and not stay.any())):
                    stay[-1] = True                                                                  # the edge of the open last bin stays
                t.e[f] = np.r_[e[0], e[1:-1][stay], e[-1]]
        pred, _ = joint(T, S)
        pred, _ = grow(T, S, pred, budget)
        pred, L = sweep(T, S, pred)
        if L < best:
            best, keep = L, copy_edges(T)
            log(f"  seed {seed}, round {r}: {total_bins(T)} bins, loss {L:.1f}, {[t.shape() + [t.nd()] for t in T]}")
        for t, e in zip(T, keep):
            t.e = {f: v.copy() for f, v in e.items()}
    return T, best


def quantile_edges(S, f, n):
    """start: n bins with equal shares of the correction, plus the edge of the open last bin"""
    h = np.bincount(S.f[f], S.w * S.y ** 2, minlength=len(FINE[f]) - 1)
    e = np.searchsorted(np.r_[0, h.cumsum() / h.sum()], np.arange(1, n) / n)
    return np.r_[e, np.searchsorted(FINE[f], CLOSE[f] * (1 - 1e-9))] if f in CLOSE else e


def to_doc(T):
    return {"tables": [{"features": list(t.features), "edges": {f: [float(FINE[f][i]) for i in t.e[f]] for f in t.features},
                        "slopes": list(t.slopes), "dxybs_edges_um": [round(float(FINE["d"][i]) * 1e4, 3) for i in t.e["d"][1:-1]]} for t in T]}


def from_doc(doc, ridge):
    return [Edges(t["features"], t["slopes"], {f: np.searchsorted(FINE[f], np.array(e[1:-1]) * (1 - 1e-9)) for f, e in t["edges"].items()},
                  t["dxybs_edges_um"], r) for t, r in zip(doc["tables"], ridge)]
