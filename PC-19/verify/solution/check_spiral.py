"""Verify the compact cap flow, its linear transfer and small-pole spacing."""
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

s,x,y,c=sp.symbols('s x y c',real=True)
S,z,xi,rho,w=sp.symbols('S z xi rho w',positive=True)
# S_eta/S = -z y², and cos(theta) = -c on the expanding cap.
wprime=xi
xprime=(1-x*x)*wprime
xiprime=-3*z*xi-2*sp.sinh(w)
yprime=(xiprime+xi*z*y**2)/(2*S)
replacements={z:-S*c,xi:2*S*y,sp.sinh(w):x*S**2*(3-y**2)}
f=sp.Matrix([2*(1-x*x)*y,(3-y*y)*(c*y-x)])/(1+y*y)
for i,e in enumerate([xprime,yprime]):
    assert sp.factor(e.subs(replacements)/(S*(1+y*y))-f[i])==0
assert sp.simplify((rho*z*z+rho*(rho**2+xi**2/4))/(S*rho)-S*(1+xi**2/(4*S**2))).subs(rho**2,S**2-z**2).simplify()==0
J=-sp.log(1-x*x)/2-sp.log(1-y*y/3)
assert sp.simplify(sp.Matrix([J.diff(x),J.diff(y)]).dot(f)-2*c*y*y/(1+y*y))==0
A=f.jacobian((x,y)).subs({x:0,y:0}); Am=A.subs(c,-1)
Dfull=f.jacobian((x,y))
recip=1/(1+y*y)
factor=(3-y*y)*recip
diff=c*y-x
expected=sp.Matrix([[-4*x*y*recip,2*(1-x*x)*(1-y*y)*recip**2],
                    [-factor,factor*c-8*y*recip**2*diff]])
assert (Dfull-expected).applyfunc(sp.factor)==sp.zeros(2)
zx,zy=sp.symbols('z_x z_y',real=True)
axx=-4*y*recip; axy=-4*x*(1-y*y)*recip**2
ayy=-4*(1-x*x)*(3-y*y)*y*recip**3
bxy=8*y*recip**2; byy=8*(3*y*y-1)*recip**3*diff-16*y*recip**2*c
cross=sp.Matrix([[axx*zx+axy*zy,axy*zx+ayy*zy],[bxy*zy,bxy*zx+byy*zy]])
assert ((Dfull*sp.Matrix([zx,zy])).jacobian((x,y))-cross).applyfunc(sp.factor)==sp.zeros(2)
D=sp.Matrix([x,y]); assert sp.expand(sp.det(D.row_join(-Am*D)))==3*x*x+3*x*y+2*y*y
beta=sp.sqrt(15)/2
L=sp.Matrix([[beta,0],[sp.Rational(3,2),2]])
aa,bb,cc,dd=sp.symbols('a b c0 d')
transformed=sp.Matrix([[aa-3*bb/4,beta*bb/2],
                       [(2*cc+3*(aa-(dd+3*bb/4))/2)/beta,dd+3*bb/4]])
assert (L*sp.Matrix([[aa,bb],[cc,dd]])*L.inv()-transformed).applyfunc(sp.simplify)==sp.zeros(2)
assert (L*(-Am)*L.inv()).applyfunc(sp.simplify)==sp.Matrix([[sp.Rational(3,2),-beta],[beta,sp.Rational(3,2)]])
m=sp.cosh(s)**sp.Rational(3,2); V=sp.Function('V')(s)
eq=sp.diff(m*V,s,2)-3*sp.tanh(s)*sp.diff(m*V,s)+6*m*V
assert sp.simplify(sp.trigsimp(eq/m - V.diff(s,2) - beta**2*(1+1/sp.cosh(s)**2)*V))==0
assert sp.simplify(3-beta*(sp.sqrt(sp.Rational(5,2))-sp.sqrt(sp.Rational(2,5))))>0
print('D11, incoming rotation coordinates, the transfer energy and radial margin verified.')

# Independent physical-distance shooting, without the logarithmic phase coordinate.
def match(p):
    eps=p*1.e-5
    a3=-(2+4*p*p)/(36*p*p)
    b2=(1-4*p*p)/(6*p)
    def rhs(t,v):
        a,ad,b,bd=v
        return [ad,(1-ad*ad)/a-2*ad*bd/b-4*a,bd,(1-bd*bd)/b-2*ad*bd/a-4*b]
    def center(t,v):return v[1]*v[2]+v[0]*v[3]
    center.terminal=True
    center.direction=-1
    res=solve_ivp(rhs,(eps,3.2),[eps+a3*eps**3,1+3*a3*eps*eps,p+b2*eps*eps,2*b2*eps],events=center,method='DOP853',rtol=3.e-13,atol=1.e-15)
    assert res.success and len(res.y_events[0])==1
    return res.y_events[0][0][3]

brackets=[(.11,.13),(.022,.025),(.0045,.0048),(.00087,.00095),(.00017,.00019)]
roots=[brentq(match,*b,xtol=2.e-12) for b in brackets]
mp.mp.dps=55
ratio=mp.exp(-2*mp.pi/mp.sqrt(15)); ratios=np.array(roots[1:])/roots[:-1]
assert abs(ratios[-1]-float(ratio))<3.e-5
print('Independent physical-distance matches (numerical)',*[f'{r:.10g}' for r in roots])
print('Successive ratios',*[f'{r:.9g}' for r in ratios], 'limit',mp.nstr(ratio,13))
