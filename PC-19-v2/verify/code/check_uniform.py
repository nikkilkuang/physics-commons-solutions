"""Symbolic checks for solution.md 2.6 (phase space, cone as a fixed point, monotone quantity W), 2.7 Claim A (i) (the bracket) and 2.8 ((2.14), (2.15)).  Every residual must be 0; exit code 1 otherwise.
Background: g=dt^2+a^2 gamma, u=b, mu=m-1, real m>1; (2.1)."""
import sympy as sp, sys
t,m,lam=sp.symbols('t m lambda',positive=True); a,b=sp.Function('a',positive=True)(t),sp.Function('b',positive=True)(t); A,B,Ap,Bp=sp.symbols('A B Ap Bp'); bad=[]
ap,bp=sp.diff(a,t),sp.diff(b,t); bpp=b*((m-1)*(1-bp**2)/b**2-2*ap*bp/(a*b)-lam); app=a*((1-ap**2)/a**2-m*ap*bp/(a*b)-lam)
def bg(x):
    for _ in range(3): x=x.subs({sp.diff(a,t,3):sp.diff(app,t),sp.diff(b,t,3):sp.diff(bpp,t)}).doit().subs({sp.diff(a,t,2):app,sp.diff(b,t,2):bpp}).doit()
    return x
con=sp.expand(-2*app/a-m*bpp/b-lam); L=sp.solve(con.subs({ap:Ap,bp:Bp}).subs({a:A,b:B}),lam)[0]
def red(x): return sp.factor(sp.simplify(sp.together(bg(x).subs({ap:Ap,bp:Bp}).subs({a:A,b:B})).subs(lam,L)))
def zero(n,x): x=sp.simplify(x); print('  %s: %s'%(n,x)); bad.extend([n] if x!=0 else [])
zero('(2.14) first integral',red(2*(1-ap**2)/a**2+m*(m-1)*(1-bp**2)/b**2-4*m*ap*bp/(a*b)-(m+1)*lam))
k=lam/(m+2); F=bp**2+k*b**2-1
zero("(2.15) F=b'^2+lam b^2/(m+2)-1: F''+(2a'/a+(m-2)b'/b)F'-2(m-1)F/b^2 = 2[(b''+k b)^2+2(a'b'/a+k b)^2+(m-1)F^2/b^2]",red(sp.diff(F,t,2)+(2*ap/a+(m-2)*bp/b)*sp.diff(F,t)-2*(m-1)*F/b**2-2*((bpp+k*b)**2+2*(ap*bp/a+k*b)**2+(m-1)*F**2/b**2)))
# (2.6) phase space: d/ds=b d/dt, p=a'b/a, q=b', r=b/a, Lam=lam b^2
p,q,r=ap*b/a,bp,b/a; La=lam*b**2
zero("p' ",red(b*sp.diff(p,t)-(-p**2+(m+1)*p*q-m*(m-1)*(1-q**2)/2+(m-1)*La/2))); zero("q' ",red(b*sp.diff(q,t)-((m-1)*(1-q**2)-2*p*q-La))); zero("Lam' ",red(b*sp.diff(La,t)-2*q*La)); zero("r^2 ",red(r**2-(p**2+2*m*p*q-m*(m-1)*(1-q**2)/2+(m+1)*La/2)))
P,Q,Z,x=sp.symbols('P Q Z x'); be=sp.sqrt((m-1)/(m+1)); V=sp.Matrix([-P**2+(m+1)*P*Q-m*(m-1)*(1-Q**2)/2+(m-1)*Z/2,(m-1)*(1-Q**2)-2*P*Q-Z,2*Q*Z]); pt={P:be,Q:be,Z:0}
for i in range(3): zero('cone is a fixed point, component %d'%(i+1),V[i].subs(pt))
J=V.jacobian([P,Q,Z]).subs(pt); zero('characteristic polynomial at the cone - (x-2 be)(x^2+(m+1) be x+2(m+1) be^2)',sp.expand(J.charpoly(x).as_expr()-(x-2*be)*(x**2+(m+1)*be*x+2*(m+1)*be**2)))
# Lyapunov quantity W=v^{1/N} xi, v=a^2 b^m, N=m+2, xi=2a'/a+m b'/b:  W'=-v^{1/N}(|L0|^2+lam), |L0|^2=2(a'/a)^2+m(b'/b)^2-xi^2/N
N=m+2; xi=2*ap/a+m*bp/b; zero("xi'=-|L|^2-lam",red(sp.diff(xi,t)+2*(ap/a)**2+m*(bp/b)**2+lam)); zero("v'/v=xi",sp.simplify(sp.diff(2*sp.log(a)+m*sp.log(b),t)-xi)); zero('xi^2-|L|^2 = 2/a^2+m(m-1)/b^2-(m+1)lam... constraint',red(xi**2-2*(ap/a)**2-m*(bp/b)**2-2/a**2-m*(m-1)/b**2+(m+1)*lam)); zero('|L0|^2 = (2m/N)(a\'/a-b\'/b)^2',sp.simplify(2*(ap/a)**2+m*(bp/b)**2-xi**2/N-2*m/N*(ap/a-bp/b)**2))
# polar Killing field of degree 1, xi=c Y d_t + xi1 grad Y: needs a a''-a'^2+1=0; on the cone and the sine-cone this fails
al=1/sp.sqrt(m+1); print('  a a\'\'-a\'^2+1 on the cone:',sp.simplify(0-al**2+1),'  on the sine-cone:',sp.simplify((al*sp.sin(t))*sp.diff(al*sp.sin(t),t,2)-sp.diff(al*sp.sin(t),t)**2+1),' (both must be nonzero)')
if sp.simplify(1-al**2)==0: bad.append('flat cone')
print('ALL ZERO' if not bad else 'NONZERO: %s'%bad); sys.exit(bool(bad))
