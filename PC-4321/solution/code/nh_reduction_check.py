#!/usr/bin/env python3
"""
CAS check of the U(1)^2 near-horizon reduction for 5D Einstein-Maxwell-CS-Lambda.

Theory:  R_mn = L g_mn + 2( F_ma F_n^a - g_mn F^2/6 ),    nabla_m F^{mn} = (lam/(2 sqrt3)) eps^{nabcd} F_ab F_cd
Ansatz:  ds^2 = G(-C^2 r^2 dv^2 + 2 dv dr) + G dx^2/Q + P (dp1 + w dp2 + kap r dv)^2 + Q/(G P) dp2^2
         A    = e r dv + a1 (dp1 + kap r dv) + a2 dp2 ,   Phi := e + kap a1
All functions depend on x only.  We compute the full 5D field equations with jet variables and verify that the ODEs (E1)-(E6)
listed at the bottom together with the first-order constraint imply all of them.  (The converse, field equations => ODEs, is
checked in nh_vframe_check.py, option nec.)
"""
import sympy as sp, itertools, sys, time
t0=time.time()
v,r,x,p1,p2=sp.symbols('v r x p1 p2'); X=[v,r,x,p1,p2]
C,L,lam,kap,e=sp.symbols('C Lambda lambda kappa e')
names=['G','Q','P','w','a1','a2']
N=4
J={n:[sp.Symbol(f'{n}{i}') for i in range(N)] for n in names}
def Dx(f):
    res=sp.diff(f,x)
    for n in names:
        for i in range(N-1):
            d=sp.diff(f,J[n][i])
            if d!=0: res+=d*J[n][i+1]
    return res
def D(f,i):
    if i==2: return Dx(f)
    return sp.diff(f,X[i])
G,Q,P,w,a1,a2=[J[n][0] for n in names]
# metric
g=sp.zeros(5)
g[0,0]=-G*C**2*r**2+P*kap**2*r**2; g[0,1]=g[1,0]=G; g[2,2]=G/Q
g[3,3]=P; g[3,4]=g[4,3]=P*w; g[4,4]=P*w**2+Q/(G*P); g[0,3]=g[3,0]=P*kap*r; g[0,4]=g[4,0]=P*w*kap*r
gi=g.inv().applyfunc(sp.cancel)
detg=sp.cancel(g.det()); assert sp.simplify(detg+G**2)==0, detg     # sqrt(-g)=G
A=[e*r+a1*kap*r,0,0,a1,a2]
F=sp.Matrix(5,5,lambda i,j: D(A[j],i)-D(A[i],j))
Gam=[[[sp.cancel(sum(gi[a,d]*(D(g[d,b],c)+D(g[d,c],b)-D(g[b,c],d)) for d in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]
def Ricci(b,c):
    s=0
    for a in range(5):
        s+=D(Gam[a][b][c],a)-D(Gam[a][b][a],c)
        for d in range(5): s+=Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a]
    return sp.cancel(s)
Fud=(gi*F).applyfunc(sp.cancel)           # F^m_n
Fuu=(gi*F*gi.T).applyfunc(sp.cancel)
F2=sp.cancel(sum(F[i,j]*Fuu[i,j] for i in range(5) for j in range(5)))
FF=(F*gi*F.T).applyfunc(sp.cancel)        # F_ma F_n^a
E={}
for b in range(5):
    for c in range(b,5):
        E[(b,c)]=sp.cancel(Ricci(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6))
sq=G
MX=[]
from sympy import LeviCivita
perms=[(p,LeviCivita(*p)) for p in itertools.permutations(range(5))]
for n in range(5):
    lhs=sum(D(sq*Fuu[m,n],m) for m in range(5))/sq
    rhs=sum(s*F[p[1],p[2]]*F[p[3],p[4]] for p,s in perms if p[0]==n)*(-1)/sq   # eps^{vrx12}=-1/sqrt(-g)
    MX.append(sp.cancel(lhs-lam/(2*sp.sqrt(3))*rhs))
print('field equations computed',round(time.time()-t0,1),'s')
# ---------- claimed reduced system ----------
s3=sp.sqrt(3); Ph=e+kap*a1; dPh=kap*J['a1'][1]
G1,Q1,P1,w1,a11,a21=[J[n][1] for n in names]
b2=a21-w*a11                                   # a2' - w a1'
gradA2=a11**2/P+b2**2*G*P/Q                    # gamma^{ij} a_i' a_j'
E1=J['Q'][2]+2*C**2+6*L*G
E2=Dx(Q*G1/G)+2*C**2+2*L*G-kap**2*P/G-sp.Rational(8,3)*Ph**2/G-sp.Rational(4,3)*Q*gradA2
E3=Dx(Q*P1/P)-G*P**2*w1**2+2*L*G+kap**2*P/G+4*Q*a11**2/P+sp.Rational(4,3)*Ph**2/G-sp.Rational(4,3)*Q*gradA2
E4=Dx(G*P**2*w1)+4*G*P*b2*a11                  # (I2)' = -4 a1' I1
muS=2*lam/s3
# Maxwell
E5=Dx(G*P*b2)-2*muS*Ph*a11                      # I1' = 2 mu Phi a1'   -> I1 = c + mu Phi^2/kap
E6=Dx(Q*a11/P - w*G*P*b2)+kap*Ph/G+2*muS*Ph*a21 # component along phi1
red={'E1':E1,'E2':E2,'E3':E3,'E4':E4,'E5':E5,'E6':E6}
# solve reduced system for highest derivatives and substitute in the field equations
hi=[J['Q'][2],J['G'][2],J['P'][2],J['w'][2],J['a1'][2],J['a2'][2]]
sol=sp.solve([E1,E2,E3,E4,E5,E6],hi,dict=True)[0]
con=sp.cancel(E[(2,2)].subs(sol))              # first-order constraint
con_num=sp.numer(sp.together(con))
def reduce(expr):
    return sp.numer(sp.together(sp.cancel(expr.subs(sol))))
ok=True
for k_,val in E.items():
    n_=reduce(val)
    if n_==0: st='0'
    else:
        q_,r_=sp.div(sp.Poly(sp.expand(n_),C),sp.Poly(sp.expand(con_num),C)) if False else (None,None)
        ratio=sp.cancel(n_/con_num); st='multiple of constraint' if (sp.denom(sp.together(ratio)).free_symbols<=set(sum([J[n] for n in names],[]))|{r} and sp.simplify(sp.Poly(sp.expand(n_),J['Q'][1]).degree())>=0) else 'NONZERO'
        # exact test: solve constraint for C^2 and substitute
        C2=sp.Symbol('C2'); cc=sp.solve(con_num.subs(C,sp.sqrt(C2)),C2)[0]
        rr=sp.simplify(sp.expand(n_).subs(C,sp.sqrt(C2)).subs(C2,cc))
        st='0 modulo constraint' if rr==0 else 'NONZERO'
    if 'NONZERO' in st: ok=False
    print('Einstein',k_,st)
for n in range(5):
    n_=reduce(MX[n]); st='0' if n_==0 else 'NONZERO'
    if n_!=0: ok=False
    print('Maxwell',n,st)
print('constraint numerator:'); 
C2=sp.Symbol('C2'); print(sp.factor(con_num))
print('ALL OK' if ok else 'MISMATCH', round(time.time()-t0,1),'s')
