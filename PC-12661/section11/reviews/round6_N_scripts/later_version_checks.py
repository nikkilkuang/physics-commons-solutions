# Checks of the sentences added to B.R in the version of 09:49 (md5 02c5a1b3...)
import sympy as sp, mpmath as mp, random, math
def check(name, ok): print(('PASS ' if ok else 'FAIL ')+name)
# (b3), 1-form: beta dybar = y k dybar with y=t e^{i phi}
t,phi,k1,k2=sp.symbols('t phi k1 k2',real=True); dt,dp=sp.symbols('dt dp',real=True)
y=t*sp.exp(sp.I*phi); dyb=sp.exp(-sp.I*phi)*(dt-sp.I*t*dp)
T=sp.simplify(sp.expand((k1+sp.I*k2)*y*dyb))
check('(b3) 1-form = k1 t dt + k2 t^2 dphi', sp.simplify(sp.re(sp.expand(T))-(k1*t*dt+k2*t**2*dp))==0)
# the same in Cartesian coordinates: k1 (y1 dy1+y2 dy2) + k2 (y1 dy2 - y2 dy1), smooth and invariant
y1,y2,d1,d2,a=sp.symbols('y1 y2 d1 d2 a',real=True)
w=lambda p,q,u,v: k1*(p*u+q*v)+k2*(p*v-q*u)
R=sp.Matrix([[sp.cos(a),-sp.sin(a)],[sp.sin(a),sp.cos(a)]])
P=R*sp.Matrix([y1,y2]); D=R*sp.Matrix([d1,d2])
check('(b3) the 1-form is rotation invariant (Cartesian form)', sp.simplify(sp.expand(w(P[0],P[1],D[0],D[1])-w(y1,y2,d1,d2)))==0)
# item 1903.11301: A^{-1} is conformal to qbar, and (1.6) for A gives the dilatation of a map conformal for qbar
E,F0,G=sp.symbols('E F0 G',real=True)
q=sp.Matrix([[E,F0],[F0,G]]); dq=sp.sqrt(q.det()); A=(dq*q.inv()).applyfunc(sp.simplify)
check('A^{-1} = qbar/sqrt(det qbar)', sp.simplify(A.inv()-q/dq)==sp.zeros(2,2))
mu16=(A[1,1]-A[0,0]-2*sp.I*A[0,1])/(sp.eye(2)+A).det()
mustd=(E-G+2*sp.I*F0)/(E+G+2*dq)   # classical Beltrami coefficient of the metric E dx^2+2F dxdy+G dy^2
ok=True
for _ in range(40):
    e=random.uniform(.2,5); g=random.uniform(.2,5); f=random.uniform(-.95,.95)*math.sqrt(e*g)
    ok&=abs(complex(sp.N((mu16-mustd).subs({E:e,G:g,F0:f}))))<1e-12
check('(1.6) for A = classical Beltrami coefficient of qbar (40 random metrics)', ok)
# (c): h = h(0)+v^{k+1} near a zero of order k of h' at w=0
wv=sp.symbols('w'); 
for k in (1,2,3):
    h=wv**(k+1)*(1+wv/3-wv**2/5)
    v=wv*sp.series((1+wv/3-wv**2/5)**sp.Rational(1,k+1),wv,0,6).removeO()
    r=sp.series(sp.expand(v**(k+1)-h),wv,0,k+6).removeO()
    check('(c) normal form v^%d, v=w+..., error O(w^%d)'%(k+1,k+6), sp.simplify(r)==0 and sp.diff(v,wv).subs(wv,0)==1)
