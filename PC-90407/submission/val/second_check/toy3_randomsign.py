"""Does the fit of the coefficient absorb the shape of the momentum spectrum? Simulated pairs with a known coefficient are fitted with the code of the submission (bsc/model.py: ZFit).
Truth: k_measured = k_true (1 + noise) - c_true(|eta|, pt_true, r, dxyErr) d, with d independent of k_true and of the noise. So c_true is the pure measurement coefficient; the momenta of the simulated pairs follow the spectrum of the data
(corrected momenta of the 35 train runs, Breit-Wigner masses, radiation tail). relPtErr follows the measured momentum as in a track fit (along the median curve), so r is not changed by the noise.
toyfit.py --code DIR --truth smooth|structure --seeds 301,302 --set key=json ... ; prints fitted / true - 1 in classes of the measured pt."""
import sys, json, argparse, copy, time
ap = argparse.ArgumentParser(); ap.add_argument("--code", required=True); ap.add_argument("--truth", default="smooth"); ap.add_argument("--seeds", default="301,302,303"); ap.add_argument("--set", nargs="*", default=[]); ap.add_argument("--jobs", type=int, default=3); ap.add_argument("--label", default=""); ap.add_argument("--json"); ap.add_argument("--key"); ap.add_argument("--rel", default="median"); ap.add_argument("--spectrum", default="data"); ap.add_argument("--slope", type=float, default=0.0); ap.add_argument("--randomsign", type=int, default=0); A = ap.parse_args()
sys.path.insert(0, "/task"); sys.path.insert(0, A.code)
import numpy as np, dimuon as D, train as TR
from bsc import model, data, lineshape
from concurrent.futures import ProcessPoolExecutor
SK = "/data/public/skim_trainval.npz"; cfg = json.load(open(A.code + "/settings.json")); _, roch = TR.load_task("/task"); split = json.load(open("/task/split.json")); TR.log = lambda s: None
for s in A.set: k, v = s.split("="); cfg["model"][k] = json.loads(v)
c = cfg["model"]; info = json.load(open("/workspace/runs/c4_rep1/train_info.json")); first = json.load(open("/workspace/runs/c4_rep1/corrections.json"))["tables"][0]
mu = data.load_declared(SK, split["train"]["runs"]); p0 = data.apply_doc(D, roch, mu); m0 = data.mass(D, mu, p0); z = data.stack(mu, (m0 > 70) & (m0 < 110), data.apply_doc(D, dict(roch, tables=[first]), mu)); ref = model.Reference(data.stack(mu, (m0 > 70) & (m0 < 110), p0), c)
base = model.Coefficient(ref, dict(c, fit_at_predicted_pt=0)); base.theta, base.h, base.lw, base.lf = np.array(info["nodes"]), np.zeros(len(info["eta_factor"])), np.array(info["ln_widening"]), np.array(info["ln_background"])
G = base.theta.reshape(base.shape).copy(); x = base.pk; w = np.array([.3, 1, 2, 3, 3, 2, .7, .2])
for a in range(G.shape[0]):                                                       # truth: parabola in ln pt through the fitted nodes, for every |eta| and r node
    for q in range(G.shape[2]): G[a, :, q] = np.polyval(np.polyfit(x, G[a, :, q], 2, w=np.sqrt(w)), x)
