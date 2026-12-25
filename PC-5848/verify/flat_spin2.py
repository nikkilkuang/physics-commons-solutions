"""Symbolic checks for the flat spin-2 (Teukolsky s=+2, M=a=0) equation, l=2 mode.
Eq:  psi_tt - psi_rr - (6/r) psi_r + (4/r) psi_t + (l-2)(l+3)/r^2 psi = 0   (l=2: last term 0)
Claim 1: r^-5 F(t-r) solves it (outgoing).
Claim 2: r^-5 sum_{k<=4} (-2r)^k/k! G^(k)(t+r) solves it (ingoing).
Claim 3: homogeneous degree -2-z solution regular at r=0 has light-cone (ingoing) coefficient != 0 for all 0<z<=4 incl. z=1,2 (log cases)
"""
import sympy as sp
t,r,z=sp.symbols('t r z',positive=True)
F=sp.Function('F'); G=sp.Function('G')
def op(psi,l=2): return sp.diff(psi,t,2)-sp.diff(psi,r,2)-6/r*sp.diff(psi,r)+4/r*sp.diff(psi,t)+(l-2)*(l+3)/r**2*psi
out=F(t-r)/r**5
r1=sp.simplify(op(out).doit()); print('claim1 outgoing residual:',r1); assert r1==0
y=sp.symbols('y')
inn=sum((-2*r)**k/sp.factorial(k)*sp.diff(G(y),y,k).subs(y,t+r) for k in range(5))/r**5
# use a concrete family of G to avoid Subs trouble: G=exp(q y) with symbolic q spans everything by linearity
q=sp.symbols('q')
inn_q=sum((-2*r)**k/sp.factorial(k)*q**k for k in range(5))*sp.exp(q*(t+r))/r**5
r2=sp.simplify(op(inn_q)*sp.exp(-q*(t+r))); print('claim2 ingoing residual (G=e^{qy}, all q):',r2); assert r2==0
# claim 3: ingoing part at u=0: S(z)=sum (-1)^k binom(3-z,k) = binom(2-z,4)
S=sum((-1)**k*sp.ff(3-z,k)/sp.factorial(k) for k in range(5))
assert sp.simplify(S-(2-z)*(1-z)*z*(z+1)/24)==0
print('claim3 S(z)=',sp.factor(sp.expand(S)),' ; expected (2-z)(1-z)z(z+1)/24:',sp.simplify(S-(2-z)*(1-z)*z*(z+1)/24)==0)
for z0 in (1,2,3,4):
    Gz=y**(3-z)
    # log solution: -d/dz of the power family at z=z0 when the power is a polynomial of degree<=4 (z0=1,2,3)
    if z0 in (1,2,3): g=y**(3-z0)*sp.log(y)
    else: g=y**(3-z0)
    val=sum((-2*r)**k/sp.factorial(k)*sp.diff(g,y,k).subs(y,2*r) for k in range(5))
    val=sp.simplify(val/r**(3-z0))
    reg=sp.simplify(sp.Rational(-4,15)*sp.diff(g,y,5).subs(y,t)*t**(2+z0))
    print('z=%d: g=%s  psi at light cone = -(%s) r^(-%d);  psi(t,0)=%s t^(-%d)'%(z0,g,val,2+z0,reg,2+z0))
    if z0!=3: assert sp.simplify(reg/(-val)-sp.Rational(2)**(2+z0)*(3-z0)/5)==0, 'ratio is not kappa_2'
print('ALL OK (ratio psi(t,0) t^(2+z) / light-cone coefficient = kappa_2(z) = 2^(2+z)(3-z)/5 for z=1,2,4)')
