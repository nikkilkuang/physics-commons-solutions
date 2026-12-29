# phi(z)=e^{i a}(z+k zbar), 0<k<1: which metric makes phi conformal, and is Lemma 2.3 of arXiv:1903.11301 true for it?
import sympy as sp
k=sp.Rational(1,3); a=sp.pi/4
mu=k
A=sp.Matrix([[(1-mu)**2,0],[0,(1+mu)**2]])/(1-mu**2)       # (1.8)
print('det A',A.det(),' (1.6):',(A[1,1]-A[0,0])/(sp.eye(2)+A).det())
P=sp.diag(1+k,1-k)                                         # d phi up to the rotation
q=P.T*P
print('pullback metric / its (1,1) entry:',(q/q[0,0]).tolist())
print('A^{-1} normalized               :',(A.inv()/A.inv()[0,0]).tolist())
print('A normalized (introduction)      :',(A/A[0,0]).tolist())
w,wb=sp.symbols('w wb')
inv=(sp.exp(-sp.I*a)*w-k*sp.exp(sp.I*a)*wb)/(1-k**2)       # inverse map, w=phi(z)
zz,zb=sp.symbols('z zb')
chk=sp.simplify(inv.subs({w:sp.exp(sp.I*a)*(zz+k*zb),wb:sp.exp(-sp.I*a)*(zb+k*zz)})-zz)
print('inverse map correct:',chk==0,' dilatation of the inverse:',sp.simplify(sp.diff(inv,wb)/sp.diff(inv,w)),' Lemma 2.3 would give',-mu)
