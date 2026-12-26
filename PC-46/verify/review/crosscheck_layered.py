import sys, numpy as np
sys.path.insert(0, '.')
import importlib.util
spec = importlib.util.spec_from_file_location('hn', 'hartle_numeric.py'); hn = importlib.util.module_from_spec(spec); spec.loader.exec_module(hn)
P4 = 4*np.pi
def rho_t(pt):  # run's EOS in units including 4 pi
    v = (pt/5e-5)**16
    return pt + 1e-5 + (1-1e-5)*v/(1+v)
rho = lambda p: rho_t(P4*p)/P4
for rtol in (1e-10, 1e-11):
    res = hn.solve(rho, 5/P4, rtol=rtol)
    print(rtol, res)
