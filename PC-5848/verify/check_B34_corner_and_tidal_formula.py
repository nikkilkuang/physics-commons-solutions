#!/usr/bin/env python3
"""Checks B3, B4 (high precision numerics).
B3a: linearised field of a uniformly moving (boosted) Schwarzschild mass: Psi1 = O(r^-4), Psi0 = O(r^-5) along outgoing null rays
     (so no r^-3 u^0 term in Psi0, Psi1 at spatial infinity / null infinity).
B3b: transformation of the light-cone coefficient Q(w)=lim_{t->r} r^(2+z) R(l,m,l,m) under a Lorentz boost x~=Lam x:
     Q'(w) = A(w)^(-z) Q(w~) (up to the spin-2 phase), r~ = A r on the light cone.
B4 : tidal tensor formula. For homogeneous (degree -2-z) exterior solutions with independent ingoing/outgoing amplitudes c1,c2,
     E0_ij = -(1+z) <E_ij> + <d_t E_ij>   (spherical means at t=0,r=1 of Cartesian components)
     equals c1 * [value at (t,r)=(1,0) of the regular interior solution with the same ingoing part]; c2 drops out."""
import mpmath as mp, itertools, sys, random
mp.mp.dps=60
m_=mp.mpf
import check_A2_regular_solution as A2
mp.mp.dps=60
ok=True
# ---------- B3a
def riem_from_EB(E,B):
    """R_{mu nu ka la} from E_ij=R_{titj}, B via R_{tijk} = -eps_{jkl} B_{il} (sign irrelevant here, B=0), R_ijkl=-eps eps E"""
    eps=lambda i,j,k:(i-j)*(j-k)*(k-i)/2
    R=[[[[m_(0)]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for i,j in itertools.product(range(3),repeat=2):
        R[0][i+1][0][j+1]+=E[i][j]; R[i+1][0][j+1][0]+=E[i][j]; R[0][i+1][j+1][0]-=E[i][j]; R[i+1][0][0][j+1]-=E[i][j]
    for i,j,k,l in itertools.product(range(3),repeat=4):
        R[i+1][j+1][k+1][l+1]=-sum(eps(i,j,a)*eps(k,l,b)*E[a][b] for a in range(3) for b in range(3))
    return R
def contract(R,a,b,c,d): return sum(R[i][j][k][l]*a[i]*b[j]*c[k]*d[l] for i in range(4) for j in range(4) for k in range(4) for l in range(4) if R[i][j][k][l]!=0)
beta=[m_(3)/10,m_(-2)/10,m_(4)/10]; b2=sum(b*b for b in beta); gam=1/mp.sqrt(1-b2)
Lam=[[gam]+[-gam*b for b in beta]]+[[-gam*beta[i]]+[(1 if i==j else 0)+(gam-1)*beta[i]*beta[j]/b2 for j in range(3)] for i in range(3)]
app=lambda M,v:[sum(M[i][j]*v[j] for j in range(4)) for i in range(4)]
nn=[m_(2)/7,m_(3)/7,m_(6)/7]; a_=[m_(3)/7,m_(-6)/7,m_(2)/7]; b_=A2.cross(nn,a_)
l4=[m_(1)]+nn; n4=[m_(1)/2]+[-x/2 for x in nn]; m4=[m_(0)]+[(a_[i]+1j*b_[i])/mp.sqrt(2) for i in range(3)]; mb=[mp.conj(c) for c in m4]
def boosted_schw(u,r):
    x=[r+u]+[r*c for c in nn]; y=app(Lam,x); R3=mp.sqrt(sum(c*c for c in y[1:])); n=[c/R3 for c in y[1:]]
    E=[[((1 if i==j else 0)-3*n[i]*n[j])/R3**3 for j in range(3)] for i in range(3)]
    R=riem_from_EB(E,None); L,N,M,MB=[app(Lam,v) for v in (l4,n4,m4,mb)]
    return [abs(contract(R,L,M,L,M)),abs(contract(R,L,N,L,M)),abs(contract(R,L,M,MB,N)),abs(contract(R,L,N,MB,N)),abs(contract(R,N,MB,N,MB))]
v1,v2=boosted_schw(m_(-3)/2,m_(10)**8),boosted_schw(m_(-3)/2,m_(10)**12)
sl=[-mp.log(b/a)/mp.log(m_(10)**4) for a,b in zip(v1,v2)]
good=sl[0]>4.99 and sl[1]>3.99; ok&=good
print("B3a orders in 1/r of (Psi0,...,Psi4) for a moving Schwarzschild mass, u fixed:",[mp.nstr(s,6) for s in sl],"OK" if good else "FAIL")
# ---------- general homogeneous exterior/interior solutions through chi = [c1 f(t+r) + c2 f(|t-r|)]/r
C=[[m_(3)/10,m_(1)/7,m_(-2)/9],[m_(1)/7,m_(-9)/10,m_(4)/11],[m_(-2)/9,m_(4)/11,m_(6)/10]]
def patched(z,c1,c2):
    fd=A2.taylor_f(z)
    def chi_d(fd_,t,r,nt,m):
        s=m_(0)
        for (j,q),c in A2.DP[m].items():
            if c==0: continue
            k=j+nt; w=t-r; sg=1 if w>0 else (-1)**k
            s+=c*(c1*fd(t+r,k)+c2*(-1)**j*sg*fd(abs(w),k))/m_(r)**q
        return s
    return chi_d
def full_riem(z,t,x):
    E,T,Rs,*_=A2.curvature(z,C,t,x)
    R=[[[[m_(0)]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for i,j in itertools.product(range(3),repeat=2):
        R[0][i+1][0][j+1]=E[i][j]; R[i+1][0][j+1][0]=E[i][j]; R[0][i+1][j+1][0]=-E[i][j]; R[i+1][0][0][j+1]=-E[i][j]
    for i,j,k in itertools.product(range(3),repeat=3):
        v=T(i,j,k); R[0][i+1][j+1][k+1]=v; R[i+1][0][j+1][k+1]=-v; R[j+1][k+1][0][i+1]=v; R[j+1][k+1][i+1][0]=-v
    for i,j,k,l in itertools.product(range(3),repeat=4): R[i+1][j+1][k+1][l+1]=Rs(i,j,k,l)
    return R
orig=A2.chi_d
# ---------- B3b
for z in ('1.3','1.8'):
    zf=m_(z); A2.chi_d=patched(zf,m_('0.7'),m_('0.4'))
    d=m_(10)**(-12)
    x=[1-d]+nn; Rm=full_riem(zf,x[0],x[1:]); Q=None
    y=app(Lam,x); rt=mp.sqrt(sum(c*c for c in y[1:])); A=rt; nt=[c/rt for c in y[1:]]
    # boosted field W'(v..)=W(Lam v..) at Lam x
    Ry=full_riem(zf,y[0],y[1:]); L,M=app(Lam,l4),app(Lam,m4)
    Qp=abs(contract(Ry,L,M,L,M))
    # Q(w~): own frame at w~
    aa=[nt[1],-nt[0],m_(0)]; na=mp.sqrt(sum(c*c for c in aa)); aa=[c/na for c in aa]; bb=A2.cross(nt,aa)
    lt=[m_(1)]+nt; mt=[m_(0)]+[(aa[i]+1j*bb[i])/mp.sqrt(2) for i in range(3)]
    xt=[1-d]+nt; Qt=abs(contract(full_riem(zf,xt[0],xt[1:]),lt,mt,lt,mt))
    good=abs(Qp/(A**(-zf)*Qt)-1)<m_(10)**-3; ok&=bool(good)
    print("B3b z=%s: |Q'(w)| = %s, A^-z |Q(w~)| = %s  (A=%s) %s"%(z,mp.nstr(Qp,10),mp.nstr(A**(-zf)*Qt,10),mp.nstr(A,6),"OK" if good else "FAIL"))
# ---------- B4
def sphere_mean(F,nth=8,nph=16):
    import numpy as np
    xs,ws=np.polynomial.legendre.leggauss(nth); tot=None
    for c,w in zip(xs,ws):
        c=m_(float(c)); 
        for k in range(nph):
            ph=2*mp.pi*k/nph; s=mp.sqrt(1-c*c); v=F([s*mp.cos(ph),s*mp.sin(ph),c]); f=m_(float(w))/2/nph
            tot=[f*a for a in v] if tot is None else [t+f*a for t,a in zip(tot,v)]
    return tot
mp.mp.dps=30
for z in ('1.25','1.5','2.5'):
    zf=m_(z); c1,c2=m_('0.6'),m_('-1.7')
    A2.chi_d=patched(zf,c1,c2)
    def F(x):
        h,dh,ddh=A2.tensors(zf,C,m_(0),x)
        return [-h(i,j,2)/2 for (i,j) in ((0,0),(0,1),(1,2),(2,2))]+[-h(i,j,3)/2 for (i,j) in ((0,0),(0,1),(1,2),(2,2))]
    v=sphere_mean(F); E0=[-(1+zf)*v[k]+v[k+4] for k in range(4)]
    A2.chi_d=orig; mp.mp.dps=60
    Ereg,*_=A2.curvature(zf,C,m_(1),[m_(10)**-6*c for c in nn]); mp.mp.dps=30
    ref=[c1*Ereg[i][j] for (i,j) in ((0,0),(0,1),(1,2),(2,2))]
    err=max(abs(a/b-1) for a,b in zip(E0,ref)); good=err<m_(10)**-8; ok&=bool(good)
    print("B4 z=%s: E0 from data means %s ; c1*regular solution %s ; rel. err %s %s"%(z,[mp.nstr(a,9) for a in E0],[mp.nstr(a,9) for a in ref],mp.nstr(err,3),"OK" if good else "FAIL"))
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
