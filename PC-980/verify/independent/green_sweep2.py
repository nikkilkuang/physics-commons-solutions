# Copied from the review agent's scratch (a separate Claude review agent, not the solver); only change: the absolute directory on line 5 is replaced by the directory of this file.
import importlib.util, json, sys
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import green_sweep as gs
gt = gs.gt
if __name__ == '__main__':
    cases = []
    for m in json.loads(sys.argv[1]):
        thr_l = gt.shifted_lambdas(1, m, m/2.0, 60)
        lev0 = int(np.argmin(abs(thr_l - m*m)))
        for s in (1, -1):
            for lev in (0, lev0):
                for eps in (1e-3, 1e-9):
                    cases.append((s, m, m/2.0 - eps*m, lev, 'thr-super'))
                    cases.append((s, m, m/2.0 + eps*m, lev, 'thr-nonsuper'))
                cases.append((s, m, 0.02*m, lev, 'mid-super'))
                at = gs.trapping_alpha(s, m, lev)
                if at is not None:
                    cases.append((s, m, at, lev, 'trapping'))
    with Pool(4) as p:
        for res in p.imap(gs.run, cases):
            print(json.dumps(res), flush=True)
