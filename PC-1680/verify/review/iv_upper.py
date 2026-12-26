"""Rigorous (mpmath.iv interval arithmetic) check that P < 0 at a point on the
seed t_hi = 0.94585054079704846321 (the run's upper bracket for t_*), and P>0 at
the same point for t_lo = ...320 (consistent with the bracket), from the raw PS
metric (reviewer's own implementation)."""
from mpmath import iv, mpf, mp
iv.dps = 60
p, q, d = 1, 2, 2

def P_iv(t, x, y):
    t = iv.mpf(t); x = iv.mpf(x); y = iv.mpf(y)
    u = 2*iv.sqrt(t)/(d*(1+t) + iv.sqrt(d**2*(1+t)**2 - 4*t))
    lam = u*(1+t); nu = u**2*t; k = 1
    H = lambda a, b: (1 + lam**2 - nu**2 + 2*lam*nu*(1-a**2)*b + 2*a*lam*(1-b**2*nu**2) + a**2*b**2*nu*(1-lam**2-nu**2))
    G = lambda a: (1-a**2)*(1+lam*a+nu*a**2)
    J = (2*k**2*(1-x**2)*(1-y**2)*lam*iv.sqrt(nu)/((x-y)*(1-nu)**2)*(1+lam**2-nu**2+2*(x+y)*lam*nu-x*y*nu*(1-lam**2-nu**2)))
    def F(a, b):
        br = (G(a)*(1-b**2)*(((1-nu)**2-lam**2)*(1+nu)+b*lam*(1-lam**2+2*nu-3*nu**2))
              + G(b)*(2*lam**2+a*lam*((1-nu)**2+lam**2)+a**2*((1-nu)**2-lam**2)*(1+nu)
                      + a**3*lam*(1-lam**2-3*nu**2+2*nu**3)-a**4*(1-nu)*nu*(-1+lam**2+nu**2)))
        return 2*k**2/((a-b)**2*(1-nu)**2)*br
    hyx, hxy = H(y, x), H(x, y)
    pre = -2*k*lam*iv.sqrt((1+nu)**2-lam**2)/hyx
    opsi = pre*(1-x**2)*y*iv.sqrt(nu)
    ophi = pre*(1+y)/(1-lam+nu)*(1+lam-nu+x**2*y*nu*(1-lam-nu)+2*nu*x*(1-y))
    w = hyx/hxy
    om = [1, ophi, opsi]
    g = [[-(w*om[a]*om[b]) for b in range(3)] for a in range(3)]
    g[1][1] -= F(x, y)/hyx; g[1][2] -= J/hyx; g[2][1] -= J/hyx; g[2][2] += F(y, x)/hyx
    # P = k^T G^{-1} k with k=(0,q,-p): use cofactors (only (1,1),(1,2),(2,2) minors needed)
    det = (g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0])
           + g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0]))
    c11 = g[0][0]*g[2][2]-g[0][2]*g[2][0]
    c22 = g[0][0]*g[1][1]-g[0][1]*g[1][0]
    c12 = -(g[0][0]*g[2][1]-g[0][1]*g[2][0])
    return (q*q*c11 + 2*q*(-p)*c12 + p*p*c22)/det

mp.dps = 60
x = iv.mpf('-0.266270940680475234471623757249'); y = iv.mpf('-2.73585043006064668335245356942')
for t in ['0.94585054079704846320', '0.94585054079704846321']:
    v = P_iv(iv.mpf(t), x, y)
    print(t, 'P in [', mp.nstr(v.a.a if hasattr(v.a,'a') else v.a, 12), ',', mp.nstr(v.b.b if hasattr(v.b,'b') else v.b, 12), ']')
