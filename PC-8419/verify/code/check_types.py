#!/usr/bin/env python3
"""Mechanical check of the 'type calculus' (Lemma 6.3) for the general remainder system (6.4)-(6.7).

A pair (p,l) means: |phi| <= C d^{-p} (1+log(1/d))^l on the domain, d=d_rho(z,x) the distance function (same for differences
phi(u)-phi(w), with a factor ||u-w||).  Rules used (and nothing else):
  product      (p1,l1)*(p2,l2) = (p1+p2,l1+l2);  sum = max
  Cauchy       a further d_x or d_z costs one power of 1/d
  I_a[phi]     = int_0^1 th^a phi(th z,x) dth keeps the type;  d_x I_a[phi]=I_a[phi_x], d_z I_a[phi]=I_{a+1}[phi_z]
  z I_a[phi]   gains one z-integration: (p,l)->(p-1,l) for p>=2, (1,l)->(0,l+1), (0,l)->(0,0);  d_z(z I_a[phi]) = phi - a I_a[phi]
  entire function of a bounded phi: chain rule
  exact identity (z^3 q)_z = z^2(q+Y), used for B_z
Leaves: Y, Y_x, Y_z, N, N_x, m, m_x bounded (that is the norm of X_rho); beta, b1, U0, tau, KK and their x-derivatives, powers of z:
bounded with all derivatives.
Claim: RHS of the Y-equation has type <= (0,1), its x- and z-derivatives have type <= (1,0); same for the N- and m-equations."""
ZERO=None
def mx(a,b): return b if a is None else a if b is None else max(a,b)
def mul(a,b): return None if a is None or b is None else (a[0]+b[0],a[1]+b[1])
def gain(a):
    if a is None: return None
    p,l=a
    return (p-1,l) if p>=2 else ((0,l+1) if p==1 else (0,0))
class Fn:
    def __init__(s,direct): s.d=direct; s.c={}
    def T(s,i,j):                                   # type of d_x^i d_z^j phi
        if (i,j) in s.c: return s.c[i,j]
        t=s.d(i,j)
        for (a,b) in ((i-1,j),(i,j-1)):             # Cauchy estimate from one derivative less
            if a>=0 and b>=0 and t is not None:
                c=s.T(a,b); t=ZERO if c is None else min(t,(c[0]+1,c[1]))
        s.c[i,j]=t; return t
    def __add__(s,o): o=lift(o); return Fn(lambda i,j: mx(s.T(i,j),o.T(i,j)))
    __radd__=__add__; __sub__=__add__; __rsub__=__add__
    def __mul__(s,o):
        o=lift(o)
        def d(i,j):
            t=None
            for a in range(i+1):
                for b in range(j+1): t=mx(t,mul(s.T(a,b),o.T(i-a,j-b)))
            return t
        return Fn(d)
    __rmul__=__mul__
    def dx(s): return Fn(lambda i,j: s.T(i+1,j))
    def dz(s): return Fn(lambda i,j: s.T(i,j+1))
def lift(o): return o if isinstance(o,Fn) else C
C=Fn(lambda i,j:(0,0))                              # coefficient functions, bounded with all derivatives
z=tau=b0x=b1=b1x=U0=F1=f2=P=Q0=Q1=C
Y=Fn(lambda i,j:(0,0) if i+j<=1 else (i+j-1,0))
N=Fn(lambda i,j:None if j else ((0,0) if i<=1 else (i-1,0)))
m=Fn(lambda i,j:None if j else ((0,0) if i<=1 else (i-1,0)))
def I(phi): return Fn(lambda i,j: phi.T(i,j))
def zI(phi): return Fn(lambda i,j: gain(phi.T(i,0)) if j==0 else phi.T(i,j-1))
def ent(phi):
    assert phi.T(0,0)==(0,0),'entire function of an unbounded quantity'
    f=Fn(None)
    def d(i,j):
        if i==j==0: return (0,0)
        t=None; ii,jj=(i-1,j) if i>0 else (i,j-1)
        for a in range(ii+1):
            for b in range(jj+1): t=mx(t,mul(f.T(a,b), phi.T(i-a,j-b)))
        return t
    f.d=d; return f
