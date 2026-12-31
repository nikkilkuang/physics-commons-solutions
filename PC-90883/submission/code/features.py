"""Allowed-input parquet file -> compact per-event arrays (deterministic, one event at a time, no index column, no row information).

Only the 395 allowed columns are read (plus the label, and only if asked for). Every number of an event is a function of that event.
Derived quantities, per track (columns of TRK):
  charge; lab momentum vector (from the CMS momentum, pion hypothesis, with the constant boost below);
  log-likelihood ratios instead of probabilities (the probabilities span 1e-300..1, in float32 their tails would be lost), 'missing' flags;
  silicon hits; position of closest approach (x, y absolute, z relative to the leading track); E/p, lateral moment.
The file gives dx, dy, dz only relative to the leading track. Since the point of closest approach r_i to the origin satisfies r_i . t_i = 0
(t_i: transverse direction), the absolute r_1 follows from any second track; so all transverse impact parameters are known.
BOOST: constants of the collider optics, fitted on the training file only (code/explore1c.py): sum of lab pT = ptTracksRoe. The z component
is not constrained by pT; it is the value from the nominal beam energies (7.007 and 4.0 GeV, crossing angle 83 mrad).
"""
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pyarrow.parquet as pq

BOOST = np.array([0.0411, 0.0001, 0.2730])   # velocity of the CMS in the lab
TILT = 0.00575                               # rotation about y between the CMS axes of the file and the boosted lab axes
MPI = 0.13957039
MAXT, MAXC = 10, 20
TV = ["charge", "useCMSFrame(p)", "useCMSFrame(cosTheta)", "useCMSFrame(phi)", "electronID", "muonID", "kaonID", "pionID", "protonID",
      "pidPairProbabilityExpert(321, 211, CDC)", "pidPairProbabilityExpert(321, 211, TOP)", "pidPairProbabilityExpert(321, 211, ARICH)",
      "pidPairProbabilityExpert(11, 211, TOP)", "pidPairProbabilityExpert(11, 211, ARICH)", "pidPairProbabilityExpert(11, 211, ECL)",
      "pidPairProbabilityExpert(13, 211, TOP)", "pidPairProbabilityExpert(13, 211, ARICH)", "pidPairProbabilityExpert(13, 211, KLM)",
      "pidPairProbabilityExpert(211, 321, TOP)", "pidPairProbabilityExpert(211, 321, ARICH)", "nPXDHits/2", "nSVDHits/8", "dxdiff", "dydiff",
      "dzdiff", "clusterEoP", "clusterLAT"]
CV = ["useCMSFrame(p)", "useCMSFrame(cosTheta)", "useCMSFrame(phi)", "clusterE1E9", "clusterE9E21", "clusterLAT"]
EV = ["countInList(gamma:tflat)/8", "countInList(pi+:tflat)/6", "NumberOfKShortsInRoe", "isPXDOn", "ptTracksRoe(TFLATDefaultMask)"]
TRK = ["q", "px", "py", "pz",                                   # lab momentum
       "le", "lmu", "lK", "lp",                                 # ln of global ID ratios to the pion
       "cdc_K", "top_K", "arich_K", "top_e", "arich_e", "ecl_e", "top_mu", "arich_mu", "klm_mu",   # per-detector log-likelihood ratios to the pion
       "no_top", "no_arich", "no_ecl", "no_klm", "no_cdc", "pxd", "svd", "x", "y", "z", "xy_ok", "eop", "lat", "pi_id", "K_id", "e_id", "mu_id", "p_id"]
CLU = ["px", "py", "pz", "e1e9", "e9e21", "lat"]                # lab momentum = lab energy direction of the photon
EVT = ["ng", "nt", "nks", "pxdon", "ptroe"]
PID_FROM = ["le", "lmu", "lK", "lp", "cdc_K", "top_K", "arich_K", "top_e", "arich_e", "ecl_e", "top_mu", "arich_mu", "klm_mu", "no_top", "no_arich",
            "no_ecl", "no_klm", "no_cdc", "pi_id", "K_id", "e_id", "mu_id", "p_id"]   # everything that comes from the 160 identification columns


