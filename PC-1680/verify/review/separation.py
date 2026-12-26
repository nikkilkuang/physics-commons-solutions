import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import mpmath as mp, random
import ps_indep as ps
mp.mp.dps = 40
p, q = 1, 2
def V(t, x, y):
    u, lam, nu, k = ps.params(t)
    a0, b0 = -p, q
    al = lambda z: nu*(1-z**2)*(-(1+lam**2)-nu*(1-nu)+lam*z*(2-3*nu)-(1-lam**2)*z**2)
    be = lambda z: (1+lam**2+lam*z*(1+(1-nu)**2)-nu*z**2*(2*lam**2+nu*(1-nu))
                    -lam*nu**2*z**3*(3-2*nu)-nu**2*z**4*(1-lam**2+nu*(1-nu)))
    ga = lambda z: lam*mp.sqrt(nu)*(1-z**2)*(lam-(1-nu**2)*z-lam*nu*z**2)
    G = lambda z: ps.G(z, lam, nu)
    Vx = (be(x)*a0**2+2*ga(x)*a0*b0-al(x)*b0**2)/((1-nu)**2*G(x))
    Vy = (al(y)*a0**2-2*ga(y)*a0*b0-be(y)*b0**2)/((1-nu)**2*G(y))
    return Vx, Vy
random.seed(1)
worst = 0
for t in [mp.mpf(3)/5, mp.mpf(104)/105, mp.mpf('0.9458505')]:
    u, lam, nu, k = ps.params(t)
    for _ in range(5):
        x = mp.mpf(random.uniform(-0.99, 0.99)); y = -1 - (1/u-1)*mp.mpf(random.uniform(0.01, 0.99))
        Lam = 2*k**2*ps.H(x, y, lam, nu)/((x-y)**2*(1-nu)**2)
        lhs = Lam*ps.Pfun(t, x, y); vx, vy = V(t, x, y)
        worst = max(worst, abs(lhs-(vx+vy))/abs(lhs))
print('max relative error of Lambda*P = Vx+Vy over 15 random points:', mp.nstr(worst, 5))
# min of separated potential at t=3/5: min Vx + min Vy
t = mp.mpf(3)/5; u = ps.params(t)[0]
vxmin = min(V(t, mp.cos(mp.pi*(i+.5)/4000), -2)[0] for i in range(4000))
vymin = min(V(t, 0, -1-(1/u-1)*mp.sin(mp.pi/2*(j+.5)/4000)**2)[1] for j in range(4000))
print('t=3/5: min Vx ~', mp.nstr(vxmin, 10), ' min Vy ~', mp.nstr(vymin, 10), ' sum ~', mp.nstr(vxmin+vymin, 10), ' (claim > 1/20)')
