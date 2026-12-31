# Theorem 1 for the degenerate static fields (A=inf: E_0=1 for d=2, 1/rho for d=3;  C=inf: E_1=rho^{1-d} cos theta). Identity (1): Y0*(Y1+l*(d-1)*X)+l^2 s^2 F X=0
import sympy as sp
s,C,A,l,x=sp.symbols('s C A lambda x')
def ident(d,E0,X):
    F=E0; Y0=s*sp.diff(E0,s); Y1=s*sp.diff(X,s)
    return sp.together(Y0*(Y1+l*(d-1)*X)+l**2*s**2*F*X)
X2,X3=s+C/s,s+C/s**2
print('d=2 A=inf      :',sp.factor(ident(2,sp.Integer(1),X2)))
H=1/s-(3/(s**3+C)+2*(l-1)/s**3)/l**2
print('d=3 A=inf <=> H=0:',sp.simplify(ident(3,1/s,X3)*s/(l**2*(s**3+C)/s**0)*s**1/s**2 - H*(-1)*(-1) if False else sp.simplify(ident(3,1/s,X3)/( l**2*(s**3+C)/s**1 ) )-sp.simplify(H*s)/1*1)==0, '| numerator:',sp.factor(sp.numer(ident(3,1/s,X3))))
print('d=2 C=inf      :',sp.simplify(ident(2,sp.log(s)-A,1/s)*s/(l**2*s**2)-(sp.log(s)-A+(l-1)/(l**2*s**2)))==0)
print('d=3 C=inf      :',sp.factor(sp.numer(ident(3,1+A/s,s**-2))))
print('A=inf, C=inf   :',sp.factor(sp.numer(ident(2,sp.Integer(1),1/s))),'|',sp.factor(sp.numer(ident(3,1/s,s**-2))))
