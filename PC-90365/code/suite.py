"""Background-only selection criterion J (plan.md section 4) on held-out background and generic perturbations of it."""
import json
import math
import os

import numpy as np

from synth import FAMILIES, GROUPS, STRESS

FPRS = (0.5e-5, 1e-5, 2e-5)
SCR = os.environ.get("L1AD_SUITE", "/workspace/scratch")
NBOOT = 200


def load():
    d = {"bkg": np.load(f"{SCR}/ho_bkg.npy", mmap_mode="r")}
    for f in FAMILIES + STRESS:
        d[f] = np.load(f"{SCR}/suite_{f}.npy", mmap_mode="r")
    return d


def boot_weights(n):
    """Fixed Poisson(1) event weights, the same for every candidate (paired comparisons)."""
    p = f"{SCR}/boot_w.npy"
    if not os.path.exists(p):
        rng = np.random.default_rng(777)
        w = np.empty((NBOOT, n), np.uint8)
        for b in range(NBOOT):
            w[b] = rng.poisson(1.0, n)
        np.save(p, w)
    return np.load(p, mmap_mode="r")


def thresholds(sb, fprs=None):
    fprs = FPRS if fprs is None else fprs
    s = np.sort(sb)[::-1]
    return [s[int(math.floor(f * len(s)))] for f in fprs]


def lntpr(sf_sorted, thr):
    n = len(sf_sorted)
    p = (n - np.searchsorted(sf_sorted, thr, side="right")) / n
    return math.log(max(p, 0.5 / n))


def group_mean(v):
    """v: dict family -> value; mean over groups of the mean over families of the group."""
    return float(np.mean([np.mean([v[f] for f in fs]) for fs in GROUPS.values()]))


def metrics(scores, boot=True, per_family_bkg=None):
    """scores: dict 'bkg' and families -> 1-D score. per_family_bkg: dict family -> background scores (for LOGO, where
    each group is scored by its own composite); default: the same background scores for all."""
    fams = [f for f in FAMILIES if f in scores]
    ss = {f: np.sort(scores[f]) for f in fams}
    bk = {f: (scores["bkg"] if per_family_bkg is None else per_family_bkg[f]) for f in fams}
    uniq = {}
    for f in fams:
        uniq.setdefault(id(bk[f]), bk[f])
    thr = {k: thresholds(v) for k, v in uniq.items()}
    v = {f: float(np.mean([lntpr(ss[f], t) for t in thr[id(bk[f])]])) for f in fams}
    out = {"J": group_mean(v), "lntpr": v,
           "tpr_1e-5_percent": {f: 100 * math.exp(lntpr(ss[f], thr[id(bk[f])][len(FPRS) // 2])) for f in fams}}
    if boot:
        w = boot_weights(len(scores["bkg"]))
        tops = {}
        for k, s in uniq.items():
            i = np.argpartition(-s, 3000)[:3000]
            i = i[np.argsort(-s[i], kind="stable")]
            tops[k] = (s[i], np.asarray(w[:, i]).astype(np.int64))
        ntot = np.asarray(w).sum(1) if not hasattr(boot_weights, "n") else boot_weights.n
        boot_weights.n = ntot
        js = np.empty(NBOOT)
        for b in range(NBOOT):
            tb = {}
            for k, (s, wi) in tops.items():
                c = np.cumsum(wi[b])
                tb[k] = [s[min(int(np.searchsorted(c, int(f * ntot[b]), side="right")), len(s) - 1)] for f in FPRS]
            js[b] = group_mean({f: np.mean([lntpr(ss[f], t) for t in tb[id(bk[f])]]) for f in fams})
        out["J_boot"] = js
        out["J_sigma"] = float(js.std())
    return out


# -- composites of class log-ratios --------------------------------------------------------------------------------
def composite(lr, w):
    """lr: [n, F] log r_f; w: [F] weights. log sum_f w_f r_f."""
    a = lr + np.log(np.maximum(w, 1e-300))[None]
    m = a.max(1, keepdims=True)
    return (m[:, 0] + np.log(np.exp(a - m).sum(1))).astype(np.float64)


def utility_weights(lr_bkg, lr_fam, group_weighted=True, fpr=1e-5, iters=60):
    """Fixed point w_f = g_f / TPR_f, the maximum of sum_f g_f ln TPR_f at fixed background acceptance.

    lr_bkg: [Nb, F]; lr_fam: list of F arrays [Nf, F] (events of family f). g_f: weight of f in J (1/#groups/#members)."""
    fam_names = utility_weights.names
    F = lr_bkg.shape[1]
    g = np.ones(F)
    if group_weighted:
        gs = [[f for f in fs if f in fam_names] for fs in GROUPS.values()]
        gs = [x for x in gs if x]
        for i, f in enumerate(fam_names):
            for x in gs:
                if f in x:
                    g[i] = 1.0 / len(gs) / len(x)
    w = g.copy()
    # only events that can reach the threshold matter: keep the union of the top of every single ratio
    keep = np.zeros(len(lr_bkg), bool)
    for i in range(F):
        keep[np.argpartition(-lr_bkg[:, i], 5000)[:5000]] = True
    lb = lr_bkg[keep]
    k = int(math.floor(fpr * len(lr_bkg)))
    for _ in range(iters):
        t = np.sort(composite(lb, w))[::-1][k]
        tpr = np.array([(composite(lf, w) > t).mean() for lf in lr_fam])
        wn = g / np.maximum(tpr, 1e-6)
        w = np.exp(0.5 * np.log(w / w.sum()) + 0.5 * np.log(wn / wn.sum()))
        w /= w.sum()
    return w, tpr


utility_weights.names = FAMILIES


def record_trial(path, rec):
    rec = {k: v for k, v in rec.items() if k != "J_boot"}
    with open(path, "a") as f:
        f.write(json.dumps(rec) + "\n")
