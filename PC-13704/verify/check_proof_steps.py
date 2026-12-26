"""Exact (sympy) checks of the algebra used in the proof of the large-boundary theorem.
R(nu,eps)=P/(nu^2(nu+ia)), a=2 pi eps/b, kappa F=-(i K b/8) eps^{-3} R ; R0(nu)=R(nu,0)=3nu+6/nu-1/nu^3 ; Re(kappa F)=(Kb/8)eps^{-3} Im R."""
import sympy as sp
nu, eps, z, b, u, n, t, th, r = sp.symbols('nu epsilon zeta b u n t theta r'); t = sp.Symbol('t', nonnegative=True); th = sp.Symbol('theta', real=True); r = sp.Symbol('r', positive=True)
eps = sp.Symbol('epsilon', positive=True); b = sp.Symbol('b', positive=True); I = sp.I; pi = sp.pi
a = 2*pi*eps/b
P = (3-4*eps**2)*nu**4+4*I*a*(1-eps**2)*nu**3+6*nu**2+4*I*a*nu-1; R = P/(nu**2*(nu+I*a))
F = I*b*((3*u+4)*u*b*n**4-8*pi*I*(u+1)*n**3-6*u*b*n**2+8*pi*I*n-b)/(n**2*(u*b*n-2*pi*I))
# (i) scaling identity: kappa F = (K/(8 eps^2)) F = -(iKb/8) eps^-3 R
print('(i)   scaling identity residual:', sp.simplify(F.subs({u: -1/eps**2, n: eps*nu})/(8*eps**2) + I*b/8*eps**-3*R))
# (ii) local expansion at nu=1-eps*zeta: eps^-3 [R - 8 sqrt(1-eps^2)] = (8 pi i/b) z^2 + 4(z - z^3) + O(eps)
ser = sp.series(sp.expand(sp.together(R.subs(nu, 1-eps*z))) - 8*sp.sqrt(1-eps**2), eps, 0, 4).removeO()
co = [sp.simplify(sp.expand(ser).coeff(eps, k)) for k in range(4)]
print('(ii)  coefficients of eps^0,1,2:', co[:3], ' eps^3 - [8 pi i z^2/b + 4(z-z^3)] =', sp.simplify(co[3]-(8*pi*I*z**2/b+4*(z-z**3))))
R0 = 3*nu+6/nu-1/nu**3
im = lambda ex: sp.simplify(sp.im(sp.expand_complex(ex)))
# (iii) unit circle
print('(iii) Im R0(e^{i theta}) + 4 sin^3 theta =', sp.simplify(sp.expand_trig(im(R0.subs(nu, sp.cos(th)+I*sp.sin(th)))) + 4*sp.sin(th)**3))
# (iv) ray arg nu=-pi/6: Im R0 = -(1.5 r^4 - 3 r^2 + 1)/r^3
print('(iv)  ray -pi/6 residual:', sp.simplify(im(R0.subs(nu, r*(sp.sqrt(3)-I)/2)) + (sp.Rational(3, 2)*r**4-3*r**2+1)/r**3), '; roots r^2 =', sp.solve(sp.Rational(3, 2)*r**2-3*r+1, r))
# (v) incoming segment nu=1-t(sqrt3+i)/2, 0<=t<=1/sqrt3 ; (vi) outgoing ray nu=1+t(sqrt3-i)/2, t>=0
def numerator(v):
    vb = sp.expand(sp.conjugate(v)); m2 = sp.expand(v*vb); e = sp.expand(3*v*m2**3+6*vb*m2**2-vb**3)
    return sp.Poly(sp.expand(sp.im(sp.expand(e))), t)
inc = numerator(1-t*(sp.sqrt(3)+I)/2); out = numerator(1+t*(sp.sqrt(3)-I)/2)
print('(v)   incoming |nu|^6 Im R0 =', inc.as_expr()); print('(vi)  outgoing |nu|^6 Im R0 =', out.as_expr())
g = sp.Poly(sp.cancel(inc.as_expr()/t**3), t); cnt = sp.Poly(g.as_expr(), t).count_roots(0, 1/sp.sqrt(3)) if all(c.is_rational for c in g.all_coeffs()) else None
vals = [sp.N(g.eval(sp.Rational(k, 200)/sp.sqrt(3))) for k in range(201)]
print('      incoming/t^3 at t=0: %s, max on [0,1/sqrt3] (grid) %.4f ; outgoing/t^3 coefficients: %s' % (g.eval(0), max(vals), [sp.N(c, 5) for c in sp.Poly(sp.cancel(out.as_expr()/t**3), t).all_coeffs()]))
