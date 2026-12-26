import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import mpmath as mp
import ps_indep as ps
mp.mp.dps = 50
t = mp.mpf(104)/105; u, lam, nu, k = ps.params(t)
x, y = mp.mpf(0), -mp.mpf(3)/(4*u)
Lam = 2*k**2*ps.H(x, y, lam, nu)/((x-y)**2*(1-nu)**2)
print('Lambda*P =', mp.nstr(Lam*ps.Pfun(t, x, y), 40))
print('claimed  =', mp.nstr(-mp.mpf(2775073)/40303575, 40))
