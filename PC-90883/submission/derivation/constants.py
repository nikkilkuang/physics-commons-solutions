"""How the detector constants in the code were measured: from the input columns of the public training file, without the labels.

  python derivation/constants.py --train TFlaT_training_samples.parquet [--groups 6]          (about a minute; prints the measured value next to the value in the code)

1. Boost and tilt of the CMS axes. The file gives the track momenta in the CMS, and ptTracksRoe, the scalar sum of the lab pT of all tracks but the leading one. In events with two tracks this is the lab pT of the second track.
   The transverse components of the boost and the tilt about the y axis are fitted to it; the component along z is that of the nominal beams of SuperKEKB (7.007 GeV and 4.0 GeV, crossing angle 83 mrad).
2. Beam spot: median crossing point of the two leading tracks in the transverse plane, for tracks with pixel hits.
3. Resolution of the impact parameter: core width of the distance of the tracks to the beam spot as a function of the multiple scattering, sigma^2 = a^2 + b^2 s^2 with s = 1 / (p beta sin^1.5 theta).
   b is taken from the fit. The constant a of tracks with pixel hits contains the flight of the B and D mesons and the size of the beam spot, which are signal here and not resolution; so the code uses
   15 micrometres for both kinds, close to the a of the tracks without pixel hits. The numbers only scale the input features (impact parameter in units of its resolution)."""
import argparse
import os
import sys

import numpy as np
import pyarrow.parquet as pq
from scipy.optimize import least_squares

for d in ("../code", "../../final"):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
import features  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", required=True)
    ap.add_argument("--groups", type=int, default=6, help="number of row groups to read (about 100,000 events each)")
    a = ap.parse_args()
    f, n = pq.ParquetFile(a.train), features.names()
    X = np.concatenate([(lambda t: np.stack([t[k].to_numpy() for k in n], 1))(f.read_row_group(g, columns=n)) for g in range(min(a.groups, f.num_row_groups))])
    print(f"{len(X)} events of {os.path.basename(a.train)}\n")

    # 1 boost and tilt
    eh, el, angle = 7.007, 4.0, 0.083
    beams = np.array([(eh + el) * np.sin(angle / 2), 0, (eh - el) * np.cos(angle / 2)]) / (eh + el)
    print(f"nominal beams: boost along z {beams[2]:.4f} (code {features.BOOST[2]:.4f}), half of the collision energy {np.sqrt(1 - beams @ beams) * (eh + el) / 2:.3f} GeV (code 5.29)")
    T = X[:, :270].reshape(-1, 10, 27)
    two = (np.rint(X[:, 391] * 6) == 2) & (T[:, :, 1].max(1) < 4)
    P, E, target = features.vectors(T[two, 1, 1], T[two, 1, 2], T[two, 1, 3]), np.sqrt(T[two, 1, 1] ** 2 + features.MPI ** 2), X[two, 394]

    def pt(bx, by, tilt):
        ca, sa = np.cos(tilt), np.sin(tilt)
        Q, b = P @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]).T, np.array([bx, by, features.BOOST[2]])
        g = 1 / np.sqrt(1 - b @ b)
        L = Q + ((g - 1) * (Q @ b) / (b @ b) + g * E)[..., None] * b
        return np.hypot(L[..., 0], L[..., 1])

    r = least_squares(lambda x: pt(*x) - target, [0.02, 0.0, 0.0], bounds=([-0.5, -0.5, -0.5], [0.5, 0.5, 0.5]), loss="soft_l1", f_scale=5e-4)
    code = (features.BOOST[0], features.BOOST[1], features.TILT)
    print(f"fit to {two.sum()} events with two tracks: boost x {r.x[0]:.4f}, y {r.x[1]:.4f}, tilt {r.x[2]:.5f} (code {code[0]:.4f}, {code[1]:.4f}, {code[2]:.5f})")
    print(f"   median difference of the lab pT to ptTracksRoe: {1e6 * np.median(np.abs(pt(*r.x) - target)):.0f} keV with the fit, {1e6 * np.median(np.abs(pt(*code) - target)):.0f} keV with the values in the code\n")

    # 2 beam spot
    trk, _, _, nt, _ = features.convert(X)
    t = {k: trk[..., i].astype(np.float64) for i, k in enumerate(features.TRK)}
    ptl, p = np.hypot(t["px"], t["py"]), np.sqrt(t["px"] ** 2 + t["py"] ** 2 + t["pz"] ** 2)
    real = (np.arange(10) < nt[:, None]) & (t["xy_ok"] > 0)
    N = np.stack([-t["py"], t["px"]], -1) / np.maximum(ptl, 1e-9)[..., None]
    d0 = t["x"] * N[..., 0] + t["y"] * N[..., 1]
    good = real & (ptl > 0.6) & (t["pxd"] > 0) & (t["svd"] >= 0.75)
    det = N[:, 0, 0] * N[:, 1, 1] - N[:, 0, 1] * N[:, 1, 0]
    k = good[:, 0] & good[:, 1] & (np.abs(det) > 0.8)
    x = (d0[k, 0] * N[k, 1, 1] - d0[k, 1] * N[k, 0, 1]) / det[k]
    y = (N[k, 0, 0] * d0[k, 1] - N[k, 1, 0] * d0[k, 0]) / det[k]
    err = [1.2533 * np.diff(np.quantile(v, [0.16, 0.84]))[0] / 2 / np.sqrt(len(v)) * 1e4 for v in (x, y)]
    print(f"beam spot from {k.sum()} pairs of tracks: x {np.median(x) * 1e4:.1f} +- {err[0]:.1f}, y {np.median(y) * 1e4:.1f} +- {err[1]:.1f} micrometres (code 19, -8)\n")

    # 3 resolution of the impact parameter
    s = np.sqrt(p ** 2 + features.MPI ** 2) / np.maximum(p, 1e-3) ** 2 * (p / np.maximum(ptl, 1e-3)) ** 1.5
    d = np.abs((t["x"] - 0.0019) * N[..., 0] + (t["y"] + 0.0008) * N[..., 1]) * 1e4
    print("resolution: core width (median distance to the beam spot / 0.6745) in micrometres")
    for name, m, b in (("with pixel hits", real & (t["pxd"] > 0) & (t["svd"] >= 0.75), 21), ("without pixel hits, with strip hits", real & (t["pxd"] == 0) & (t["svd"] >= 0.5), 75)):
        rows = []
        for lo, hi in zip((0.2, 0.4, 0.6, 0.9, 1.3, 2, 3, 5, 8), (0.4, 0.6, 0.9, 1.3, 2, 3, 5, 8, 14)):
            j = m & (s > lo) & (s < hi)
            if j.sum() > 300:
                rows.append((np.median(s[j]), np.median(d[j]) / 0.6745, j.sum()))
        w = np.array(rows)
        A = np.stack([np.ones(len(w)), w[:, 0] ** 2], 1)
        fit = np.sqrt(np.maximum(np.linalg.lstsq(A / w[:, 1:2] ** 2, np.ones(len(w)), rcond=None)[0], 0))
        print(f"  {name}: fit a = {fit[0]:.0f}, b = {fit[1]:.0f}; code a = 15, b = {b}\n" + "\n".join(f"     s = {u:5.2f}: measured {v:6.0f}, code {np.hypot(15, b * u):6.0f}   ({c} tracks)" for u, v, c in rows))
