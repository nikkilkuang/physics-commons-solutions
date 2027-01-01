# algebra of 2.16 and of Lemma 2.13(b) with symbols
import sympy as sp
t,vr=sp.symbols('t varrho',positive=True)
l=sp.integrate(4*(3*t-sp.Symbol('q')),(sp.Symbol('q'),0,vr)); print('l =',sp.expand(l),' l(3t) =',sp.expand(l.subs(vr,3*t)))
# mass of w^4 delta with w = 1-e + a/|y| in the coordinates x=(1-e)^2 y
e,a,x=sp.symbols('e a x',positive=True)
w=(1-e+a*(1-e)**2/x)/(1-e); print('w/(1-e) = 1 + m/(2|x|), m =',sp.simplify(2*x*(sp.expand(w)-1)))
# worst case of the curvature inequality in W_j : -8 L t r + w (2 t rho - C7 t^2 chi) + 8 C7 t^2 chi with rho>=10 L r, 1/2<=w<=1
L,r,C7,ch,ww,k=sp.symbols('L r C7 chi w k',nonnegative=True)
expr=-8*L*t*r+ww*(2*t*(10*L*r+k)-C7*t**2*ch)+8*C7*t**2*ch
print('at w=1/2:',sp.expand(expr.subs(ww,sp.Rational(1,2))),' | d/dw =',sp.factor(sp.diff(expr,ww)))
print('at w=1  :',sp.expand(expr.subs(ww,1)))
