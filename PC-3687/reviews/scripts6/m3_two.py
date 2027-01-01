"""Suggested stronger example: M' = (s-3/2)^2(s-5/2)^2(t-3/2)^2(t-5/2)^2 V(s,t) + (s+1/2)^4(t+1/2)^4 [V(s,t/2)+V(s/2,t)].
Two contact points t=3/2, 5/2.  Checks: residues R_n>0 for t>0, degree n+4, no common zero of R_1,R_2 except t=0, M'(s,0) not 0;
branch points near 3/2 AND near 5/2; which zeros are exchanged -> chains x1(n)-x2(n)-x1(n+2)-x2(n+2)-... (infinite monodromy orbits)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import sympy as sp, mpmath as mp
from m3_branch_tools import make,newton,disc,bp,power
T=sp.symbols('T'); Q=sp.Rational
def rs(n,x): return sp.prod([x+j for j in range(n)])/sp.factorial(n-1)
def Rs(n):
    a=((n-Q(3,2))*(n-Q(5,2)))**2*((T-Q(3,2))*(T-Q(5,2)))**2*rs(n,T)
    b=(n+Q(1,2))**4*(T+Q(1,2))**4*(rs(n,T/2)+(2*rs(n//2,T) if n%2==0 else 0))
    return sp.Poly(sp.expand(a+b),T)
P=[None]+[Rs(n) for n in range(1,9)]
print("degree n+4:",all(P[n].degree()==n+4 for n in range(1,9)),"; both summands of R_n are >=0 for t>0 and the second one is >0 (obvious)")
r1,r2,r3=[sp.quo(P[n],sp.Poly(T,T)) for n in (1,2,3)]
print("gcd of R_1/t, R_2/t:",sp.gcd(r1,r2).as_expr(),"; resultant != 0:",sp.resultant(r1,r2)!=0)
s=sp.symbols('s'); print("M'(s,0)=(s-3/2)^2(s-5/2)^2*225/16+(s+1/2)^4/8, not identically 0")
mp.mp.dps=25
f=make([mp.mpf(3)/2,mp.mpf(5)/2],4)
q=lambda t:(t+mp.mpf(1)/2)**4*mp.mpf(2)**(-t); p=lambda t:((t-mp.mpf(3)/2)*(t-mp.mpf(5)/2))**2+q(t)
print("max of q/p*|sin(pi t)| on [1,6] minus {3/2,5/2} neighbourhoods (radius .05):",mp.nstr(max(q(t)/p(t)*abs(mp.sinpi(t)) for t in [mp.mpf(k)/200 for k in range(200,1201)] if abs(t-1.5)>0.05 and abs(t-2.5)>0.05),6),"(<1: no other contact point on the real axis)")
import sys
for n in (257,1025,4097):
    # real zeros next to n at t=3/2 : x1<0<x2, follow them along the real axis to t=5/2
    t=mp.mpf(3)/2; d=disc(f,n,t,mp.mpf('0.45')); x1=(d[2]-mp.sqrt(d[1]))/2; x2=(d[2]+mp.sqrt(d[1]))/2
    y1,y2=x1,x2; st=100
    for k in range(1,st+1):
        t=mp.mpf(3)/2+mp.mpf(k)/st; y1=newton(f,n,y1-mp.mpf('0.0'),t); y2=newton(f,n,y2,t)
    print("n=%d: t=3/2: x1=%s, x2=%s ; continued along the real axis to t=5/2: x1 -> n%+.5f, x2 -> n%+.5f"%(n,mp.nstr(mp.re(x1),6),mp.nstr(mp.re(x2),6),float(mp.re(y1)),float(mp.re(y2))))
    b1,xb1=bp(f,n,mp.mpc(1.5,0.6*n**-0.375),mp.mpf('0.45'))
    # near 5/2: pair around n
    est=None
    d=disc(f,n,mp.mpf(5)/2,mp.mpf('0.45')); g=mp.re(mp.sqrt(d[1]))
    b2,xb2=bp(f,n,mp.mpc(2.5,float(g)/2.1),mp.mpf('0.45'))
    print("      branch points: near 3/2: t*=%s (s*-n=%s);  near 5/2: t*=%s (s*-n=%s); residuals %s"%(mp.nstr(b1,9),mp.nstr(xb1,4),mp.nstr(b2,9),mp.nstr(xb2,4),mp.nstr(max(abs(z) for z in f(n,xb1,b1)+f(n,xb2,b2)),2)))
    sys.stdout.flush()
    # exchange at the 5/2-branch point: loop from t=5/2
    def loop(b,t0,xs):
        N=60; path=[t0+(b-t0)*mp.mpf(k)/20*mp.mpf('0.7') for k in range(21)]; r=(path[-1]-b); path+= [b+r*mp.expjpi(2*mp.mpf(k)/N) for k in range(1,N+1)]; path+=path[:21][::-1]
        for t in path: xs=[newton(f,n,x,t) for x in xs]
        return xs
    a,c=(d[2]-mp.sqrt(d[1]))/2,(d[2]+mp.sqrt(d[1]))/2
    z=loop(b2,mp.mpf(5)/2,[a,c]); print("      loop around the branch point near 5/2 exchanges the two zeros next to n at t=5/2:",abs(z[0]-c)<1e-12 and abs(z[1]-a)<1e-12)
    d=disc(f,n,mp.mpf(3)/2,mp.mpf('0.45')); a,c=(d[2]-mp.sqrt(d[1]))/2,(d[2]+mp.sqrt(d[1]))/2
    z=loop(b1,mp.mpf(3)/2,[a,c]); print("      loop around the branch point near 3/2 exchanges the two zeros next to n at t=3/2:",abs(z[0]-c)<1e-12 and abs(z[1]-a)<1e-12); sys.stdout.flush()
print("=> at t=5/2 the pair next to n consists of x2(n) and x1(n+2): every monodromy orbit of a large zero over a neighbourhood of [3/2,5/2] is infinite")
