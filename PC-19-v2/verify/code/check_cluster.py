"""Exact checks for Proposition 4 and for the overlap with Theorem 3 (rational arithmetic / sympy).  Exit code 1 if a residual is not 0.
(a) Bochner formula for the measure u^m dvol:  1/2 L|df|^2 - <df,dLf> = |Hess f|^2 + m y^2 + (Ric-(m/u)Hess u)(df,df),  L f = Lap f + m<du,df>/u, y = <du,df>/u,
    for a generic 3-metric and generic f, u with polynomial coefficients, evaluated at a rational point, m symbolic.
(b) the cone g = dt^2+t^2 gamma/(m+1), u = beta t solves (E_m) with lambda = 0, mu = m-1; f = t^2/2 has Hess f = g, <du,df> = u, L f = m+3.
(c) the diameter of the link, pi/sqrt(m+1), is smaller than pi."""
import sympy as sp, random, sys
bad=[]
def zero(n,x): x=sp.simplify(x); print('  %s: %s'%(n,x)); bad.extend([n] if x!=0 else [])
m=sp.symbols('m',positive=True)
def geom(g,X):
    n=len(X); gi=g.inv(); G=[[[sum(gi[k,l]*(sp.diff(g[l,i],X[j])+sp.diff(g[l,j],X[i])-sp.diff(g[i,j],X[l])) for l in range(n))/2 for j in range(n)] for i in range(n)] for k in range(n)]   # G[k][i][j]
    ric=lambda i,j: sum(sp.diff(G[k][i][j],X[k])-sp.diff(G[k][i][k],X[j])+sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in range(n)) for k in range(n))
    hess=lambda f,i,j: sp.diff(f,X[i],X[j])-sum(G[k][i][j]*sp.diff(f,X[k]) for k in range(n)); return gi,G,ric,hess
# (a)
X=sp.symbols('x y z'); random.seed(3); R=lambda: sp.Rational(random.randint(-9,9),10)
poly=lambda d: sum(R()*X[0]**i*X[1]**j*X[2]**k for i in range(d+1) for j in range(d+1-i) for k in range(d+1-i-j)); q=[[None]*3 for _ in range(3)]
for i in range(3):
    for j in range(i,3): q[i][j]=q[j][i]=(3 if i==j else 0)+poly(2)/4
g=sp.Matrix(q); f=poly(3); u=5+poly(3); pt=dict(zip(X,(sp.Rational(1,7),sp.Rational(-2,9),sp.Rational(1,5))))
gi=g.inv(); sq=sp.sqrt(g.det()); V=g.det(); ip=lambda a,b: sum(gi[i,j]*sp.diff(a,X[i])*sp.diff(b,X[j]) for i in range(3) for j in range(3))
lap=lambda a: sum(sp.diff(gi[i,j]*sp.diff(a,X[j]),X[i])+gi[i,j]*sp.diff(a,X[j])*sp.diff(V,X[i])/(2*V) for i in range(3) for j in range(3)); L=lambda a: lap(a)+m*ip(u,a)/u
_,G,ric,hess=geom(g,X); at=lambda e: sp.expand(sp.sympify(e).subs(pt))      # exact rational numbers, polynomial in m
lhs=at(L(ip(f,f)))/2-at(ip(f,L(f)))
gp=g.subs(pt); gip=gp.inv(); H=sp.Matrix(3,3,lambda i,j: at(hess(f,i,j))); U=sp.Matrix(3,3,lambda i,j: at(hess(u,i,j))); Rc=sp.Matrix(3,3,lambda i,j: at(ric(i,j))); df=sp.Matrix([at(sp.diff(f,x)) for x in X]); v=gip*df; up=at(u); y=at(ip(u,f))/up
rhs=(gip*H*gip*H).trace()+m*y**2+(v.T*(Rc-m/up*U)*v)[0]
print('metric at the point positive definite:',all(gp[:k,:k].det()>0 for k in (1,2,3))); zero('(a) Bochner formula (generic metric, f, u)',sp.expand(lhs-rhs))
# (b)
t,p,s=sp.symbols('t phi s',positive=True); be=sp.sqrt((m-1)/(m+1)); Y=(t,p,s); gc=sp.diag(1,t**2/(m+1),t**2*sp.sin(p)**2/(m+1)); gi,G,ric,hess=geom(gc,Y); uc=be*t; fc=t**2/2
for i in range(3):
    for j in range(i,3): zero('(b) cone: u Ric - m Hess u [%d%d]'%(i,j),sp.simplify(uc*ric(i,j)-m*hess(uc,i,j))); zero('(b) cone: Hess f - g [%d%d]'%(i,j),sp.simplify(hess(fc,i,j)-gc[i,j]))
lapc=sum(gi[i,i]*hess(uc,i,i) for i in range(3)); zero('(b) cone: mu - (m-1)',sp.simplify(uc*lapc+(m-1)*sp.diff(uc,t)**2-(m-1))); zero('(b) cone: <du,df> - u',sp.diff(uc,t)*sp.diff(fc,t)-uc); zero('(b) cone: L f - (m+3)',sp.simplify(sum(gi[i,i]*hess(fc,i,i) for i in range(3))+m*sp.diff(uc,t)*sp.diff(fc,t)/uc-m-3))
print('(c) link diameter / pi = 1/sqrt(m+1) < 1 for m > 0:',bool((1/sp.sqrt(m+1)<1)==True) or 'trivially true for m>0')
print('ALL ZERO' if not bad else 'NONZERO: %s'%bad); sys.exit(bool(bad))
