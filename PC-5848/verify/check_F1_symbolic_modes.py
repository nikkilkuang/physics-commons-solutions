#!/usr/bin/env python3
"""Check F1 (Section 4, Step 5): the modes of [H] for SYMBOLIC gauge parameters gamma=gamma^Ups, e=e^Ups.
 (a) indicial family of the gauge potential operator, scalar type l:  det N_{s,l}(lambda) = -(lambda+l-1)(lambda-l-2) * (quartic),
     quartic = lambda^4 - 2a lambda^2 + a^2 - disc,  a = L+1/2+2 e gamma^2,  disc = L+(1/2+2 e gamma^2)^2,  L=l(l+1);
     det N_{s,2}(-3) = 168 e gamma^2  and  N_{v,2}(-3) = -6, so -3 is not an indicial root for any e gamma^2 != 0.
 (b) homogeneous degree-2 stationary solutions of type s2, v2 of {DRic h = 0, linearised gauge condition = 0} are unique up to scale and have
     constant curvature  E_ij = -21 e/(4(e+1)) C_ij, B=0   resp.  E=0, B_ij = -9/(2 gamma) C_ij   (normalisations of the ansatz below): never zero.
The core of this script was written independently of check A3 by the agent that reviewed the first version of the solution."""
import sympy as sp, sys
ok=True
def rep(name,c):
    global ok; ok&=bool(c); print(("OK   " if c else "FAIL ")+name,flush=True)
lam,g,e,l=sp.symbols('lambda gamma e l')
L=l*(l+1)
N=(-lam**2+lam)*sp.eye(3)+sp.diag(L,L,L-1)+sp.Matrix([[1,-1,-L],[-1,1,L],[-2,2,1]])+g*sp.Matrix([[-(1+e)*lam+2*e,-(1-e)*lam-2*e,-e*L],[(1-e)*lam+2*e,(1+e)*lam-2*e,-e*L],[2,2,0]])
det=N.det(); h2=sp.Rational(1,2)
a=L+h2+2*e*g**2; disc=L+(h2+2*e*g**2)**2
target=-(lam+l-1)*(lam-l-2)*(lam**4-2*a*lam**2+a**2-disc)
rep("(a) factorisation of det N_{s,l}(lambda) for symbolic l, gamma, e",sp.expand(det-target)==0)
rep("    det N_{s,2}(-3) = 168 e gamma^2",sp.expand(det.subs({l:2,lam:-3})-168*e*g**2)==0)
rep("    N_{v,2}(-3) = -lambda^2+lambda+6 at -3 = -6",(-lam**2+lam+6).subs(lam,-3)==-6)
x=sp.symbols('x1:4'); R=sp.sqrt(sum(c*c for c in x))
C=sp.Matrix([[2,1,-1],[1,-3,2],[-1,2,1]]); xv=sp.Matrix(x); Cx=C*xv; Phi=(xv.T*Cx)[0]
D=lambda f,m: 0 if m==0 else sp.diff(f,x[m-1]); eta=sp.diag(-1,1,1,1)
def mk(tt,ti,ij):
    h=sp.zeros(4); h[0,0]=tt
    for i in range(3):
        h[0,i+1]=h[i+1,0]=ti[i]
        for j in range(3): h[i+1,j+1]=ij[i,j]
    return h
Z3=sp.zeros(3); z1=sp.zeros(3,1)
Bs=[mk(Phi,z1,Z3),mk(0,Phi*xv/R,Z3),mk(0,R*Cx,Z3),mk(0,z1,Phi*sp.eye(3)),mk(0,z1,Phi*xv*xv.T/R**2),mk(0,z1,Cx*xv.T+xv*Cx.T),mk(0,z1,R**2*C)]
V=xv.cross(Cx); J=sp.Matrix(3,3,lambda i,j:sp.diff(V[j],x[i])+sp.diff(V[i],x[j]))
Bv=[mk(0,V,Z3),mk(0,z1,(V*xv.T+xv*V.T)/R),mk(0,z1,R*J)]
def dric(h):
    tr=-h[0,0]+h[1,1]+h[2,2]+h[3,3]; dv=[sum(D(h[i,n],i) for i in range(1,4)) for n in range(4)]
    return [(-sum(D(D(h[m,n],k),k) for k in range(1,4))-D(D(tr,n),m)+D(dv[n],m)+D(dv[m],n))/2 for m in range(4) for n in range(m,4)]
def gauge(h):   # delta G h + E^Ups G h,  E^Ups G = -gamma(2 i_{c#} G - (1-e) c tr G), c=dt/r
    tr=-h[0,0]+h[1,1]+h[2,2]+h[3,3]; G=h-eta*tr/2; trG=-tr
    return [-sum(D(G[i,m],i) for i in range(1,4))-g*(-2*G[0,m]/R-(1-e)*((1/R)*trG if m==0 else 0)) for m in range(4)]
pts=[dict(zip(x,p)) for p in ((1,2,2),(3,-2,6),(-4,4,7),(8,1,-4))]
def Riem(h,m,n,k,q): return (D(D(h[m,q],k),n)+D(D(h[n,k],q),m)-D(D(h[n,q],k),m)-D(D(h[m,k],q),n))/2
for name,B in (("s2",Bs),("v2",Bv)):
    ops=[dric(b)+gauge(b) for b in B]; rows=[]
    for p in pts:
        for c in range(len(ops[0])): rows.append([sp.expand(sp.sympify(o[c]).subs(p)) for o in ops])
    ns=sp.Matrix(rows).nullspace(simplify=True)
    rep("(b) %s: solution space is one-dimensional for generic (gamma,e)"%name,len(ns)==1)
    v=ns[0]; h=sp.zeros(4)
    for c,b in zip(v,B): h+=sp.factor(sp.simplify(c))*b
    res=[sp.simplify(sp.sympify(c)) for c in dric(h)+gauge(h)]
    rep("    %s: DRic h = 0 and gauge condition hold identically in x"%name,all(c==0 for c in res))
    E=sp.Matrix(3,3,lambda i,j:sp.simplify(Riem(h,0,i+1,0,j+1)))
    Bm=sp.Matrix(3,3,lambda i,j:sp.simplify(sum(sp.LeviCivita(j,k,q)*Riem(h,0,i+1,k+1,q+1) for k in range(3) for q in range(3))/2))
    print("    coefficients in the ansatz:",[sp.factor(sp.simplify(c)) for c in v])
    if name=="s2": rep("    E = -21 e/(4(e+1)) C, B = 0",sp.simplify(E+21*e/(4*(e+1))*C)==Z3 and Bm==Z3)
    else: rep("    E = 0, B = -9/(2 gamma) C",E==Z3 and sp.simplify(Bm+9/(2*g)*C)==Z3)
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
