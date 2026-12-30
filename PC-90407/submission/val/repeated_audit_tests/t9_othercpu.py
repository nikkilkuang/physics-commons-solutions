"""table retrained with the kernels of another CPU type against the submitted one: largest and rms change of the corrected pt (no S computed)"""
import sys; sys.dont_write_bytecode = True; sys.path.insert(0, "/task")
import numpy as np, dimuon as D
d = D.load_skim("/data/public/skim_trainval.npz"); a, b = (D.corrected_mass(d, D.load_json(p)) for p in ("/workspace/runs/final_c6_seed1/corrections.json", "/workspace/work/c6/audit/othercpu/out/corrections.json"))
for n, i in (("mass", 0), ("pt mu1", 1), ("pt mu2", 2)):
    r = b[i] / a[i] - 1; print(f"{n}: rms {np.sqrt(np.mean(r ** 2)):.2e}  99.9 % quantile {np.quantile(np.abs(r), .999):.2e}  largest {np.abs(r).max():.2e}")
