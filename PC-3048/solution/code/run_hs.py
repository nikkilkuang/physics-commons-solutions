"""A2 benchmark: Percus-Yevick hard spheres. Compare with arXiv:2512.13092, arXiv:1305.4136, issue #12785."""
import numpy as np, sys, time
from mct3d import *
from scipy.optimize import brentq
M, h = int(sys.argv[1]), float(sys.argv[2]); t0 = time.time()
def fE(phi, f0=None):
    m = MCT(SquareWell(phi), M, h); f, it = m.solve_f(f0, tol=1e-12, itmax=4000); return m, f, it
# critical point: bordered Newton, minimise sigma(s) -> sigma = 0 and dsigma/ds = 0
phi = 0.5162
m, f, it = fE(phi)
def refine(phi, f):
    for k in range(30):
        m = MCT(SquareWell(phi), M, h); cr = m.critical(f); a, b = cr['a'], cr['b']
        # reduced equation: move along critical direction until E = 1 (bordered), read sigma
        w = b*0+a/(1-f); ell = b/(1-f)
        g = lambda s: m.bordered(f+s*(1-f)*a, s, ell, f, w)
        ss = np.array([-2, -1, 0, 1, 2])*0.01; sg = []; fs = []
        for s in ss:
            ff, sig = g(s); sg.append(sig); fs.append(ff)
        p = np.polyfit(ss, sg, 4); dp = np.polyder(p); r = np.roots(dp); r = r[np.abs(r.imag) < 1e-9].real; s0 = r[np.argmin(np.abs(r))]
        f, sig = g(s0); cr = m.critical(f)
        e = 1e-5; dF = (MCT(SquareWell(phi*(1+e)), M, h).F(f)-MCT(SquareWell(phi*(1-e)), M, h).F(f))/(2*e)
        C0 = cr['b']@((1-f)*dF)                                   # d sigma / d ln phi
        dphi = phi*(cr['b']@((1-f)*(sig*w)))/C0                   # residual sign: f/(1-f) - F = sig w  => sigma_phys = -sig..
        phi += dphi
        if abs(dphi) < 1e-12: break
    return phi, f, m, cr, C0
phi, f, m, cr, C0 = refine(phi, f)
G = m.gradient(f, cr); nz = m.comparison(f, cr, C0)
lam = cr['lam']; g = np.sqrt(C0/(1-lam))
print(f"M={M} h={h} kmax={m.q[-1]:.1f}: phi_c={phi:.8f} E={cr['E']:.10f} lambda={lam:.5f} C0=dsigma/dlnn={C0:.4f} g=sqrt(C0/(1-lam))={g:.4f}")
print(f"   Gamma={G:.5f}  xi0=sqrt(Gamma/(2 g (1-lam)))={np.sqrt(G/(2*g*(1-lam))):.4f}")
print(f"   S(0)={nz['S0']:.6f} f(0)={nz['f0']:.6f} Fc(0)={nz['Fc0']:.6f} mu={nz['mu']:.6f}  dsdn(full)={nz['dsdn']:.5f} dsdn(fixed c)={nz['dsdn_fixc']:.5f}")
print(f"   for comparison: (dsigma/dn at fixed c)^2 n Fc(0) = {nz['D_fixc']:.5g}; formula of 2512.13092, mu^2 n Fc(0) = {nz['D_ljs']:.4g}   [{time.time()-t0:.1f}s]")
