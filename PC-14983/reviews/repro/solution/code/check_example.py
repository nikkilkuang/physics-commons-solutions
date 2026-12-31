#!/usr/bin/env python3
"""Exact check of the explicit family of section 6.3: closed form of the curve T, invariant parabolas, zero 1-jets, residues. (few seconds)"""
import sympy as sp
x,y,D=sp.symbols('x y delta',positive=True); al=sp.symbols('a1:13')
P=8*y**2-19*x**2*y+9*x**4+al[0]+al[1]*x+al[2]*y
Q=26*x*y**2-30*x**3*y+al[3]+al[4]*x+al[5]*x**2+al[6]*x**3+al[7]*x**4+al[8]*y+al[9]*x*y+al[10]*x**2*y+al[11]*y**2
c=(0,1,3); l=(3,1,4); L=8; k=sp.Rational(-18,19)*D            # y-shift; p=(-sqrt(delta),-k), q=(sqrt(delta),-k)
z=x**2-D; Y=y+k; f=[Y-ci*z for ci in c]
P0=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
Q0=sp.expand(sum(c[i]*sp.diff(z,x)*l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
eqs=sp.Poly(sp.expand(P-P0),x,y).coeffs()+sp.Poly(sp.expand(Q-Q0),x,y).coeffs()
sol=sp.solve(eqs,al,dict=True); assert len(sol)==1; sol=sol[0]
T=[sp.factor(sol.get(a,a)) for a in al]; print('curve T (delta=(d/2)^2>0): alpha =',T); assert all(a not in t.free_symbols for t in T for a in al)
Pt,Qt=[sp.expand(e.subs(sol)) for e in (P,Q)]
s=sp.sqrt(D)
for x0 in (-s,s):
    for e in (Pt,Qt,sp.diff(Pt,x),sp.diff(Pt,y),sp.diff(Qt,x),sp.diff(Qt,y)): assert sp.simplify(e.subs({x:x0,y:-k}))==0
    # quadratic part = sum l_i prod_{j!=i} m_j * J grad m_i with m_i = (y+k) - c_i*2*x0*(x-x0)
    u,v=sp.symbols('u v'); q=[sp.expand(sum(sp.binomial(2,j)*sp.diff(e,x,2-j,y,j).subs({x:x0,y:-k})*u**(2-j)*v**j for j in range(3))/2) for e in (Pt,Qt)]
    m=[v-2*ci*x0*u for ci in c]
    r=[sp.expand(sum(l[i]*sp.prod([m[j] for j in range(3) if j!=i])*g(m[i]) for i in range(3))) for g in (lambda w: sp.diff(w,v),lambda w:-sp.diff(w,u))]
    assert all(sp.simplify(a-b)==0 for a,b in zip(q,r))
print('PASS  zero 1-jets at p,q; quadratic parts have residues exactly',l)
for ci in c:
    g=Y-ci*z; assert sp.rem(sp.Poly(sp.expand(sp.diff(g,x)*Pt+sp.diff(g,y)*Qt),y),sp.Poly(g,y)).is_zero
print('PASS  the three parabolas y =',sp.simplify(-k),'+ c_i (x^2-delta) are invariant')
rest=sp.factor(sp.resultant(Pt,Qt,y)); print('Res_y(P,Q) =',rest)
roots=sp.roots(sp.Poly(sp.cancel(rest/(x**2-D)**4),x)); print('x-coordinates of the other two singular points:',roots)
