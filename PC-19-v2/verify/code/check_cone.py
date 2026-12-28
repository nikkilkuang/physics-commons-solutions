"""Symbolic checks for solution.md 2.6: the cone and the sine-cone satisfy (2.1), the coefficients (2.7), and the exponents of rotationally symmetric perturbations of the cone.  Exit code 1 if a residual is not 0."""
import sympy as sp, sys
m,l,t=sp.symbols('m l t',positive=True); e,x=sp.symbols('e x'); bad=[]
def zero(n,z): z=sp.simplify(z); print('  %s: %s'%(n,z)); bad.extend([n] if z!=0 else [])
def r(a,b,lam):
    ap,bp=sp.diff(a,t),sp.diff(b,t); return -l*(l+1)/a**2-4*(m+1)/m*(1-ap**2)/a**2+8*(m+1)*ap*bp/(a*b)-2*(m+1)*bp**2/b**2+(4*m+2)*lam/m
def ode(a,b,lam):
    ap,bp,app,bpp=sp.diff(a,t),sp.diff(b,t),sp.diff(a,t,2),sp.diff(b,t,2); return [bpp/b-((m-1)*(1-bp**2)/b**2-2*ap*bp/(a*b)-lam),app/a-((1-ap**2)/a**2-m*ap*bp/(a*b)-lam),-2*app/a-m*bpp/b-lam]
al,be=1/sp.sqrt(m+1),sp.sqrt((m-1)/(m+1))
for n,f,lam in (('cone',t,0),('sine-cone, lambda=m+2',sp.sin(t),m+2)):
    for i,z in enumerate(ode(al*f,be*f,lam)): zero('(2.1) eq. %d on the %s'%(i+1,n),z)
zero('(2.7) cone: t^2 r + (m+1)(l-1)(l+2)',t**2*r(al*t,be*t,0)+(m+1)*(l-1)*(l+2)); zero('(2.7) cone: t p - (m+2)',t*(m/t+2/t)-(m+2))
zero('(2.7) sine-cone: r + (m+1)(l-1)(l+2)/sin^2 + 2m',r(al*sp.sin(t),be*sp.sin(t),m+2)+(m+1)*(l-1)*(l+2)/sp.sin(t)**2+2*m)
# rotationally symmetric perturbations of the cone: a=al t(1+e A t^x), b=be t(1+e B t^x)
A,B=sp.symbols('A B'); a=al*t*(1+e*A*t**x); b=be*t*(1+e*B*t**x); L=[sp.expand(sp.simplify(sp.diff(z,e).subs(e,0)*t**2/t**x)) for z in ode(a,b,0)]
M=sp.Matrix([[z.coeff(A),z.coeff(B)] for z in L]); g=x**2+(m+1)*x+2*(m+1)
for i,j in ((0,1),(0,2),(1,2)): d=sp.factor(M.extract([i,j],[0,1]).det()); q,rem=sp.div(sp.Poly(sp.expand(d),x),sp.Poly(sp.expand(g*(x+1)),x)); zero('radial mode: minor %d%d is divisible by (x+1)(x^2+(m+1)x+2(m+1))'%(i+1,j+1),rem.as_expr())
print('  discriminant of x^2+(m+1)x+2(m+1):',sp.factor((m+1)**2-8*(m+1)),'  (x=-1 is the shift of t)')
print('ALL ZERO' if not bad else 'NONZERO: %s'%bad); sys.exit(bool(bad))
