#!/usr/bin/env python3
"""Linearised 5D Einstein-Maxwell-CS-Lambda equations at transverse order n about a homogeneous S^1xS^2 near-horizon geometry.

Background (Gaussian null coordinates, r=0 the degenerate horizon):
   g0 = 2dv dr + 2 h r dv dz + F0 r^2 dv^2 + dz^2 + a^2 (dth^2+sin^2 th dph^2),   A0 = E r dv - B a^2 cos(th) dph
Perturbation of weight n (n-th transverse derivative), Gaussian null gauge + A_r=0 gauge, axisymmetric harmonic Y_l(theta), L=l(l+1):
   dg = r^n [ r^2 X0 Y dv^2 + 2 r dv ( X1 Y dz + X2 Y_A dx^A + X3 S_A dx^A ) + X4 Y dz^2 + 2 dz( X5 Y_A + X6 S_A )dx^A
              + ( X7 Y W_AB + X8 Y_AB + X9 S_AB ) dx^A dx^B ],     dA = r^n [ r X10 Y dv + X11 Y dz + X12 Y_A dx^A + X13 S_A dx^A ]
   W_AB: unit-sphere metric; Y_A=D_A Y ; S_A = eps_A^B D_B Y ; Y_AB = D_A D_B Y + L/2 W_AB Y ; S_AB = D_(A S_B)
Output: matrix of the linear system (rows: harmonic components of the field equations), pickled for given background.
"""
import os
import sympy as sp, pickle, sys, time, itertools
from sympy import LeviCivita
t0=time.time()
v,r,z,th,ph=sp.symbols('v r z theta phi'); X=[v,r,z,th,ph]
n,L=sp.symbols('n L'); h,F0,E,B,k2,lc,mu=sp.symbols('h F0 E B k2 Lambda mu')    # k2 = 1/a^2 ; lc=Lambda (negative)
Y0,Y1=sp.symbols('Y0 Y1'); s,c=sp.symbols('s c')                                 # Y, Y', sin, cos
xs=sp.symbols('X0:14')
def red(e):  # reduce c^2=1-s^2
    return e
def D(f,i):
    """derivative with jets: th acts on s,c,Y0,Y1"""
    if i==1: return sp.diff(f,r)
    if i==3: return sp.diff(f,s)*c-sp.diff(f,c)*s+sp.diff(f,Y0)*Y1+sp.diff(f,Y1)*(-c/s*Y1-L*Y0)
    return sp.Integer(0)
a2=1/k2
g0=sp.zeros(5); g0[0,1]=g0[1,0]=1; g0[0,2]=g0[2,0]=h*r; g0[0,0]=F0*r**2; g0[2,2]=1; g0[3,3]=a2; g0[4,4]=a2*s**2
gi=sp.zeros(5); gi[0,1]=gi[1,0]=1; gi[1,1]=(h**2-F0)*r**2; gi[1,2]=gi[2,1]=-h*r; gi[2,2]=1; gi[3,3]=k2; gi[4,4]=k2/s**2
assert (g0*gi).applyfunc(sp.simplify)==sp.eye(5)
Y2=-c/s*Y1-L*Y0
YA=[Y1,0]; SA=[0,s*Y1]                                   # S_ph = eps_ph^th Y' (sign convention irrelevant)
YAB=[[Y2+L/2*Y0,0],[0,s*c*Y1+L/2*s**2*Y0]]
SAB=[[0,sp.Rational(1,2)*(s*Y2-c*Y1)],[sp.Rational(1,2)*(s*Y2-c*Y1),0]]   # D_(A S_B): d_th S_ph - 2 Gam^ph_{th ph} S_ph , halved
rn=r**n
H=sp.zeros(5)
H[0,0]=r**2*xs[0]*Y0; H[0,2]=H[2,0]=r*xs[1]*Y0
for A in (0,1):
    H[0,3+A]=H[3+A,0]=r*(xs[2]*YA[A]+xs[3]*SA[A]); H[2,3+A]=H[3+A,2]=xs[5]*YA[A]+xs[6]*SA[A]
    for Bb in (0,1): H[3+A,3+Bb]=(xs[7]*Y0*(1 if A==0 else s**2) if A==Bb else 0)+xs[8]*YAB[A][Bb]+xs[9]*SAB[A][Bb]
