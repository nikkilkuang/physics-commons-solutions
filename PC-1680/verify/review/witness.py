import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import mpmath as mp
import ps_indep as ps
mp.mp.dps = 60
t0 = mp.mpf(104)/105
u, lam, nu, k = ps.params(t0)
print('u^2 =', mp.nstr(u**2, 30), ' 14/195 =', mp.nstr(mp.mpf(14)/195, 30), ' sqrt(nu)=', mp.nstr(mp.sqrt(nu), 30))
y = -mp.mpf(3)/(4*u)
P = ps.Pfun(t0, mp.mpf(0), y)
print('P(x=0,uy=-3/4) at k=1:', mp.nstr(P, 40))
print('claimed -7539873341/34570224960 =', mp.nstr(-mp.mpf(7539873341)/34570224960, 40))
print('diff', mp.nstr(P + mp.mpf(7539873341)/34570224960, 5))
# axis x=-1 regularity too
for xx in [-1 + mp.mpf(10)**-14]:
    y0 = mp.mpf(-1) - (1/u - 1)/3
    f = lambda x_: mp.sqrt(ps.gram(x_, y0, lam, nu, k)[2, 2])
    gxx, _ = ps.merid(xx, y0, lam, nu, k, 2)
    print('x=-1 axis ratio', mp.nstr(mp.diff(f, xx)**2/gxx, 15))
# positive seed t=3/5: scan P on a grid (log-spaced near boundaries)
t1 = mp.mpf(3)/5
u1, l1, n1, _ = ps.params(t1)
print('t=3/5: u^2=', mp.nstr(u1**2, 20), ' (claimed 1/15)')
mn = None
import itertools
xs = [mp.cos(mp.pi*(i+0.5)/80) for i in range(80)]
ys = [-1 - (1/u1-1)*mp.sin(mp.pi/2*(j+0.5)/80)**2 for j in range(80)]
for x_ in xs:
    for y_ in ys:
        v = ps.Pfun(t1, x_, y_)
        if mn is None or v < mn[0]:
            mn = (v, x_, y_)
print('t=3/5 grid min P (k=1):', [mp.nstr(v, 8) for v in mn])
