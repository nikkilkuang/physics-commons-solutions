# independent symbolic checks of formulas in B.R (a),(b)
import sympy as sp
mr, mi = sp.symbols('mr mi', real=True)
mu = mr + sp.I*mi
a2 = mr**2+mi**2
absm = lambda z: sp.expand(sp.re(sp.expand(z*sp.conjugate(z))))
A = sp.Matrix([[absm(1-mu), -2*mi],[-2*mi, absm(1+mu)]])/(1-a2)
print('det A (1.8) =', sp.simplify(A.det()))
mu16 = sp.simplify((A[1,1]-A[0,0]-2*sp.I*A[0,1])/((sp.eye(2)+A).det()))
print('(1.6)(A from (1.8)) - mu =', sp.simplify(mu16-mu))
# metric for which F with F_zbar = mu F_z is conformal: |dz+mu dzbar|^2
dx, dy = sp.symbols('dx dy', real=True)
w = (dx+sp.I*dy)+mu*(dx-sp.I*dy)
q = sp.expand(sp.re(sp.expand(w))**2+sp.im(sp.expand(w))**2)
Q = sp.Matrix([[q.coeff(dx,2), q.coeff(dx,1).coeff(dy,1)/2],[q.coeff(dx,1).coeff(dy,1)/2, q.coeff(dy,2)]])
print('Q/(1-|mu|^2) - A^-1 =', sp.simplify(Q/(1-a2)-A.inv()))
print('sqrt(det Q) Q^-1 - A =', sp.simplify((1-a2)*Q.inv()-A), ' detQ-(1-|mu|^2)^2 =', sp.simplify(Q.det()-(1-a2)**2))
# mu of metric with matrix A (Wikipedia, isothermal coordinates)
E,F,G = A[0,0],A[0,1],A[1,1]
muA = sp.simplify((E-G+2*sp.I*F)/(E+G+2))
print('mu(metric A)+mu =', sp.simplify(muA+mu))
# b13 kernel
t, psi = sp.symbols('t psi', positive=True)
z = t*sp.exp(-sp.I*psi)
K = (1+z)/(1-z)
import random, cmath, math
for _ in range(3):
    tt, pp = random.uniform(0.05,0.95), random.uniform(-3,3)
    zz = tt*cmath.exp(-1j*pp); k=(1+zz)/(1-zz)
    d = 1-2*tt*math.cos(pp)+tt**2
    print('b13', k.imag/(2*math.pi)+tt*math.sin(pp)/(math.pi*d), k.real-(1-tt**2)/d)
# b3
kr,ki,ph = sp.symbols('kr ki phi', real=True); T=sp.symbols('T',positive=True); dt,dph=sp.symbols('dt dph',real=True)
y=T*sp.exp(sp.I*ph); dyb = sp.exp(-sp.I*ph)*(dt-sp.I*T*dph)
one=sp.simplify(sp.expand_complex(sp.re(sp.expand((kr+sp.I*ki)*y*dyb))))
print('b3 1-form:', sp.expand(sp.simplify(one)))
two=sp.simplify(sp.re(sp.expand((kr+sp.I*ki)*sp.expand(sp.simplify(y*dyb))**2)))
print('b3 tensor:', sp.expand(two))
# b5
eps,r=sp.symbols('eps r',positive=True)
L=sp.log(1/eps)
I=sp.integrate(2*sp.pi*r*(1/(r*L))**2,(r,eps**2,eps))
print('b5', sp.simplify(sp.expand_log(I*L/(2*sp.pi),force=True)))
# b12 Kelvin
x1,x2,x3=sp.symbols('x1 x2 x3',real=True)
r2=x1**2+x2**2+x3**2
a,b,c=sp.symbols('a b c')
f=a**3*b+c**4*a-b**2*c**2+a**5
v=lambda X:f.subs({a:X[0],b:X[1],c:X[2]},simultaneous=True)
kv=-v([x1/r2,x2/r2,x3/r2])/sp.sqrt(r2)
lap=sum(sp.diff(kv,s,2) for s in (x1,x2,x3))
lf=sum(sp.diff(f,s,2) for s in (a,b,c))
rhs=-r2**sp.Rational(-5,2)*lf.subs({a:x1/r2,b:x2/r2,c:x3/r2},simultaneous=True)
print('b12', [sp.N((lap-rhs).subs({x1:0.7+0.1*i,x2:-0.9,x3:1.1})) for i in range(3)])
