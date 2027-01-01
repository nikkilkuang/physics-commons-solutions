"""Self-consistent one-loop (Hartree) approximation of (U) in d = 3 on the path r = 0, compared with the lattice (log_window.py):
   (d<g>/dl)^2 = max(0, r G + G^3 + 3 G <dg^2> - h),   <dg^2> = 1/(8 pi m),   m^2 = r + 3 G^2 + 3 <dg^2>        (G = <g>, static response, Gaussian <dg^3> = 0)
and general-d estimate of the end of the L1 window: the one-loop correction of the cubic coefficient, 18 int_q (q^2+m^2)^-3, equals one at m = sqrt(3) g."""
import numpy as np
from math import gamma, pi
from scipy.optimize import brentq
from log_window import window, mean_field, fine
mass = lambda G, r: brentq(lambda m: m*m-r-3*G*G-3/(8*pi*m), 1e-6, 50+2*abs(G))
def hartree(h, r=0.0, li=0.02):
    f = lambda G: np.sqrt(max(0.0, r*G+G**3+3*G/(8*pi*mass(G, r))-h)); g, l, out = 4/li**2, li, [[li, 4/li**2]]
    while l < 60:
        d = min(0.004*max(l, 0.5), 0.02); k1 = f(g); k2 = f(g-d*k1/2); k3 = f(g-d*k2/2); k4 = f(g-d*k3); g -= d*(k1+2*k2+2*k3+k4)/6; l += d; out.append([l, g])
        if k1 < 1e-6: break
    o = np.array(out); return np.interp(fine, o[:, 0], o[:, 1])
if __name__ == '__main__':
    import sys; m0 = mass(0, 0); print(f'mean-field A3 point, final state: m = {m0:.4f}, correlation length {1/m0:.3f} xi0, susceptibility d<g>/dh = 1/m^2 = {1/m0**2:.3f}')
    print('      h   | Hartree: B/sqrt|h|  width20  l_end  <g>_end | lattice: B/sqrt|h|  width20  l_end  <g>_end'); z = np.load(sys.argv[1]) if len(sys.argv) > 1 else None
    for h in (-3, -1, -0.5, -0.2, -0.1, -0.05, -0.02, -0.01):
        G = hartree(h); a = window(G, 0.2); t = f'{h:9.3f} | {a[0]/abs(h)**.5:12.3f} {a[2]:10.2f} {a[4]:7.2f} {G[-1]:8.4f}'
        if z is not None: M = np.interp(fine, z['grid'], z['D'][0, int(np.argmin(abs(z['hs']-h))), :, 0].mean(0)); b = window(M, 0.2); t += f' | {b[0]/abs(h)**.5:12.3f} {b[2]:10.2f} {b[4]:7.2f} {M[-1]:8.4f}'
        print(t)
    G = hartree(0.0); print('h = 0:  l =', ' '.join('%6g' % x for x in (1, 2, 3, 4, 5, 6))); print('  Hartree  ', ' '.join('%6.3f' % np.interp(x, fine, G) for x in (1, 2, 3, 4, 5, 6)), ' end of motion l = %.2f' % fine[np.where(-np.gradient(G, fine) > 1e-3)[0][-1]])
    if z is not None: M = np.interp(fine, z['grid'], z['D'][0, -1, :, 0].mean(0)); print('  lattice  ', ' '.join('%6.3f' % np.interp(x, fine, M) for x in (1, 2, 3, 4, 5, 6)), ' end of motion l = %.2f' % fine[np.where(-np.gradient(M, fine) > 1e-3)[0][-1]])
    print('  mean field', ' '.join('%6.3f' % (4/x**2) for x in (1, 2, 3, 4, 5, 6)))
    for d in (3, 4, 5, 5.5): c = 18*gamma(3-d/2)/(2*(4*pi)**(d/2)); m = c**(1/(6-d)); print(f'd={d}: 18 int (q^2+m^2)^-3 = {c:.4f} m^-(6-d), equals 1 at m = {m:.3g}, g/g0 = {m/3**.5:.3g}, l = 2 (g/g0)^-1/2 = {2/(m/3**.5)**.5:.1f}')