def names():
    t = [f"getVariableByRank(pi+:tflat, p, {v}, {k})" for k in range(1, MAXT + 1) for v in TV]
    c = [f"getVariableByRank(gamma:tflat, p, {v}, {k})" for k in range(1, MAXC + 1) for v in CV]
    e = [f"getVariableByRank(pi+:tflat, p, {v}, 1)" for v in EV]
    return t + c + e


def to_lab(P, E):
    ca, sa = np.cos(TILT), np.sin(TILT)
    Q = P @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]).T
    b = BOOST
    b2 = b @ b
    g = 1 / np.sqrt(1 - b2)
    return Q + ((g - 1) * (Q @ b) / b2 + g * E)[..., None] * b


def vectors(p, c, phi):
    s = np.sqrt(np.clip(1 - c * c, 0, 1))
    return np.stack([p * s * np.cos(phi), p * s * np.sin(phi), p * c], -1)


def lnratio(a, b, cap=60.0):
    """ln(a/b) for probabilities in [0, 1], safe at 0, limited to +-cap."""
    tiny = 1e-300
    return np.clip(np.log(np.maximum(a, tiny)) - np.log(np.maximum(b, tiny)), -cap, cap)


def convert(X, no_id=False):
    """X: (n, 395) float64 in the order of names(). Returns trk (n, 10, len(TRK)), clu (n, 20, len(CLU)), evt (n, 5) float32 and the counts."""
    X = np.nan_to_num(X, nan=0.0)
    n = len(X)
    t, c, e = X[:, :270].reshape(n, MAXT, 27), X[:, 270:390].reshape(n, MAXC, 6), X[:, 390:395]
    v = {k: t[..., i] for i, k in enumerate(TV)}
    real, realc = v["useCMSFrame(p)"] > 0, c[..., 0] > 0
    p = np.minimum(v["useCMSFrame(p)"], 6.0)      # a few tracks have unphysical momenta
    L = to_lab(vectors(p, v["useCMSFrame(cosTheta)"], v["useCMSFrame(phi)"]), np.sqrt(p * p + MPI ** 2))
    o = np.zeros((n, MAXT, len(TRK)))
    at = {k: i for i, k in enumerate(TRK)}
    o[..., at["q"]] = v["charge"]
    o[..., 1:4] = L
    ids = {k: v[k + "ID"] for k in ("electron", "muon", "kaon", "pion", "proton")}
    for k, s in (("le", "electron"), ("lmu", "muon"), ("lK", "kaon"), ("lp", "proton")):
        o[..., at[k]] = lnratio(ids[s], ids["pion"])
    for k, s in (("pi_id", "pion"), ("K_id", "kaon"), ("e_id", "electron"), ("mu_id", "muon"), ("p_id", "proton")):
        o[..., at[k]] = ids[s]
    P = lambda a, b, d: v[f"pidPairProbabilityExpert({a}, {b}, {d})"]  # noqa: E731
    two = lambda x: lnratio(x, 1 - x)  # noqa: E731
    for d, k in (("TOP", "top"), ("ARICH", "arich")):
        miss = (P(321, 211, d) == 0) & (P(211, 321, d) == 0)
        o[..., at["no_" + k]] = miss
        o[..., at[k + "_K"]] = np.where(miss, 0, lnratio(P(321, 211, d), P(211, 321, d)))
        o[..., at[k + "_e"]] = np.where(miss, 0, two(P(11, 211, d)))
        o[..., at[k + "_mu"]] = np.where(miss, 0, two(P(13, 211, d)))
    for k, x, m in (("cdc_K", P(321, 211, "CDC"), "no_cdc"), ("ecl_e", P(11, 211, "ECL"), "no_ecl"), ("klm_mu", P(13, 211, "KLM"), "no_klm")):
        miss = x == 0
        o[..., at[m]] = miss
        o[..., at[k]] = two(x) if m == "no_cdc" else np.where(miss, 0, two(x))
    o[..., at["pxd"]], o[..., at["svd"]] = v["nPXDHits/2"], v["nSVDHits/8"]
    d = np.stack([v["dxdiff"], v["dydiff"]], -1)
    dirs = L[..., :2] / np.maximum(np.hypot(L[..., 0], L[..., 1]), 1e-9)[..., None]
    n1 = np.stack([-dirs[:, 0, 1], dirs[:, 0, 0]], -1)
    s = (n1[:, None] * dirs).sum(-1) * real       # sine of the angle to the leading track
    s[:, 0] = 0
    k = np.abs(s).argmax(1)                       # the track with the best lever arm
    r = np.arange(n)
    good = np.abs(s[r, k]) > 0.02
    a = np.where(good, -(d[r, k] * dirs[r, k]).sum(-1) / np.where(good, s[r, k], 1), 0)
    good &= np.abs(a) < 5
    a = np.where(good, a, 0)
    o[..., at["x"]], o[..., at["y"]] = d[..., 0] + (a * n1[:, 0])[:, None], d[..., 1] + (a * n1[:, 1])[:, None]
    o[..., at["z"]] = v["dzdiff"]
    o[..., at["xy_ok"]] = good[:, None]
    o[..., at["eop"]], o[..., at["lat"]] = v["clusterEoP"], v["clusterLAT"]
    if no_id:
        o[..., [at[k] for k in PID_FROM]] = 0
    o *= real[..., None]
    g = np.zeros((n, MAXC, len(CLU)))
    pc = np.minimum(c[..., 0], 6.0)
    g[..., :3] = to_lab(vectors(pc, c[..., 1], c[..., 2]), pc)
    g[..., 3:] = c[..., 3:]
    g *= realc[..., None]
    return o.astype(np.float32), g.astype(np.float32), e.astype(np.float32), real.sum(1).astype(np.int64), realc.sum(1).astype(np.int64)


