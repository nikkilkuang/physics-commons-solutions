#!/usr/bin/env python3
"""Checks of the formulas in the short proofs of B.R (b) of carryover.md.

(b3)  a rotation invariant trace-free symmetric tensor Re(k(t^2) y^2 d(ybar)^2) has the form used in (B0.1), (B0.2);
      the same for an invariant 1-form Re(k(t^2) y d(ybar))
(b5)  Dirichlet integral of the logarithmic cut-off function
(b11) expansion of 1/(k(1/zeta)-w0) at zeta=0, and the bound 4R for examples of univalent k
(b12) the odd Kelvin reflection: C^1 across |y|=1, and its Laplacian
(b13) the kernel of Lemma B.4 is Im((1+zeta)/(1-zeta))/(2 pi)
(b14) the averaged chart at an exceptional orbit
(b15) A grad Re F = (d2 Im F, -d1 Im F) for affine maps (pointwise this is the general case)
Theorem 2.2 of arXiv:1903.11301 for affine maps, with A = sqrt(det q) q^{-1}
These checks are not part of a proof.
"""
import sympy as sp, numpy as np
bad=0
def check(name, ok):
    global bad
    bad+=not ok
    print(('PASS ' if ok else 'FAIL ')+name)

# (b3)
t=sp.symbols('t',positive=True); ph=sp.symbols('phi',real=True); k1,k2=sp.symbols('k1 k2',real=True)
dt,dp=sp.symbols('dt dphi',real=True)
y=t*sp.exp(sp.I*ph); dyb=sp.exp(-sp.I*ph)*(dt-sp.I*t*dp)
T=sp.expand(sp.simplify((k1+sp.I*k2)*y**2*dyb**2)); T=sp.expand(sp.re(sp.expand_complex(T)))
target=k1*(t**2*dt**2-t**4*dp**2)+2*k2*t**3*dt*dp
check('(b3) Re(k y^2 dybar^2) = k1 (t^2 dt^2 - t^4 dphi^2) + 2 k2 t^3 dt dphi', sp.simplify(T-target)==0)
b=2*k1; c=k2; a=-k1*t**2
check('(b3) this is a delta + b y.y + c (y.yperp + yperp.y) with a=-k1 t^2, b=2 k1, c=k2',
      sp.simplify(sp.expand(a*(dt**2+t**2*dp**2)+b*t**2*dt**2+2*c*t**3*dt*dp-target))==0)
T1=sp.re(sp.expand_complex(sp.expand((k1+sp.I*k2)*y*dyb)))
check('(b3) Re(k y dybar) = k1 t dt + k2 t^2 dphi (invariant 1-form)', sp.simplify(T1-k1*t*dt-k2*t**2*dp)==0)
f=sp.cos(t)+t**4*sp.exp(-t**2); tau=sp.symbols('tau',positive=True)
lhs=sp.diff(f,t)/(2*t); rhs=sp.integrate(sp.expand(sp.diff(f,t,2).subs(t,tau*t)),(tau,0,1))/2
check("(b3) u'(t)/2t = (1/2) int_0^1 u''(tau t) dtau, for an example", max(abs(sp.N((lhs-rhs).subs(t,sp.Rational(v,10)),30)) for v in (3,11,27))<1e-20)

# (b5)
e=sp.symbols('epsilon',positive=True); r=sp.symbols('r',positive=True)
eta=sp.log(r/e**2)/sp.log(1/e)
I=sp.integrate(2*sp.pi*r*sp.diff(eta,r)**2,(r,e**2,e))
check('(b5) Dirichlet integral of the cut-off function = 2 pi/log(1/eps)', sp.simplify(sp.expand_log(I-2*sp.pi/sp.log(1/e),force=True))==0)
check('(b5) the cut-off function is 0 at r=eps^2 and 1 at r=eps', sp.simplify(eta.subs(r,e**2))==0 and sp.simplify(sp.expand_log(eta.subs(r,e)-1,force=True))==0)

# (b11)
z,w0,b0,b1,b2=sp.symbols('zeta w0 b0 b1 b2')
g=1/(1/z+b0+b1*z+b2*z**2-w0)
ser=sp.series(g,z,0,3).removeO()
check('(b11) 1/(k(1/zeta)-w0) = zeta + O(zeta^2)', sp.simplify(ser.coeff(z,0))==0 and sp.simplify(ser.coeff(z,1)-1)==0)
th=np.linspace(0,2*np.pi,20001)
worst=0
for lam in (1.0,0.9,0.5):
    # k(Z)=Z+lam R^2/Z is univalent for |Z|>R; the complement of its image is an ellipse (a segment for lam=1)
    k=np.exp(1j*th)+lam*np.exp(-1j*th)
    worst=max(worst, max(abs(k-q).max() for q in k[::50]))
check('(b11) complement of the image of Z+lam R^2/Z: diameter/R = %.4f <= 4, equality for the segment'%worst, worst<=4+1e-9 and worst>3.999)

