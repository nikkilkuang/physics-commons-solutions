"""growth rate of the scheme itself for very small time steps (all eigenvalues of the step map)"""
import numpy as np
from stepmap import mode, step_map
md = mode(2, 3, "HCG")
for h in (0.005, 0.01, 0.02, 0.05, 0.1, 0.5):
    w = np.linalg.eigvals(step_map(md, h)); print(f"m=2 J=3 HCG h={h}: largest net growth rate of the scheme {np.log(np.abs(w).max()) / h:+.3e}/M", flush=True)
