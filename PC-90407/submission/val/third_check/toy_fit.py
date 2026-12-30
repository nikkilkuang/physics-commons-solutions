"""Own simulation (third check), step 2: the shipped fit (train.fit_model of the fresh clone) on a toy skim, with the muons placed at their own corrected pt (the code as it is), or, for comparison,
at the true pt or the measured pt. usage: toy_fit.py TOY.npz corrected|true|measured OUT.npz [lambda_pt]"""
import sys, json, copy, numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, "/tmp/audit3/clone"); import train; from bsc import model, data, lineshape
toy, how, out = sys.argv[1:4]; cfg = json.load(open("/tmp/audit3/clone/settings.json")); T = np.load(toy.replace(".npz", "_truth.npz"))
if len(sys.argv) > 4: cfg["model"]["lambda"][1] = float(sys.argv[4])
split = json.load(open("/task/split.json")); runs = sorted(split["train"]["runs"] + split["validation"]["runs"]); D, roch = train.load_task("/task")
mu, pt, m, z = train.prepare(D, roch, toy, runs, cfg); sel = (m > 70) & (m < 110); z["tpt"], z["ctrue"], z["csingle"] = T["tpt"][:, sel], T["ctrue"][:, sel], T["csingle"][:, sel]
ok = z["tpt"][0] > 0; z = {k: v[:, ok] for k, v in z.items()}                  # the few pairs outside the generated set (moved into the window by the copy) are left out
if how != "corrected":
    def place(self, th=None):
        z, coef, q = self.z, self.coef, self.q; pt = z["tpt"] if how == "true" else z["rpt"]
        s, i, n = coef.d_error(z["dxyErr"]), model.bins(np.abs(z["eta"]), coef.ref.edges), len(coef.ref.edges) - 1
        v = coef.scale(z["rpt"], z["relPtErr"], z["dxyErr"]) * pt; self.odd = np.bincount(i.ravel(), (v * q * z["dxybs"]).ravel(), minlength=n) / np.bincount(i.ravel(), (v * s).ravel(), minlength=n)
        self.nodes = [(j, w * (z["dxybs"] - q * s * self.odd[i])) for j, w in coef.design(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"], pt)]
    model.ZFit.place = place
coef, first, shape = train.fit_model(D, z, cfg, roch)
c = coef.value(z["eta"], z["rpt"], z["relPtErr"], z["dxyErr"]); ct = coef.value(z["eta"], z["tpt"], z["relPtErr"], z["dxyErr"], z["tpt"])
np.savez(out, c=c, theta=coef.theta, h=coef.h, b=coef.b, **{k: z[k] for k in ("eta", "tpt", "rpt", "relPtErr", "dxyErr", "dxybs", "ctrue", "csingle", "charge", "phi")})
