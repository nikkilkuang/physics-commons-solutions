"""Real pairs (46 train+validation runs, as in the final training), the sign of every dxybs thrown with a coin, coefficient fitted with the committed code (bsc/model.py).
Printed: projection of the fitted c on the submitted smooth c (1 = the same, 0 = nothing) and its mean square relative to it. By symmetry the projection must average to zero over coins. No S, no table."""
import sys, os, json, time
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "TRAIN_THREADS"): os.environ[v] = "1"
sys.dont_write_bytecode = True; C = "/workspace/work/audit2/clean/code"; sys.path.insert(0, "/task"); sys.path.insert(0, C)
import numpy as np, dimuon as D, train as TR
from bsc import model, data, lineshape
from concurrent.futures import ProcessPoolExecutor
TR.log = lambda s: None; cfg = json.load(open(C + "/settings.json")); c = cfg["model"]; _, roch = TR.load_task("/task"); split = json.load(open("/task/split.json")); mu = data.load_declared("/data/public/skim_trainval.npz", split["train"]["runs"] + split["validation"]["runs"])
p0 = data.apply_doc(D, roch, mu); m0 = data.mass(D, mu, p0); z = data.stack(mu, (m0 > cfg["z_set"][0]) & (m0 < cfg["z_set"][1]), p0); ref = model.Reference(z, c)
def coefficient(info): o = model.Coefficient(ref, c); o.theta, o.h, o.lw, o.lf = (np.array(info[k]) for k in ("nodes", "eta_factor", "ln_widening", "ln_background")); return o
final = coefficient(json.load(open("/workspace/runs/final_c5_seed1/train_info.json"))); z = {k: v[:, np.all(np.abs(z["dxybs"]) < c["fit_max_pull"] * final.d_error(z["dxyErr"]), 0)] for k, v in z.items()}
K = np.array([1.103, 1.071, 1.095, 1.107, 1.059, 1.036, 1.089, 1.127, 1.128, 1.010, .961, 1.016, .967, .968, .841]); E = np.array(c["resolution_abseta_edges"]); su = .5 * np.sqrt(((K[model.bins(np.abs(z["eta"]), E)] * z["relPtErr"] * final.widening(np.abs(z["dxybs"]), z["dxyErr"])) ** 2).sum(0)); sh = lineshape.Shape(D.GAMMA_Z)
W = sh.info(su * 91) * (z["rpt"] * z["dxybs"]) ** 2; cf = final.value(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"]); full = (W * cf ** 2).sum()
def compare(o): v = o.value(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"]); return (W * v * cf).sum() / full, (W * v * v).sum() / full
def one(seed):
    q = dict(z); s = 1 if seed == 0 else np.where(np.random.default_rng(seed).random(z["dxybs"].shape) < .5, -1, 1); q["dxybs"] = z["dxybs"] * s; o = model.Coefficient(ref, c); o.lw, o.lf = final.lw, final.lf; f = model.ZFit(D, q, sh, o, roch["tables"][0]["features"][0]["edges"], c["b_eta_sd"]); th, _ = f.fit(su, tol=.3, log=lambda s: None); o.theta, _, o.h = f.split(th); return (seed,) + compare(o) + (f.p_eff,)
if __name__ == "__main__":
    t = time.time(); print(f"{len(su)} pairs; placebo training of run.sh (coin seed 99, complete training): projection %+.4f, mean square %.4f" % compare(coefficient(json.load(open("/workspace/work/audit2/placebo_training/out/train_info.json")))), flush=True)
    with ProcessPoolExecutor(7) as ex: R = list(ex.map(one, [int(x) for x in sys.argv[1].split(",")]))
    for r in R: print("seed %d%s: projection %+.4f  mean square %.4f  effective parameters %.0f" % (r[0], " (true signs)" if r[0] == 0 else "", r[1], r[2], r[3]))
    a = np.array([r[1] for r in R if r[0]]); print(f"random signs: mean projection {a.mean():+.4f} +- {a.std(ddof=1) / len(a) ** .5:.4f}, spread {a.std(ddof=1):.4f}; mean square {np.mean([r[2] for r in R if r[0]]):.4f}; {time.time() - t:.0f} s")
