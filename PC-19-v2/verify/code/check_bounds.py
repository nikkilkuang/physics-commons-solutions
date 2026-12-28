"""Symbolic checks of the curvature bound used in Theorem 1 (general real m).  Every residual is asserted to be exactly 0; exit code 1 otherwise.
(a) static bound: N=a sin(theta) on D={(t,theta)}, metric h=dt^2+a^2 dtheta^2, weight b^m:
    P=|dN|^2+lam N^2/(m+2) satisfies  Lap_b P - <d ln N,dP> = 2|Hess N + lam N/(m+2) h|^2 + 2m (<dN,db>/b + lam N/(m+2))^2 >= 0,
    P=1 where N=0, hence a'^2+lam a^2/(m+2) <= 1.
(b) K=(1-a'^2)/a^2, k=-a''/a: K' = 2(a'/a)(k-K), k+K = lam + m a'b'/(ab), and K''=-2k(k-K) where a'=0."""
import sympy as sp
t,th=sp.symbols('t theta'); m,lam=sp.symbols('m lambda',positive=True); a,b=sp.Function('a')(t),sp.Function('b')(t)
d=sp.diff; app=a*((1-d(a,t)**2)/a**2-m*d(a,t)*d(b,t)/(a*b)-lam); bpp=b*((m-1)*(1-d(b,t)**2)/b**2-2*d(a,t)*d(b,t)/(a*b)-lam)
con=-2*app/a-m*bpp/b-lam; A,B,Ap,Bp=sp.symbols('A B Ap Bp')
def red(x):
    for _ in range(3): x=x.subs({d(a,t,3):d(app,t),d(b,t,3):d(bpp,t)}).doit().subs({d(a,t,2):app,d(b,t,2):bpp}).doit()
    s={d(a,t):Ap,d(b,t):Bp}; s2={a:A,b:B}; c=con.subs(s).subs(s2); L=sp.solve(c,lam)[0]
    return sp.simplify(sp.simplify(x).subs(s).subs(s2).subs(lam,L))
N=a*sp.sin(th); g=lambda f,k: d(f,t)*d(k,t)+d(f,th)*d(k,th)/a**2
lap=lambda f: d(f,t,2)+d(a,t)/a*d(f,t)+d(f,th,2)/a**2+m*d(b,t)/b*d(f,t)
P=g(N,N)+lam*N**2/(m+2); H11=d(N,t,2); H12=d(N,t,th)/a-d(a,t)/a**2*d(N,th); H22=d(N,th,2)/a**2+d(a,t)/a*d(N,t); s=lam*N/(m+2)
rhs=2*((H11+s)**2+2*H12**2+(H22+s)**2)+2*m*(d(N,t)*d(b,t)/b+s)**2
BAD=[]
def zero(name,x):
    x=sp.simplify(x); print(name,x,flush=True); BAD.extend([name] if x!=0 else [])
zero('(a) identity for P, residual:',red(lap(P)-g(sp.log(N),P)-rhs)); zero('    Lap_b N + lam N =',red(lap(N)+lam*N)); zero("    P-1 - sin^2(theta)(a'^2-1+lam a^2/(m+2)) =",sp.factor(sp.simplify(P-1-sp.sin(th)**2*(d(a,t)**2-1+lam*a**2/(m+2)))))
K=(1-d(a,t)**2)/a**2; k=-app/a
B3=(sp.simplify(d(K,t).subs(d(a,t,2),app)-2*d(a,t)/a*(k-K)),red(k+K-lam-m*d(a,t)*d(b,t)/(a*b)), sp.simplify((d(d(K,t).subs(d(a,t,2),app),t).subs(d(a,t,2),app).subs(d(b,t,2),bpp).doit()).subs(d(a,t),0)+2*(k*(k-K)).subs(d(a,t),0)))
for i,z in enumerate(B3): zero('(b%d) residual:'%(i+1),z)
# lower bounds for L_l y/y at l=2
x=sp.symbols('x',positive=True); f=(6+2/m)*x-lam*(m+1)/m
zero('l=2 bound with K>=lam/(m+2) minus lam(3-m)/(m+2):',f.subs(x,lam/(m+2))-lam*(3-m)/(m+2)); zero('l=2 value at K=lam/2 minus 2 lam:',f.subs(x,lam/2)-2*lam)
print('ALL ZERO' if not BAD else 'NONZERO: %s'%BAD); import sys; sys.exit(bool(BAD))
