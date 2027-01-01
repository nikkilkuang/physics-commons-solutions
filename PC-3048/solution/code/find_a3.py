"""Locate the A3 singularity of the square-well system at fixed well width and compute the couplings of the A3 equation.
Reduced equation from the bordered system:  sig(s) = -sigma + r s + mu2 s^2 + mu3 s^3 + ... ,  s = sum a* phi_hat.
usage: find_a3.py delta closure M h phi0 u0 [out.npz]"""
import numpy as np, sys, time, json
from mct3d import *
def reduced(m, f, cr, smax=0.04, n=7, deg=5):
    a, b = cr['a'], cr['b']; w = a/(1-f); ell = b/(1-f)
    ss = np.linspace(-smax, smax, n); sg = np.zeros(n); fs = [None]*n
    mid = n//2; ff = f.copy()
    for rng in (range(mid, n), range(mid-1, -1, -1)):
        ff = f.copy() if fs[mid] is None else fs[mid].copy(); prev = ss[mid] if fs[mid] is not None else 0.0
        for i in rng:
            ff, sg[i] = m.bordered(ff+(ss[i]-prev)*(1-f)*a, ss[i], ell, f, w); fs[i] = ff; prev = ss[i]
    return np.polyfit(ss, sg, deg)[::-1], (w, ell)
def locate(delta, closure, M, h, phi, u, f=None, verbose=True):
    mk = lambda p, v: MCT(SquareWell(p, v, delta, closure), M, h)
    m = mk(phi, u)
    if f is None: f, it = m.solve_f(tol=1e-7, itmax=6000)
    for k in range(25):
        cr = m.critical(f); c, (w, ell) = reduced(m, f, cr)
        ep, eu = 1e-4*phi, 1e-3*u
        dp = (reduced(mk(phi+ep, u), f, cr)[0]-reduced(mk(phi-ep, u), f, cr)[0])/(2*ep)
        du = (reduced(mk(phi, u+eu), f, cr)[0]-reduced(mk(phi, u-eu), f, cr)[0])/(2*eu)
        # want c0=c1=c2=0 after shift s0 and parameter change x: Newton on (s0, dphi, du)
        x = np.zeros(3)
        for it in range(50):
            s0 = x[0]; cc = c+dp*x[1]+du*x[2]; P = np.polynomial.Polynomial(cc); D = [P(s0), P.deriv(1)(s0), P.deriv(2)(s0)]
            Jm = np.array([[P.deriv(j+1)(s0), np.polynomial.Polynomial(dp).deriv(j)(s0) if j else np.polynomial.Polynomial(dp)(s0),
                            np.polynomial.Polynomial(du).deriv(j)(s0) if j else np.polynomial.Polynomial(du)(s0)] for j in range(3)])
            step = np.linalg.solve(Jm, -np.array(D)); x += step
            if np.max(np.abs(step)) < 1e-14: break
        lim = min(1.0, 0.03/abs(x[0]) if x[0] else 1, 0.01/abs(x[1]) if x[1] else 1, 0.4/abs(x[2]) if x[2] else 1); x *= lim
        phi += x[1]; u += x[2]; m = mk(phi, u)
        f, sig = m.bordered(f+x[0]*(1-f)*cr['a'], x[0], ell, f, w)
        if verbose: print(f"  it {k}: phi={phi:.7f} u={u:.6f} step={x}  sig={sig:.2e} c={c[:4]}", flush=True)
        if np.max(np.abs(x)) < 1e-9: break
    cr = m.critical(f); c, _ = reduced(m, f, cr)
    return phi, u, m, f, cr, c, mk
if __name__ == '__main__':
    delta, closure, M, h, phi, u = float(sys.argv[1]), sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
    t0 = time.time(); phi, u, m, f, cr, c, mk = locate(delta, closure, M, h, phi, u)
    b = cr['b']; e = 1e-5
    dF_phi = (mk(phi*(1+e), u).F(f)-mk(phi*(1-e), u).F(f))/(2*e); dF_u = (mk(phi, u*(1+e)).F(f)-mk(phi, u*(1-e)).F(f))/(2*e)
    C_n, C_u = b@((1-f)*dF_phi), b@((1-f)*dF_u)
    G = m.gradient(f, cr); nz = m.comparison(f, cr, C_n)
    print(f"A3: delta={delta} {closure} M={M} h={h}: phi={phi:.6f} u0/kT={u:.5f}  E={cr['E']:.9f} lambda={cr['lam']:.7f}")
    print(f"  mu3(formula)={cr['mu3']:.5f}  zeta={cr['zeta']:.5f}  | reduced-equation fit: c0={c[0]:.1e} c1={c[1]:.1e} c2={c[2]:.1e} c3={c[3]:.5f}")
    print(f"  Gamma={G:.6f}  dsigma/dln n={C_n:.4f}  dsigma/dln u={C_u:.4f}")
    print("  q -> 0 and comparison values (mct3d.comparison):", {k: float(f'{v:.6g}') for k, v in nz.items()}, f" [{time.time()-t0:.0f}s]")
    i7 = np.argmin(abs(m.q-7.0)); print("  K_q = X_q/a_q at q=%.1f: %.3f ; at 57.4: %.4f ; at 172.2: %.3f" % (m.q[i7], cr['X'][i7]/cr['a'][i7], (cr['X']/cr['a'])[np.argmin(abs(m.q-57.4))], (cr['X']/cr['a'])[min(M-1, np.argmin(abs(m.q-172.2)))]))
    if len(sys.argv) > 7:
        np.savez(sys.argv[7], q=m.q, S=m.S, c=m.c, f=f, a=cr['a'], b=b, X=cr['X'], phi=phi, u=u, delta=delta, lam=cr['lam'], mu3=cr['mu3'], zeta=cr['zeta'], Gamma=G, C_n=C_n, C_u=C_u, **nz)
