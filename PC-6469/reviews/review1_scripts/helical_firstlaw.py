import sympy as sp
mu,x1,x2=sp.symbols('mu x1 x2',positive=True); n1,n2=sp.symbols('n1 n2',positive=True)   # x_i=R_i^2
B=x1+x2; Q=n1**2*x1+n2**2*x2
M=3*sp.pi*mu*(1+B)**sp.Rational(3,2)*sp.sqrt(Q); s=sp.sqrt((1+3*B)*(2+3*B)); J1,J2=sp.pi*mu*s*n1*x1,sp.pi*mu*s*n2*x2
S=8*sp.pi**2*mu**2*sp.sqrt(2+3*B)*sp.sqrt(Q); T=sp.sqrt((1+B)/(2+3*B))/(8*sp.pi*mu); W=sp.sqrt((1+B)*(1+3*B)/(Q*(2+3*B)))
for v in (mu,x1,x2):
    e=sp.diff(M,v)-T*sp.diff(S,v)-W*(n1*sp.diff(J1,v)+n2*sp.diff(J2,v)); vals=[abs(sp.N(e.subs({mu:sp.Rational(1,7),x1:a,x2:b,n1:p,n2:q})/sp.diff(M,v).subs({mu:sp.Rational(1,7),x1:a,x2:b,n1:p,n2:q}),30)) for a,b,p,q in ((sp.Rational(1,3),2,1,2),(5,sp.Rational(1,9),3,2),(7,11,1,1),(sp.Rational(1,50),30,4,5))]
    print('helical ring first law, d/d',v,': max residual',max(vals))
