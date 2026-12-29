"""The complete chain: hit patterns -> position and photon number -> corrected S2 -> class densities -> log likelihood ratio.

Every quantity of an event is computed from that event's own inputs and the trained parameters. The model file (0.2 MB) holds only
fitted parameters: 2 x 11 000 weights of the bottom-array response f_j(x, y, dt), the photon area spectra, the top-array response
and about 300 coefficients of the densities. No per-event data."""
import os
import numpy as np
from . import photon, s2charge, toplrf
from .density import Density, Prior

TOP_SHARE = 0.634      # share of the S2 light on the top array (constant in this simulation, task.md section 3)
W_TOP = 0.85           # weight of an S1 photon counted by area on the top array relative to one counted on the bottom array


def drift_time(ev):
    return ev["ppeakS2"][:, 0] - ev["ppeakS1"][:, 0]


def pattern_mismatch(ev):
    """The top pattern holds much more light than the listed S2 peak: the peak is another, small pulse (0.06 % of all events, 0.03 %
    of the scored ones). Normal events have ptop / S2 = 0.63 with a spread of 0.02; no public event lies between 0.74 and 5."""
    return ev["ptop"] > 0.8 * ev["ppeakS2"][:, 1]


def log_s2_area(ev):
    """ln S2 area; for mismatched events from the sum of the top pattern."""
    area = np.where(pattern_mismatch(ev), ev["ptop"] / TOP_SHARE, ev["ppeakS2"][:, 1])
    return np.log(np.maximum(area, 1.0))


class Model:
    def __init__(self, par=None):
        self.par = par

    # ---- per-event quantities ---------------------------------------------------------------------------------------------
    def features(self, ev):
        """Conditions U (ln N, drift time, position, predicted light collection), measured ln S2, observables of the charge
        correction."""
        top = toplrf.TopLRF(self.par["top"])
        bottom = self.par["bottom"]
        live = bottom["live"].astype(bool)
        dt = drift_time(ev)
        xy = top.positions(ev["hits_top"])
        share = photon.BottomLRF(bottom["nets"])(xy, dt)
        n_bottom = photon.photon_number(ev["hits_bot"][:, live], share, bottom["G"], bottom["m1"])
        n_top = np.maximum(ev["ppeakS1"][:, 1] - ev["pbot"], 0.0) / bottom["m1"]         # by area: no S1 top pattern in the release
        U = {"lN": np.log(np.maximum(n_bottom + W_TOP * n_top, 0.5)), "dt": dt, "x": xy[:, 0], "y": xy[:, 1], "light": top.light(xy)}
        return U, log_s2_area(ev), s2charge.observables(ev, top, xy, self.par["charge"])

    def corrected_log_s2(self, ev, t, O):
        return t + np.where(pattern_mismatch(ev), 0.0, s2charge.correction(O, self.par["charge"]))

    def components(self, ev):
        """ln p(S2 | S1 side, NR) - ln p(S2 | S1 side, ER), S1-side term, both log densities, conditions."""
        U, t, O = self.features(ev)
        logp = Density(self.par["density"]).logpdf(U, self.corrected_log_s2(ev, t, O))
        ratio = np.maximum(logp[1], -60) - np.maximum(logp[0], -60)
        return ratio, Prior(self.par["prior"])(U), logp, U

    def llr(self, ev):
        """Log likelihood ratio NR / ER of everything used."""
        ratio, prior, _, _ = self.components(ev)
        return ratio + prior

    def score(self, ev):
        """Monotonic function of the log likelihood ratio in (0, 1). Higher = more NR-like."""
        return 1.0 / (1.0 + np.exp(-np.clip(self.llr(ev), -300, 300)))

    # ---- training ---------------------------------------------------------------------------------------------------------
    def fit(self, ev, y, seed, verbose=True):
        """ev: training events, y: class (0 = ER, 1 = NR). The detector response is fitted without labels."""
        say = (lambda *a: print(*a, flush=True)) if verbose else (lambda *a: None)
        rng = np.random.default_rng(seed)
        dt, s1 = drift_time(ev), ev["ppeakS1"][:, 1]
        self.par = {"seed": seed}

        self.par["top"] = toplrf.fit(ev["hits_top"], rng, verbose=verbose)
        top = toplrf.TopLRF(self.par["top"])
        xy = top.positions(ev["hits_top"])
        say("top-array response and positions done")

        self.par["bottom"] = photon.fit(ev["hits_bot"], xy, dt, rng)
        say("bottom-array response done, mean area per photon %.4f PE" % self.par["bottom"]["m1"])

        quantiles = s2charge.waveform_quantiles(ev["s2_hits"], ev["s2_hits_off"])
        self.par["charge"] = {"diffuse": s2charge.diffuse_pattern(top), "width": s2charge.fit_width(quantiles, dt)}

        U, t, O = self.features(ev)
        use = (dt > 0) & (s1 > 2) & (s1 < 100) & (t > np.log(150.0))
        Uk, tk, yk, Ok, good = {n: v[use] for n, v in U.items()}, t[use], y[use], O[use], ~pattern_mismatch(ev)[use]
        first = Density().fit(Uk, tk, yk)
        expected = first.mean(Uk, yk)
        self.par["charge"].update(s2charge.fit_coefficients(Ok[good], tk[good], expected[good], {n: v[good] for n, v in Uk.items()}))
        c = self.par["charge"]
        say("S2 charge correction: coefficients", np.round(c["coef"], 2), "significance", np.round(c["z"], 1), "R2 %.4f" % c["r2"])

        tk = self.corrected_log_s2(ev, t, O)[use]
        self.par["density"] = Density().fit(Uk, tk, yk).p
        self.par["prior"] = Prior().fit(Uk, yk).p
        d = self.par["density"]
        say("densities and prior fitted on %d of %d events: penalised -lnL %.6f after %d Newton steps, decrement %.1e"
            % (use.sum(), len(use), d["loss"], d["n_iter"], d["decrement"]))
        return self

    # ---- storage: one .npz of plain arrays --------------------------------------------------------------------------------
    def save(self, path):
        os.makedirs(path, exist_ok=True)
        bottom = self.par["bottom"]
        A = {"seed": str(self.par["seed"]), "bottom_live": bottom["live"], "bottom_G": bottom["G"], "bottom_m1": bottom["m1"],
             "bottom_nnets": len(bottom["nets"])}
        for i, W in enumerate(bottom["nets"]):
            A.update({f"bottom_net{i}_{j}": w for j, w in enumerate(W)})
        for part in ("top", "charge", "density", "prior"):
            A.update({f"{part}_{k}": v for k, v in self.par[part].items()})
        np.savez(os.path.join(path, "model.npz"), **A)

    @classmethod
    def load(cls, path):
        with np.load(os.path.join(path, "model.npz")) as d:
            A = {k: d[k] for k in d.files}
        part = lambda name: {k[len(name) + 1:]: (v if v.ndim else v.item()) for k, v in A.items() if k.startswith(name + "_")}
        nets = [[A[f"bottom_net{i}_{j}"] for j in range(6)] for i in range(int(A["bottom_nnets"]))]
        bottom = {"live": A["bottom_live"], "G": A["bottom_G"], "m1": float(A["bottom_m1"]), "nets": nets}
        return cls({"seed": int(A["seed"]), "bottom": bottom, **{p: part(p) for p in ("top", "charge", "density", "prior")}})
