"""Upper bounds on OPT (hence on ALG) for xi=t^4 and xi=t^2/2 from 1RSB/2RSB-type Parisi
measures mu = c 1_[q,1) (reviewer's own code). P(mu) >= OPT >= ALG >= C_K must hold."""
import numpy as np
from scipy.optimize import minimize
z, w = np.polynomial.hermite_e.hermegauss(161); w = w / w.sum()
def P1(c, q, V, xi2t):   # mu = c on [q,1)
    s2 = V(1) - V(q); s1 = V(q)
    x = np.sqrt(s1) * z
    inner = np.array([np.log(w @ np.exp(c * np.abs(xx + np.sqrt(s2) * z) - c*np.abs(xx) - c*np.sqrt(s2)*2)) / c + np.abs(xx) + 2*np.sqrt(s2) for xx in x])
    from scipy.integrate import quad
    pen = 0.5 * c * quad(lambda t: t * xi2t(t), q, 1)[0]
    return w @ inner - pen
for name, V, xi2 in (("t^4", lambda t: 4*t**3, lambda t: 12*t**2), ("t^2/2", lambda t: t, lambda t: 1.0)):
    best = min((minimize(lambda p: P1(abs(p[0]) + 1e-9, min(max(p[1], 0), 0.999), V, xi2), [c0, q0], method="Nelder-Mead",
                         options={"xatol": 1e-8, "fatol": 1e-11}) for c0 in (1, 2, 4) for q0 in (0.0, 0.3, 0.6)), key=lambda r: r.fun)
    print(f"xi={name}: 1RSB-type upper bound on OPT = {best.fun:.5f} at c={abs(best.x[0]):.4f}, q={min(max(best.x[1],0),0.999):.4f}")
print("spherical bound int sqrt(xi'') for t^4:", np.sqrt(12)/2)
