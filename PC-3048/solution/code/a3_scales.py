"""Further couplings at the square-well A3 point found by find_a3.py: the three contributions to mu3, the linear coefficient mu1 as a
function of the control parameters, and the crossover scales of the A3 equation in d = 3 for the noise strength (2.6).      usage: a3_scales.py ../data/a3_msa_d03.npz"""
import sys, numpy as np
from mct3d import *
z = np.load(sys.argv[1]); phi, u, delta = float(z['phi']), float(z['u']), float(z['delta']); M = len(z['q']); h = z['q'][1]-z['q'][0]
mk = lambda p, v: MCT(SquareWell(p, v, delta, 'MSA'), M, h); m = mk(phi, u); f, a, b, X = z['f'], z['a'], z['b'], z['X']
A2 = lambda x, y, mm=m: (1-f)*mm.F((1-f)*x, (1-f)*y); A1 = (1-f)[:, None]*m.jac(f)*(1-f)[None, :]
print(f"A3 point phi={phi:.6f} u0/kT={u:.5f};  max|f/(1-f)-F|={np.max(np.abs(f/(1-f)-m.F(f))):.1e}  |A1 a - a|={np.max(np.abs(A1@a-a)):.1e}  |a* A1 - a*|={np.max(np.abs(b@A1-b)):.1e}  sum a*a={b@a:.8f} sum a*a^2={b@a**2:.8f}")
c1, c2, c3 = b@a**3, 2*b@(a*X), -2*b@A2(a, X); print(f"mu3: sum a* a^3 = {c1:.5f}, 2 sum a* a X = {c2:.5f}, -2 sum a* A2[a,X] = {c3:.5f}; total {c1+c2+c3:.5f}")
# linear coefficient: control parameter p -> p + dp.  delta^2 solvability: phi2 = X g^2 + Y dp', Y = R[sigma_k - sigma a_k]; mu1 = -a*.dA1.a - 2 a*.A2[a,Y] + 2 a*.(aY)
Rsolve = np.linalg.inv(np.eye(M)-A1+np.outer(a, b))
def lin(mp, mm, dp):
    sk = (1-f)*(mp.F(f)-mm.F(f))/dp; s = b@sk; Y = Rsolve@(sk-s*a); Y = Y-a*(b@Y)
    dA1a = (1-f)*2*(mp.F(f, (1-f)*a)-mm.F(f, (1-f)*a))/dp; return s, -(b@dA1a)-2*b@A2(a, Y)+2*b@(a*Y)
e = 1e-5; sn, rn = lin(mk(phi*(1+e), u), mk(phi*(1-e), u), 2*e); su, ru = lin(mk(phi, u*(1+e)), mk(phi, u*(1-e)), 2*e)
print(f"d sigma/d ln n = {sn:.5f}, d sigma/d ln u = {su:.5f};   d mu1/d ln n = {rn:.5f}, d mu1/d ln u = {ru:.5f}   (mu1 = coefficient of g)")
J = np.array([[sn, su], [rn, ru]]); print("  determinant of d(sigma,mu1)/d(ln n, ln u) =", np.linalg.det(J))
mu3, Gam = c1+c2+c3, float(z['Gamma']); d = 3
n = 6*phi/np.pi; D = (sn/n)**2*n*float(z['S0'])+0.00074302            # (2.6); the second term (hard modes) is the output of noise_strength.py
for name in ('noise strength (2.6)',):
    g0 = (D*mu3**((d-4)/2)*Gam**(-d/2))**(1/(6-d)); xi0 = np.sqrt(Gam/mu3)/g0; l0 = np.sqrt(np.pi**2/6/(mu3*g0)); sg = mu3*g0**3
    x = np.linalg.solve(J, [0.0, mu3*g0**2])
    print(f"{name}: Dsig2={D:.4g} g0={g0:.4f} sigma_G={sg:.4g} xi0={xi0:.3f} l0={l0:.3f}  (d ln n for sigma=sigma_G: {sg/sn:.3g})  unit of r along sigma=0: d ln n={x[0]:.3g}, d ln u={x[1]:.3g}")
    print("  state points (change of ln n and ln u from the MCT singularity, linear):")
    for s, r in ((-0.1, 0.0), (-0.0160, -0.65), (-0.12, -0.65), (-0.2, -0.65)): x = np.linalg.solve(J, [s*sg, r*mu3*g0**2]); print(f"    sigma = {s:g} sigma_G, mu1 = {r:g} mu3 g0^2: d ln n = {x[0]:+.3f}, d ln u = {x[1]:+.3f}")
    print(f"    sigma = -0.1 sigma_G by density alone: d ln n = {-0.1*sg/sn:+.3f}, which changes mu1 by {rn*(-0.1*sg/sn)/(mu3*g0**2):+.2f} mu3 g0^2")
