"""Own recomputation of all printed numbers of Section 5 (mpmath intervals) and of the closed formulas (sympy)."""
from mpmath import iv, mp, mpf
import sympy as sp
iv.dps = 30
I = iv.mpf; e = iv.exp
def lt(a, b, name): 
    ok = a.b < b.a; print('%-62s [%s] < [%s] %s' % (name, mp.nstr(a.b, 10), mp.nstr(b.a, 10), 'ok' if ok else '*** FAILS')); assert ok
kap, lam, d1, eta1, eta2, q = [I(s) for s in ('0.06', '0.616', '0.07', '0.0054', '0.0081', '0.0498')]
c, c1 = e(kap), e(d1); E3 = e(I(3)); e3 = e(-I(3)); C, C1 = I('1.0619'), I('1.0726')
lt(e3, q, 'eps'); lt(c, C, 'c'); lt(c1, C1, 'c1'); lt(lam, (1-e(-c))/c, '1'); lt(6-lam*(E3-e3), I(0), '2'); lt(2-lam*(E3+e3), I(0), '2 deriv')
lt(3*e(6-lam*(E3-e3)), eta1, '3'); lt(I(1)/3+2-lam*(E3+e3), I(0), '3 deriv'); lt(3*e(-3*I('3.3')), eta1, '4'); lt(I('0.941'), (1-e(-c*(E3-e3)))/c, '5'); lt(I('18.9'), I('0.941')*E3, '6')
lt(I(0), d1-eta1-c1*e3, '7'); lt(eta1+c1*e3**2, eta2, '8'); lt(C1*q, I('0.054'), '(5.3)')
J0, J1, J2 = I('1.6234'), I('2.7164'), I('8.8231')
lt(1/lam, J0, 'J0'); lt(1/lam**2+q/lam, J1, 'J1'); lt(2/lam**3+2*q/lam**2+q**2/lam, J2, 'J2'); m = I('0.3868'); lt(e(-1+q), m, 'eps sup F')
den = 1-eta2-C1*q
lt((C*J1+C*q/2*J2+m*eta2+C1*q**2)/den, I('3.34'), 'eps B theta'); lt((C*q+C*J0+C*q/2*J2)/den, I('2.15'), 'eps B N1'); r = I('2.0559'); lt(1+1/(1-C*q), r, '2.0559')
lt(q+r*I('3.34'), I('6.92'), 'eps N3 theta'); lt(r*I('2.15'), I('4.43'), 'eps N3 N1'); lt(q*(C+C1*I('6.92'))/(1-C1*q), I('0.45'), 'N2 theta'); lt(q*C1*I('4.43')/(1-C1*q), I('0.2501'), 'N2 N1')
lt((C*q+I('0.45')*C1*q)/(1-I('0.2501')*C1*q), I('0.079'), 'N1'); N1 = I('0.079'); lt(I('0.45')+I('0.2501')*N1, I('0.48'), 'N2'); N2 = I('0.48')
g = C*(1+q); lt(g, I('1.1148'), 'gamma'); lt(I('0.8493'), 1/g**2+q/g, 'first integral'); lt(I(21), c*(E3-e3), 'gamma V'); lt(e(-I(21))*23, I('0.0001'), 'e^-w(w+2)')
lt(C*I('0.1288')*J0+C*I('1.079')*I('0.0249')*J2, I('0.476'), 'bracket'); lt(q+N1, I('0.12881'), 'eps+N1'); lt(eta2*(m+I('3.34')+I('2.15')*N1)+q*(C*N1+C1*q*N2), I('0.038'), 'other terms'); lt(I('0.33'), I('0.849')-I('0.476')-I('0.038'), 'final')
# closed formulas
u, eps, lamS, gS, VS, w, cS = sp.symbols('u epsilon lambda gamma V w c', positive=True)
for i, f in enumerate([1/lamS, 1/lamS**2+eps/lamS, 2/lamS**3+2*eps/lamS**2+eps**2/lamS]):
    assert sp.simplify(sp.integrate((w+eps)**i*sp.exp(-lamS*w), (w, 0, sp.oo))-f) == 0
T = sp.integrate((w+eps)*sp.exp(-gS*w), (w, 0, VS)); F = 1/gS**2+eps/gS-sp.exp(-gS*VS)*(VS/gS+1/gS**2+eps/gS); assert sp.simplify(T-F) == 0
G = cS*(1+eps); D = sp.diff(1/G**2+eps/G, eps); assert sp.simplify(D-cS*(G-2)/G**3) == 0
print('closed formulas for J_i, the first integral and its derivative: ok')