H[2,2]=xs[4]*Y0
dA=[r*xs[10]*Y0,0,xs[11]*Y0,xs[12]*Y1,xs[13]*s*Y1]
# strip r^n:   d/dr (r^n f) = r^n (f_r + n f/r)
def Dn(f,i): return D(f,i)+(n*f/r if i==1 else 0)
Gam=[[[sp.expand(sum(gi[a,d]*(D(g0[d,b],cc)+D(g0[d,cc],b)-D(g0[b,cc],d)) for d in range(5))/2) for cc in range(5)] for b in range(5)] for a in range(5)]
simp=lambda e: sp.expand(sp.expand(e).subs(c**4,(1-s**2)**2).subs(c**3,c*(1-s**2)).subs(c**2,1-s**2))
def cov(T,rank,weight=True):
    """covariant derivative of all-lower tensor T (dict index tuple->expr); derivative index LAST"""
    out={}
    for idx in itertools.product(range(5),repeat=rank):
        for d in range(5):
            e=(Dn if weight else D)(T.get(idx,0),d) if T.get(idx,0)!=0 else 0
            for pos in range(rank):
                for m in range(5):
                    G=Gam[m][idx[pos]][d]
                    if G!=0:
                        j=idx[:pos]+(m,)+idx[pos+1:]
                        if T.get(j,0)!=0: e-=G*T[j]
            e=simp(e)
            if e!=0: out[idx+(d,)]=e
    return out
HT={(i,j):H[i,j] for i in range(5) for j in range(5) if H[i,j]!=0}
DH=cov(HT,2)                                             # H_{ij;k}
# dGam_{d;bc} = 1/2 (H_{db;c}+H_{dc;b}-H_{bc;d})
dG={}
for d,b,cc in itertools.product(range(5),repeat=3):
    e=(DH.get((d,b,cc),0)+DH.get((d,cc,b),0)-DH.get((b,cc,d),0))/2
    if e!=0: dG[(d,b,cc)]=simp(e)
DdG=cov(dG,3)                                            # dG_{d;bc;k}
tr={}                                                     # dGam^a_{ab} = 1/2 d_b (H^a_a)
trH=simp(sum(gi[i,j]*H[i,j] for i in range(5) for j in range(5)))
trT={(): trH} if trH!=0 else {}
dtr={(b,):simp(Dn(trH,b)/2) for b in range(5)}; dtr={k_:q for k_,q in dtr.items() if q!=0}
Ddtr=cov(dtr,1)
def dRic(b,cc): return simp(sum(gi[a,d]*DdG.get((d,b,cc,a),0) for a in range(5) for d in range(5) if gi[a,d]!=0)-Ddtr.get((b,cc),0))
F=sp.zeros(5)
A0=[E*r,0,0,0,-B*a2*c]
for i in range(5):
    for j in range(5): F[i,j]=sp.expand(D(A0[j],i)-D(A0[i],j))
dF=sp.zeros(5)
for i in range(5):
    for j in range(5): dF[i,j]=simp(Dn(dA[j],i)-Dn(dA[i],j))
Hup=(gi*H*gi).applyfunc(simp)                              # H^{ij}
F2=simp(sum(F[i,j]*F[k,l]*gi[i,k]*gi[j,l] for i in range(5) for j in range(5) for k in range(5) for l in range(5) if gi[i,k]!=0 and gi[j,l]!=0))
FF=(F*gi*F.T).applyfunc(simp)
dFF=(dF*gi*F.T+F*gi*dF.T-F*Hup*F.T).applyfunc(simp)
FFup=(gi*FF*gi).applyfunc(simp)
dF2=simp(2*sum(dF[i,j]*F[k,l]*gi[i,k]*gi[j,l] for i in range(5) for j in range(5) for k in range(5) for l in range(5) if gi[i,k]!=0 and gi[j,l]!=0)-2*sum(H[i,j]*FFup[i,j] for i in range(5) for j in range(5)))
Ein={}
for b in range(5):
    for cc in range(b,5):
        Ein[(b,cc)]=simp(dRic(b,cc)-lc*H[b,cc]-2*(dFF[b,cc]-H[b,cc]*F2/6-g0[b,cc]*dF2/6))