def one_group(args):
    path, group, label, no_id = args
    import pyarrow as pa
    pa.set_cpu_count(1)
    f = pq.ParquetFile(path)
    cols = names()
    t = f.read_row_group(group, columns=cols + (["qrCombined"] if label else []))
    X = np.stack([t[k].to_numpy().astype(np.float64) for k in cols], 1)
    trk, clu, evt, nt, nc = convert(X, no_id)
    mt, mc = X[:, 1:270:27] > 0, X[:, 270:390:6] > 0         # the real particles; in all known events they come first, but nothing depends on it
    y = t["qrCombined"].to_numpy().astype(np.int8) if label else None
    return trk[mt], clu[mc], evt, nt.astype(np.int8), nc.astype(np.int8), y


def load(path, label=True, no_id=False, workers=12, verbose=True):
    """Dictionary of arrays; the tracks and clusters of all events are stored one after the other (only real ones)."""
    start = time.time()
    G = pq.ParquetFile(path).num_row_groups
    with ProcessPoolExecutor(min(workers, G)) as pool:
        parts = list(pool.map(one_group, [(path, g, label, no_id) for g in range(G)]))
    out = {k: np.concatenate([p[i] for p in parts]) for i, k in enumerate(["trk", "clu", "evt", "nt", "nc"])}
    if label:
        out["y"] = np.concatenate([p[5] for p in parts])
    if verbose:
        print(f"read {len(out['nt'])} events from {os.path.basename(path)} in {time.time() - start:.0f} s", flush=True)
    return out


if __name__ == "__main__":
    # cache for the experiments: python features.py <parquet> <out.npz-like folder>
    path, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    for k, a in load(path, workers=int(sys.argv[3]) if len(sys.argv) > 3 else 12).items():
        np.save(os.path.join(out, k + ".npy"), a)
        print(k, a.shape, a.dtype, f"{a.nbytes / 1e9:.2f} GB", flush=True)
