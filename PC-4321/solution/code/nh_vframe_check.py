#!/usr/bin/env python3
"""CAS check of the reduced near-horizon equations in a frame where d_1 = v is an ARBITRARY Killing field of the torus and k=(k1,k2) is arbitrary.
 ds^2 = G(-C^2 r^2dv^2+2dvdr)+G dx^2/Q + p(dp1+w dp2+K1 r dv)^2 + f(dp2+k2 r dv)^2 ,  f=Q/(G p), K1=k1+w k2
 A = e r dv + a1(dp1+k1 r dv)+a2(dp2+k2 r dv),  Phi=e+k1 a1+k2 a2,  b2=a2'-w a1',  Z=G p b2, T=G p^2 w', W=Q a1'/p,  mu=2 lam/sqrt3
 Claimed: Q''=-2C^2-6LG ; (QG'/G)'=-2C^2-2LG+(p K1^2+f k2^2)/G+(8/3)Phi^2/G+(4/3)(Q a1'^2/p+Z^2/(G p)) ;
   (Q f'/f)' = -2LG-T^2/(G p^2)-f k2^2/G-(4/3)Phi^2/G-(8/3)Z^2/(G p)+(4/3)Q a1'^2/p ;
   T'=-p K1 k2/G-4a1'Z ; W'=w'Z-Phi K1/G-2mu Phi b2 ; Z'=-Phi k2/G+2mu Phi a1' ;  + one first-order constraint.
 Usage: nh_vframe_check.py [suff|nec]   (default: both)
  suff: reduced equations + constraint  => all 15 Einstein and 5 Maxwell components vanish
  nec : field equations => reduced equations: the six components E_vr,E_11,E_12,E_22,M_1,M_2 are affine in (Q'',G'',p'',w'',a1'',a2'')
        with non-vanishing determinant and vanish on the reduced system (constraint not used), so they are equivalent to it."""
import sympy as sp, itertools, sys, time
t0=time.time(); R=sp.Rational
v,r,x,p1,p2=sp.symbols('v r x p1 p2'); X=[v,r,x,p1,p2]
C2,L,lam,k1,k2,e=sp.symbols('C2 Lambda lambda k1 k2 e'); s3=sp.sqrt(3); mu=2*lam/s3
names=['G','Q','p','w','a1','a2']; N=4; J={n:[sp.Symbol(f'{n}_{i}') for i in range(N)] for n in names}
def Dx(f):
    res=0
    for n in names:
        for i in range(N-1):
            d=sp.diff(f,J[n][i])
            if d!=0: res+=d*J[n][i+1]
    return res
D=lambda f,i: Dx(f) if i==2 else sp.diff(f,X[i])
G,Q,p,w,a1,a2=[J[n][0] for n in names]; G1,Q1,pp,w1,a11,a21=[J[n][1] for n in names]
f=Q/(G*p); K1=k1+w*k2
th1=sp.Matrix([K1*r,0,0,1,w]); th2=sp.Matrix([k2*r,0,0,0,1])
g=p*th1*th1.T+f*th2*th2.T; g[0,0]+=-G*C2*r**2; g[0,1]+=G; g[1,0]+=G; g[2,2]+=G/Q
# inverse from the frame: e_v^=d_v - k r d_phi ...
gi=sp.zeros(5); u=sp.Matrix([1,0,0,-k1*r,-k2*r]); dr=sp.Matrix([0,1,0,0,0])
gi=(u*dr.T+dr*u.T)/G+C2*r**2*dr*dr.T/G; gi[2,2]+=Q/G; E1=sp.Matrix([0,0,0,1,0]); E2=sp.Matrix([0,0,0,-w,1]); gi+=E1*E1.T/p+E2*E2.T/f
assert (g*gi).applyfunc(sp.simplify)==sp.eye(5)
A=[e*r+(a1*k1+a2*k2)*r,0,0,a1,a2]; F=sp.Matrix(5,5,lambda i,j: sp.expand(D(A[j],i)-D(A[i],j)))
can=lambda z: sp.cancel(sp.together(z))
g=g.applyfunc(can); gi=gi.applyfunc(can)
Gam=[[[can(sum(gi[a,d]*(D(g[d,b],c)+D(g[d,c],b)-D(g[b,c],d)) for d in range(5) if gi[a,d]!=0)/2) for c in range(5)] for b in range(5)] for a in range(5)]
def Ricci(b,c):
    return can(sum(D(Gam[a][b][c],a)-D(Gam[a][b][a],c)+sum(Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a] for d in range(5)) for a in range(5)))