# background equations
def Ric0(b,cc): return simp(sum(D(Gam[a][b][cc],a)-D(Gam[a][b][a],cc)+sum(Gam[a][a][d]*Gam[d][b][cc]-Gam[a][cc][d]*Gam[d][b][a] for d in range(5)) for a in range(5)))
BG=[sp.factor(simp(Ric0(b,cc)-lc*g0[b,cc]-2*(FF[b,cc]-g0[b,cc]*F2/6))) for b in range(5) for cc in range(b,5)]
sq=a2*s
Fuu=(gi*F*gi.T).applyfunc(simp)
dFuu=(sp.Rational(1,2)*trH*Fuu-Hup*F*gi.T-gi*F*Hup.T+gi*dF*gi.T).applyfunc(simp)   # delta( sqrt(-g) F^{mn} )/sqrt(-g0)
perms=[(p,LeviCivita(*p)) for p in itertools.permutations(range(5))]
MX=[];BGM=[]
for nn in range(5):
    lhs=sum(Dn(sq*dFuu[m,nn],m) for m in range(5))/sq
    # nabla_m F^{mn} = (mu/4) eps^{nabcd}F_ab F_cd ,  eps^{vrz th ph} = -1/sqrt(-g)   (lam/(2 sqrt3)=mu/4)
    rhs=sum(-sg*2*F[p[1],p[2]]*dF[p[3],p[4]] for p,sg in perms if p[0]==nn)/sq
    MX.append(simp(lhs-mu/4*rhs))
    BGM.append(sp.factor(simp(sum(D(sq*Fuu[m,nn],m) for m in range(5))/sq-mu/4*sum(-sg*F[p[1],p[2]]*F[p[3],p[4]] for p,sg in perms if p[0]==nn)/sq)))
print('background Einstein:',[b for b in BG if b!=0]); print('background Maxwell:',[b for b in BGM if b!=0])
# ---- extract harmonic components --------------------------------------------------------------------------------------
eqs=[]
def coef(e,name):
    """e is linear in Y0,Y1 with coefficients in s,c: return list of (monomial, coefficient) after removing r-powers"""
    e=sp.expand(e); 
    if e==0: return
    p=sp.Poly(sp.expand(sp.together(e*s**3*r**4)),Y0,Y1,s,c,r)
    # reduce c^2 -> 1-s^2
    out={}
    for (i0,i1,i,j,k),co in p.terms(): out[(i0,i1,i,j,k)]=out.get((i0,i1,i,j,k),0)+co
    for key,co in out.items(): eqs.append((name,key,sp.expand(co)))
for (b,cc),e in Ein.items(): coef(e,f'E{b}{cc}')
for nn,e in enumerate(MX): coef(e,f'M{nn}')
rows=[]
for name,key,co in eqs:
    row=[sp.diff(co,x) for x in xs]
    assert sp.expand(co-sum(row[i]*xs[i] for i in range(14)))==0
    rows.append((name,key,row))
# remove duplicates (proportional rows with identical entries)
uniq=[];seen=set()
for name,key,row in rows:
    t=tuple(row)
    if t in seen or tuple(-q for q in row) in seen or tuple(2*q for q in row) in seen or tuple(q/2 for q in row) in seen: continue
    seen.add(t); uniq.append((name,key,row))
print('rows:',len(rows),'unique:',len(uniq),round(time.time()-t0,1),'s')
pickle.dump({'rows':uniq,'BG':[b for b in BG if b!=0],'BGM':[b for b in BGM if b!=0]},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'deform_rows.pkl'),'wb'))
for u in uniq[:60]: print(u[0],u[1],[sp.factor(q) for q in u[2]])