if A.truth == "structure": G *= np.interp(x, np.log([12, 33, 40, 47, 58, 130]), [1, 1, 1.12, 1.12, 1, 1])[None, :, None]     # a real 12 % bump at 40-47 GeV, to see that the fit can find one
truth = copy.copy(base); truth.theta = G.ravel(); KETA = np.array([1.118, 1.057, 1.088, 1.119, 1.069, 1.039, 1.079, 1.141, 1.120, 1.019, 0.951, 1.012, 0.959, 0.966, 0.830]); EK = np.array(c["resolution_abseta_edges"]); al, nn = 1.7, 1.2; Bt = nn / al - al; At = (nn / al) ** nn * np.exp(-al ** 2 / 2)
from math import erf, sqrt, pi
core = sqrt(pi / 2) * (1 + erf(al / sqrt(2))); tail = At * ((Bt + al) ** (1 - nn) - (Bt + 25) ** (1 - nn)) / (nn - 1); FT = tail / (core + tail)
k0 = z["charge"] / z["rpt"] + base.value(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"]) * z["dxybs"]; ok = np.all(k0 * z["charge"] > 0, 0) & np.all(np.abs(z["dxybs"]) < 5 * base.d_error(z["dxyErr"]), 0); ptc = z["charge"] / np.where(k0 == 0, 1, k0); mc = D.pair_mass(ptc[0], z["eta"][0], z["phi"][0], ptc[1], z["eta"][1], z["phi"][1]); ok &= (mc > 80) & (mc < 100)
Z = {k: v[:, ok] for k, v in z.items()}; ptc, mc = ptc[:, ok], mc[ok]; Z["rel_c"] = Z["relPtErr"]; N = len(mc); lmed = lambda ae, pt: ref.f(np.stack([np.clip(ae, ref.ec[0], ref.ec[-1]), np.clip(np.log(pt), ref.lp[0] - .3, ref.lp[-1] + .5)], -1))
_px = (ptc * np.cos(Z["phi"])).sum(0); _py = (ptc * np.sin(Z["phi"])).sum(0); QT = np.hypot(_px, _py); KEEP = {"data": QT > -1, "sharp": QT < 8, "hard": QT > 25}[A.spectrum]
def make(seed):
    g = np.random.default_rng(seed); mt = 91.09 + 2.4955 / 2 * np.tan(np.pi * (g.random(4 * N) - .5)); mt = mt[(mt > 60) & (mt < 130)][:N]; pt = ptc * mt / mc; ae = np.abs(Z["eta"])
    loss = np.ones((2, N)); it = g.random(N) < FT; u = g.random(N); a, b = (Bt + al) ** (1 - nn), (Bt + 25) ** (1 - nn); t = -((a + u * (b - a)) ** (1 / (1 - nn)) - Bt)
    rt = Z["relPtErr"] * np.exp(lmed(ae, pt) - lmed(ae, Z["rpt"])); wid = base.widening(np.abs(Z["dxybs"]), Z["dxyErr"]); s = KETA[model.bins(ae, EK)] * rt * wid; su = 0.5 * np.sqrt((s ** 2).sum(0)); loss[(g.random(N) < .5).astype(int), np.arange(N)] = np.where(it, np.maximum(1 + su * t, .05) ** 2, 1.0); pr = pt * loss
    d = np.abs(Z["dxybs"]) * np.where(g.random((2, N)) < .5, -1, 1); km = Z["charge"] / pr * (1 + s * g.normal(size=(2, N))) - truth.value(Z["eta"], pr, rt, Z["dxyErr"]) * d; ok = np.all(km * Z["charge"] > 0, 0); pm = np.where(ok, Z["charge"] / np.where(km == 0, 1, km), 10.); rm = {"median": lambda: rt * np.exp(lmed(ae, pm) - lmed(ae, pr)), "sigma_k": lambda: rt * pm / pr, "fixed": lambda: rt * 1.0}[A.rel]()
    m = D.pair_mass(pm[0], Z["eta"][0], Z["phi"][0], pm[1], Z["eta"][1], Z["phi"][1]); ok &= (m > 70) & (m < 110) & np.all(pm > 12, 0)
    ok &= KEEP; return {"eta": Z["eta"][:, ok], "phi": Z["phi"][:, ok], "charge": Z["charge"][:, ok], "dxyErr": Z["dxyErr"][:, ok], "dxybs": d[:, ok] * (np.where(g.random((2, int(ok.sum()))) < .5, -1, 1) if A.randomsign else 1), "relPtErr": rm[:, ok], "rpt": pm[:, ok], "pt": pm[:, ok]}, su[ok]
E = np.array([12, 25, 30, 35, 38, 41, 44, 47, 50, 54, 58, 63, 70, 85, 1000.])
def one(seed):
    q, su = make(seed); co = model.Coefficient(ref, c); co.lw, co.lf = base.lw, base.lf; fit = model.ZFit(D, q, lineshape.Shape(D.GAMMA_Z), co, roch["tables"][0]["features"][0]["edges"], c["b_eta_sd"]); fit.f = np.full(len(su), 1e-3)
    th, _ = fit.fit(su, tol=.3, log=lambda s: None); co.theta, _, co.h = fit.split(th); W = fit.sh.info(su * 91) * (q["rpt"] * q["dxybs"]) ** 2; c1, ct = (o.value(q["eta"], q["rpt"], q["relPtErr"], q["dxyErr"]) for o in (co, truth))
    cl = [(q["rpt"] >= a) & (q["rpt"] < b) for a, b in zip(E[:-1], E[1:])]; r = [(W * c1 * ct)[t].sum() / (W * ct ** 2)[t].sum() - 1 for t in cl]; al_ = (W * c1 * ct).sum() / (W * ct ** 2).sum() - 1; noise = (W * (c1 - ct) ** 2).sum() / (W * ct ** 2).sum(); return r, al_, noise, fit.p_eff, len(su), (W * c1 ** 2).sum() / (W * ct ** 2).sum()
if __name__ == "__main__":
    t0 = time.time(); seeds = [int(s) for s in A.seeds.split(",")]
    with ProcessPoolExecutor(A.jobs) as ex: R = list(ex.map(one, seeds))
    a = 100 * np.array([r[0] for r in R]); e = a.std(0, ddof=1) / len(a) ** .5 if len(a) > 1 else a[0] * 0
    print("projection of the fitted c on the true c, sample by sample:", " ".join(f"{1 + r[1]:+.3f}" for r in R), "| mean square of the fitted c relative to the true one:", " ".join(f"{r[4 + 1]:.4f}" for r in R)); print(f"{A.label or ' '.join(A.set) or 'settings.json'}; truth {A.truth}; {len(seeds)} simulated samples of {R[0][4]} pairs; effective parameters {R[0][3]:.0f}; {time.time() - t0:.0f} s\n  measured pt     " + " ".join(f"{int(x):6d}" for x in E[:-1]) + "\n  fitted/true-1 % " + " ".join(f"{x:+6.1f}" for x in a.mean(0)) + "\n  error           " + " ".join(f"{x:6.1f}" for x in e) + f"\n  all muons {100 * np.mean([r[1] for r in R]):+.1f} %; weighted mean square error {1e4 * np.mean([r[2] for r in R]):.1f}e-4 of c^2", flush=True)
    if A.json:
        import os; o = json.load(open(A.json)) if os.path.exists(A.json) else {}
        o[A.key] = dict(label=A.label, code=A.code, settings=A.set, truth=A.truth, seeds=seeds, pairs_per_sample=R[0][4], effective_parameters=R[0][3], pt_from=[float(x) for x in E], bias_percent={str(int(x)): float(v) for x, v in zip(E[:-1], a.mean(0))}, bias_error={str(int(x)): float(v) for x, v in zip(E[:-1], e)}, all_muons_percent=100 * float(np.mean([r[1] for r in R])), mean_square_error_of_c2=float(np.mean([r[2] for r in R])))
        json.dump(o, open(A.json, "w"), indent=1)
