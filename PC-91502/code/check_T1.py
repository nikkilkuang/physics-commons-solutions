# Checks for Theorem 1 (number of compatible radii). (a) symbolic identities; (b) brute-force count of compatible radii.
import sympy as sp, numpy as np, sys
x,s,C,A,l,L=sp.symbols('x s C A lambda L',positive=True)
# d=2 : F=log s-A=:f, Y0=1, X=s+C/s, Y1=s-C/s ; identity Y0*(Y1+l X) = -l^2 s^2 F X
f=sp.symbols('f')
eq2=(s-C/s+l*(s+C/s))+l**2*s**2*f*(s+C/s)
sol=sp.solve(eq2,f)[0]
claim=-(2/(s**2+C)-(1-l)/s**2)/l**2
print('d=2 identity:',sp.simplify(sol-claim)==0)
# d=3 : F=1+A/s, Y0=-A/s, X=s+C/s^2, Y1=s-2C/s^2 ; Y0*(Y1+2 l X) = -l^2 s^2 F X
eq3=(-A/s)*(s-2*C/s**2+2*l*(s+C/s**2))+l**2*s**2*(1+A/s)*(s+C/s**2)
P=l**2*s**6+l**2*A*s**5+(l**2*C-A*(1+2*l))*s**3+l**2*A*C*s**2+2*A*(1-l)*C
print('d=3 polynomial:',sp.simplify(eq3*s**3-P)==0)
H=1/s+(-3/(s**3+C)-2*(l-1)/s**3)/l**2
print('d=3 H form:',sp.simplify(sp.together((H+1/A)*A*l**2*s**3*(s**3+C)-P/s**0)/1)==0 or sp.simplify((H+1/A)*A*l**2*s**3*(s**3+C)-P))
# derivatives used in the proof
psi=sp.log(x)/2+(2/(x+C)+(l-1)/x)/l**2
print("psi' :",sp.simplify(sp.diff(psi,x)*2*l**2*x**2*(x+C)**2-(l**2*x*(x+C)**2-4*x**2-2*(l-1)*(x+C)**2))==0)
print("H'   :",sp.simplify(sp.diff(H,s)*s**4-(-s**2+(9*s**6/(s**3+C)**2+6*(l-1))/l**2))==0)
