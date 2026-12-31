# checks of the algebra used in solution/T3 (sympy where possible, mpmath otherwise)
import sympy as sp, random, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mpmath import mp, mpf, diff, log
import mpmath as M
mp.dps=40
from firstorder import Ball
# (a) A'(s) = -G_0 (d=2), +G_0 (d=3);  C'(s) = c*K_1^-  with c>0 independent of s,lambda
random.seed(1)
for d in (2,3):
    cs=[]; e=0
    for _ in range(6):
        l=mpf(random.uniform(.05,3)); s=mpf(random.uniform(.5,20)); B=Ball(d,s,l)
        A1=diff(lambda t:Ball(d,t,l).A(),s); C1=diff(lambda t:Ball(d,t,l).C(),s)
        e=max(e,abs(A1/B.G(0)-(-1 if d==2 else 1))); cs.append(C1/B.Km(1))
    print('d=%d (a) max|A\'/(+-G0)-1| = %s ; C\'/K1^- = %s'%(d,M.nstr(e,3),[M.nstr(c,12) for c in cs]))
# (b) multiplier identity (3.4): (mu_n/s^{n+p+1}) G_n = lambda F - eta Y_0 d_n/s^2
    e=0
    for _ in range(6):
        l=mpf(random.uniform(.05,3)); s=mpf(random.uniform(.5,20)); B=Ball(d,s,l); n=random.randint(0,12); Y0=l*B.dn(0)*B.F()
        e=max(e,abs(B.mu(n)/s**(n+d-1)*B.G(n)/(l*B.F()-(l-1)*Y0*B.dn(n)/s**2)-1))
    print('d=%d (b) %s'%(d,M.nstr(e,3)))
# (c) limits (3.3) at a matched radius, C and A as in the text; error should decrease like 1/n
    l,s=mpf('0.13'),mpf('7.3'); B=Ball(d,s,l); A,C=B.A(),B.C(); Y0=1 if d==2 else -A/s
    for n in (200,400,800):
        U=B.Km(n)/B.G(n-1); V=B.Kp(n)/B.G(n+1); u=(2*s**2) if d==2 else -(2*s**3-C)/A; v=(-2*C/s**2) if d==2 else 3*C/(A*s**2)
        print('d=%d (c) n=%d U/u-1=%s V/v-1=%s'%(d,n,M.nstr(U/u-1,4),M.nstr(V/v-1,4)))
# (d) relations (3.8) for two radii with equal potentials
x,y,C,l,L=sp.symbols('x y C l L',positive=True)
psi=lambda t: (2/(t+C)-(1-l)/t)/l**2          # + (1/2) log t
# psi(x)+log(x)/2=psi(y)+log(y)/2  <=> (y-x)/(2L)=psi(x)-psi(y) with L=(y-x)/log(y/x)
mu=lambda t: 2*t/(t+C)
print('(d2)',sp.simplify((psi(x)-psi(y))/(y-x)*l**2*x*y*2-(mu(x)*mu(y)-2*(1-l))))
H=lambda s: 1/s-(3/(s**3+C)-2*(1-l)/s**3)/l**2
mu3=lambda s: 3*s**3/(s**3+C)
Lam=x**2*y**2/(x**2+x*y+y**2)
print('(d3)',sp.simplify((H(x)-H(y))*l**2*x**3*y**3/(y**3-x**3) - (l**2*Lam-(mu3(x)*mu3(y)/3-2*(1-l)))))
# (e) lower bound identity d=3: 3 y2 (y3-y1) = l^2(Lam23-Lam12) with y=mu/3, and y3-y1=y3(1-y1)(1-s1^3/s3^3)
yy=lambda s: s**3/(s**3+C)
print('(e)',sp.simplify(yy(y)-yy(x)-yy(y)*(1-yy(x))*(1-x**3/y**3)))
# (f) small-s limit of f_N (Lemma 3.4)
s,N=sp.symbols('s N',positive=True)
for d in (2,3):
    p=d-2; d0=-s**2/d; lam=1+s**2/(d0*N); f=lam*s**2-(lam-1)*(lam*1*(N+1)+N+1+p)
    print('d=%d (f)'%d,sp.factor(sp.limit(f,s,0)),' expected',sp.factor(sp.Integer(d)*(2*N**2-d)/N**2))
# (g) cubic for critical points of psi (d=2): sum of roots
t=sp.symbols('t'); num=sp.expand(sp.numer(sp.together(sp.diff(sp.log(t)/2+psi(t),t)*2*l**2*t**2*(t+C)**2)))
P=sp.Poly(sp.simplify(num),t); print('(g)',[sp.factor(c) for c in P.all_coeffs()])