Fuu=(gi*F*gi.T).applyfunc(can); F2=can(sum(F[i,j]*Fuu[i,j] for i in range(5) for j in range(5))); FF=(F*gi*F.T).applyfunc(can)
Ph=e+k1*a1+k2*a2; b2=a21-w*a11; Z=G*p*b2; T=G*p**2*w1; W=Q*a11/p
q2=J['Q'][2]
eqs=[q2+2*C2+6*L*G,
 Dx(Q*G1/G)+2*C2+2*L*G-(p*K1**2+f*k2**2)/G-R(8,3)*Ph**2/G-R(4,3)*(Q*a11**2/p+Z**2/(G*p)),
 Dx(Q*Dx(f)/f)+2*L*G+T**2/(G*p**2)+f*k2**2/G+R(4,3)*Ph**2/G+R(8,3)*Z**2/(G*p)-R(4,3)*Q*a11**2/p,
 Dx(T)+p*K1*k2/G+4*a11*Z, Dx(W)-w1*Z+Ph*K1/G+2*mu*Ph*b2, Dx(Z)+Ph*k2/G-2*mu*Ph*a11]
hi=[J['Q'][2],J['G'][2],J['p'][2],J['w'][2],J['a1'][2],J['a2'][2]]
sol=sp.solve(eqs,hi,dict=True)[0]; sol={k_:can(s_) for k_,s_ in sol.items()}
part=sys.argv[1] if len(sys.argv)>1 else 'both'
perms=[(q_,sp.LeviCivita(*q_)) for q_ in itertools.permutations(range(5))]
def Mx(n):
    lhs=sum(D(G*Fuu[m,n],m) for m in range(5))/G
    rhs=sum(s_*F[q_[1],q_[2]]*F[q_[3],q_[4]] for q_,s_ in perms if q_[0]==n)*(-1)/G
    return can(lhs-lam/(2*s3)*rhs)
if part in ('nec','both'):
    six=[can(Ricci(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6)) for b,c in ((0,1),(3,3),(3,4),(4,4))]+[Mx(3),Mx(4)]
    Jm=sp.Matrix(6,6,lambda i,j: can(sp.diff(six[i],hi[j])))
    aff=all(sp.simplify(sp.diff(Jm[i,j],h_))==0 for i in range(6) for j in range(6) for h_ in hi)
    det=sp.factor(sp.simplify(Jm.det())); van=all(sp.simplify(sp.expand(sp.numer(sp.together(z.subs(sol)))))==0 for z in six)
    print('necessity: six components affine in the second derivatives:',aff,'; determinant =',det,'; they vanish on the reduced system:',van,round(time.time()-t0,1),'s')
    if part=='nec': sys.exit(0 if aff and van and det!=0 else 1)
Ein={}
for b in range(5):
    for c in range(b,5): Ein[(b,c)]=can((Ricci(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6)).subs(sol))
con=sp.numer(sp.together(Ein[(2,2)])); cc=sp.solve(con,C2)[0]
ok=True
for k_,val in Ein.items():
    z=sp.simplify(sp.expand(sp.numer(sp.together(val.subs(C2,cc))))); ok&=(z==0)
    if z!=0: print('Einstein',k_,'NONZERO')
print('Einstein equations: all 15 components vanish modulo the reduced equations and the constraint:',ok,round(time.time()-t0,1),'s')
for n in range(5):
    z=sp.simplify(can(Mx(n).subs(sol))); ok&=(z==0)
    if z!=0: print('Maxwell',n,'NONZERO',z)
print('Maxwell-Chern-Simons equations: all 5 components vanish:',ok,round(time.time()-t0,1),'s'); sys.exit(0 if ok else 1)
