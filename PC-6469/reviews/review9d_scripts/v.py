# independent check of two helical equilibria by exact derivatives
import sympy as sp
x1,x2,a,b=sp.symbols('x1 x2 a b')
def res(n1,n2,R1,R2,O1,O2):
    K2=1+x1*(1-a*a)+x2*(1-b*b); z=n1**2*x1+n2**2*x2; Kz=a*n1*x1+b*n2*x2; G=sp.log((Kz**2+K2*z)*K2)
    s={x1:R1**2,x2:R2**2}; f=[sp.diff(G,v).subs(s) for v in (x1,x2)]
    return sp.nsolve(f,(a,b),(O1,O2)).T, K2.subs(s)
print(res(1,1,.1379,.7064,.8174,-1.4643)[0]); print(res(1,5,2.0633,.0318,1.073,-.7771)[0])
