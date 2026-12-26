import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import mpmath as mp
import ps_indep as ps
mp.mp.dps = 50
ts = mp.mpf('0.94585054079704846320613924679788470')
xs = mp.mpf('-0.266270940680475234471623757249')
ys = mp.mpf('-2.73585043006064668335245356942')
# refine
f = lambda tt, xx, yy: [ps.Pfun(tt, xx, yy), mp.diff(lambda s: ps.Pfun(tt, s, yy), xx), mp.diff(lambda s: ps.Pfun(tt, xx, s), yy)]
ts, xs, ys = mp.findroot(f, (ts, xs, ys))
u, lam, nu, k = ps.params(ts)
gxx, gyy = ps.merid(xs, ys, lam, nu, k, 2)
Pxx = mp.diff(lambda s: ps.Pfun(ts, s, ys), xs, 2)
Pyy = mp.diff(lambda s: ps.Pfun(ts, xs, s), ys, 2)
Pxy = mp.diff(lambda a, b: ps.Pfun(ts, a, b), (xs, ys), (1, 1))
# orthonormal Hessian (critical point: no Christoffel correction)
sx, sy = 1/mp.sqrt(gxx), 1/mp.sqrt(gyy)
Hm = mp.matrix([[Pxx*sx*sx, Pxy*sx*sy], [Pxy*sx*sy, Pyy*sy*sy]])
ev = mp.eig(Hm)[0]
ev = sorted([mp.re(e) for e in ev])
om = [mp.sqrt(e/2) for e in ev]
print('Hessian eigenvalues (orthonormal) 2w_i^2:', [mp.nstr(e, 20) for e in ev])
print('omega_i:', [mp.nstr(o, 20) for o in om])
# L = k^sharp at the contact (frozen), S = Z/|Z|
Gm = ps.gram(xs, ys, lam, nu, k)
L = mp.inverse(Gm)*ps.kvec
print('L components (t,phi,psi):', [mp.nstr(c, 15) for c in L], ' psi/phi =', mp.nstr(L[2]/L[1], 20))
print('g(L,L) =', mp.nstr((L.T*Gm*L)[0], 5), ' g(L,Z)=', mp.nstr((L.T*Gm*ps.Zvec)[0], 5))
Zn = mp.sqrt((ps.Zvec.T*Gm*ps.Zvec)[0])
S = ps.Zvec/Zn
GLS = lambda a, b: (L.T*ps.gram(a, b, lam, nu, k)*S)[0]
GLL = lambda a, b: (L.T*ps.gram(a, b, lam, nu, k)*L)[0]
A1 = mp.diff(lambda s: GLS(s, ys), xs)/2*sx
A2 = mp.diff(lambda s: GLS(xs, s), ys)/2*sy
a = mp.sqrt(A1**2 + A2**2)
print('dG(L,L) check:', mp.nstr(mp.diff(lambda s: GLL(s, ys), xs), 5), mp.nstr(mp.diff(lambda s: GLL(xs, s), ys), 5))
print('a =', mp.nstr(a, 20))
print('identity: w1^2+w2^2 =', mp.nstr(om[0]**2+om[1]**2, 20), ' 2a^2 =', mp.nstr(2*a**2, 20))
e = om[0] + om[1]
gam = 4*a - e
print('e =', mp.nstr(e, 20), ' 2a =', mp.nstr(2*a, 20), ' gamma_* = 4a-e =', mp.nstr(gam, 20))
# slope along fixed-ratio curve at fixed (x,y), same scale k=1
b = -mp.diff(lambda tt: ps.Pfun(tt, xs, ys), ts)
print('b = -dP/dt =', mp.nstr(b, 20))
print('sigma_* = gamma_*/b =', mp.nstr(gam/b, 20), '   run: 0.552766742686 < sigma_* < 0.552766742688')
# also scale-free invariants for comparison with run's frozen-coordinate constants
print('ratios: a/b', mp.nstr(a/b, 15), ' w1/b', mp.nstr(om[0]/b, 15), ' w2/b', mp.nstr(om[1]/b, 15))