# (b12)
x=sp.symbols('x1:4',real=True); rr=sp.sqrt(sum(q**2 for q in x))
v=lambda X:(1-sum(q**2 for q in X))*(X[0]+2*X[1]*X[2]+X[0]**2*X[2]+sp.Rational(1,3))
inv=[q/rr**2 for q in x]
vt=-v(inv)/rr
X=sp.symbols('X1:4',real=True)
lap=sum(sp.diff(v(X),q,2) for q in X)
diff=sum(sp.diff(vt,q,2) for q in x)+lap.subs(dict(zip(X,inv)),simultaneous=True)/rr**5
pts=[(1.3,-0.4,0.7),(0.2,1.9,-0.5),(-1.1,0.8,2.2)]
check('(b12) Laplacian of the odd Kelvin reflection', max(abs(sp.N(diff.subs(dict(zip(x,map(sp.Rational,map(str,p))))),30)) for p in pts)<1e-20)
om=[(sp.Rational(3,5),0,sp.Rational(4,5)),(sp.Rational(2,3),-sp.Rational(2,3),sp.Rational(1,3))]
d=0
for p in om:
    sub=dict(zip(x,p))
    d=max([d]+[abs(sp.N((sp.diff(vt,x[i])-sp.diff(v(x),x[i])).subs(sub),30)) for i in range(3)]+[abs(sp.N((vt-v(x)).subs(sub),30))])
check('(b12) value and gradient agree on |y|=1', d<1e-20)

# (b13)
t0,a0=sp.symbols('t alpha',real=True)
zz=t0*sp.exp(-sp.I*a0)
F=(1+zz)/(1-zz)
im=lambda q: sp.im(sp.N(F.subs({t0:q[0],a0:q[1]}),30)); re=lambda q: sp.re(sp.N(F.subs({t0:q[0],a0:q[1]}),30))
ok=True
for q in [(sp.Rational(1,2),sp.Rational(7,10)),(sp.Rational(9,10),-2),(sp.Rational(1,5),3)]:
    D=1-2*q[0]*sp.cos(q[1])+q[0]**2
    ok&=abs(sp.N(im(q)/(2*sp.pi)+q[0]*sp.sin(q[1])/(sp.pi*D),30))<1e-25 and abs(sp.N(re(q)-(1-q[0]**2)/D,30))<1e-25
check('(b13) Im F/(2 pi) = -(1/pi) t sin/(1-2t cos+t^2), Re F = Poisson kernel', bool(ok))

# (b14)
p=5; lam=sp.exp(2*sp.pi*sp.I*2/p)
# a generator g: zeta -> h^{-1}(lam h(zeta)) with h(zeta)=zeta+0.3 zeta^2
h=lambda q:q+0.3*q**2; hi=lambda q:(-1+np.sqrt(1+1.2*q))/0.6
L=complex(lam); G=lambda q:hi(L*h(q))
def avg(q):
    S=0; c=q
    for j in range(p): S+=L**(-j)*c; c=G(c)
    return S
q=np.array([0.05+0.02j,-0.1j,0.12])
check('(b14) the averaged chart: g acts as multiplication by lambda', np.abs(avg(G(q))-L*avg(q)).max()<1e-14 and abs((avg(1e-6)-avg(-1e-6))/2e-6-p)<1e-8)

# Theorem 2.2 of arXiv:1903.11301, affine map F(x,y)=(m11 x+m12 y, m21 x+m22 y), q=F^*(euclidean), A=sqrt(det q) q^{-1}
m=sp.Matrix(2,2,sp.symbols('m11 m12 m21 m22',real=True)); J=m.det()
qm=m.T*m; g1,g2=sp.symbols('g1 g2',real=True); G2=sp.Matrix([g1,g2])
A=J*qm.inv()
check('Theorem 2.2 of arXiv:1903.11301 for affine maps: <A grad(u o F), grad(u o F)> = |grad u|^2 Jac F, det A = 1',
      sp.simplify(((m.T*G2).T*A*(m.T*G2))[0]-(g1**2+g2**2)*J)==0 and sp.simplify(A.det()-1)==0)
check('(b15) A grad Re F = (d2 Im F, -d1 Im F), A grad Im F = (-d2 Re F, d1 Re F) for affine F',
      sp.simplify(A*sp.Matrix([m[0,0],m[0,1]])-sp.Matrix([m[1,1],-m[1,0]]))==sp.zeros(2,1) and sp.simplify(A*sp.Matrix([m[1,0],m[1,1]])-sp.Matrix([-m[0,1],m[0,0]]))==sp.zeros(2,1))
mu=sp.simplify((A[1,1]-A[0,0]-2*sp.I*A[0,1])/(sp.eye(2)+A).det())
Fz=((m[0,0]+sp.I*m[1,0])-sp.I*(m[0,1]+sp.I*m[1,1]))/2; Fzb=((m[0,0]+sp.I*m[1,0])+sp.I*(m[0,1]+sp.I*m[1,1]))/2
val={'m11':1.3,'m12':-0.4,'m21':0.6,'m22':0.9}; sb={q:val[str(q)] for q in m}
check('its complex dilatation (1.6) is that of F', abs(complex((mu-Fzb/Fz).subs(sb)))<1e-12)
print('ALL PASS' if bad==0 else '%d FAILED'%bad)