# ---- definitions (6.4) ----
q=I(Y); A=q+Y; Bz=b1+z*A; Ax=A.dx(); qx=q.dx(); Yx=Y.dx()
chi=z*zI(Bz*Bz); ph=b1*Ax+b1x*A+z*A*Ax; Xi=I(ph); X=b1*b1x+z*Xi
B=Fn(lambda i,j: lift(C+q).T(i,0) if j==0 else Bz.T(i,j-1))   # exact identity for B_z
E=ent(chi+B)
R=Ax+b0x*A+tau*A+z*(b1x*A+b1*qx)+z*qx*A+z*Xi+z*ph
NN=N+zI(R); W=P+z*NN
V=P*I(E)+zI(E*NN); Vz=V.dz(); V1=I(Vz)
chih=b1*I(A)+z*I(A*A); chi2=I(Bz*Bz)                # (chi+b1^2 z^2/2)/z^4,  chi/z^2
om=z*chi2+b1+z*q                                    # omega/z,  omega=chi-2 z b1-2 z^3 q
e2chi=ent(chi); omz=ent(z*om)
E0=omz; E1=om*omz; E2=chi2+z*q+om*om*omz
zqxx=zI(Yx.dx()); z2Xix=z*zI(ph.dx()); Xx=C+z2Xix    # z q_xx=z I_1[Y_xx];  z^2 Xi_x=-2 z (z I_3[ph_x])
Q2=C+z*qx*b0x+z*qx*b1x+z*qx*qx+(b0x+z*b1x+z*qx)*X+tau*z*qx+zqxx+z*X*X+tau*X+Xx
calG=chih+chi2*chi2*e2chi+V1.dx()+tau*V1+Vz.dx()+tau*Vz+E*W*W+E0*Q2+E1*Q1+E2*Q0
G=I(calG); F=C+F1*z+f2*z+z*m+z*zI(calG)
rhs=F*A.dz()+F1*A+U0*Yx+z*A*(f2+m*z+z*G)+Bz*(m+z*(G+calG))+b0x*Vz+(b1x+z*qx)*(V+z*Vz)+z*Yx*V+Bz*(V.dx()+tau*V)+Vz.dx()+tau*Vz+E*W*W+E*(z*X*X+tau*X+Xx)
at0=lambda phi: Fn(lambda i,j: None if j else phi.T(i,0))
Nv=m.dx()+U0*N.dx()+C*N+at0(qx)+C*at0(q)+C
mv=U0*m.dx()+C*m+b1*at0(q)+C*N.dx()+C*N+C
name={(0,0):'0',(0,1):'log',(1,0):'1',(2,0):'2'}
show=lambda t:'zero' if t is None else name.get(t,str(t))
for n,f in [('A',A),('E',E),('calR',R),('calN',NN),('V',V),('V_z',Vz),('V^(1)',V1),('calG',calG),('G',G),('F',F)]:
    print(f'{n:6s} phi:{show(f.T(0,0)):5s} phi_x:{show(f.T(1,0)):5s} phi_z:{show(f.T(0,1)):5s} phi_xx:{show(f.T(2,0)):8s} phi_xz:{show(f.T(1,1)):8s}')
ok=True
for n,f in [('Y_v',rhs),('N_v',Nv),('m_v',mv)]:
    t=[f.T(0,0),f.T(1,0),f.T(0,1)]
    good=all(x is None or x<=y for x,y in zip(t,[(0,1),(1,0),(1,0)])); ok&=good
    print(f'{n}: RHS type {show(t[0])}, d_x RHS {show(t[1])}, d_z RHS {show(t[2])}  ->', 'OK' if good else 'FAILS')
print('type count:', 'PASS' if ok else 'FAIL')
