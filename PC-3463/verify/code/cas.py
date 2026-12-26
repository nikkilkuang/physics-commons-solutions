"""Common symbolic definitions (sympy).  Conventions: action R - F^2 - CS(lambda), kappa_CS = 2 lambda/sqrt3,
   ds^2=-F dt^2+G dx^2+A(s1^2+s2^2)+B(s3-w dt)^2, gauge field phi dt+a s3, a=sqrt3*b, gauge A=x/4 (x = areal radius squared),
   P = A sqrt(FB/G),  background: x_+=u^2, x_-=v^2, q=u v, s=x_+ + x_-, Delta=(x-x_+)(x-x_-)."""
import sympy as sp
x,u,v,lam,lp=sp.symbols('x u v lambda lp')     # lp = log(1-x_-/x_+), a constant
xp,xm=u**2,v**2; q=u*v; s=xp+xm; De=sp.expand((x-xp)*(x-xm)); z=x-s/2
R_=sp.Rational; can=sp.cancel
dl=xm/(x*(x-xm))                                # l=log(1-x_-/x)
def norm(L):
    L=[can(c) for c in L]
    while len(L)>1 and L[-1]==0: L.pop()
    return L
def add(A,B,c=1):
    n=max(len(A),len(B)); return norm([(A[i] if i<len(A) else 0)+c*(B[i] if i<len(B) else 0) for i in range(n)])
def mul(A,B):
    R=[0]*(len(A)+len(B)-1)
    for i,p in enumerate(A):
        for j,r in enumerate(B): R[i+j]+=p*r
    return norm(R)
def scal(c,A): return norm([c*p for p in A])
def der(A):
    R=[sp.diff(p,x) for p in A]
    for k in range(1,len(A)): R[k-1]+=k*A[k]*dl
    return norm(R)
# ---- closed-form second-order data (alpha=1), as lists [coef of l^0, coef of l^1] ----
be=1-lam**2
b1=-q/x; J1=s-lam*q
h2=[-64*be/q**2*xm+32*be/x+16*(s-2*lam*q)/x**2-16*q**2/x**3, -64*be/q**2*z]
def L_op(y): return sp.diff(De/x*sp.diff(y,x),x)-y/x-3*q**2*y/x**3+2*lam*q*y/x**2
