"""Second-order conformal perturbation theory on the cylinder for the spin-2 quasi-primary descendant O of the polarization
V=sqrt2 cos(phi), h=hbar=x_p/2, in the S^1/Z_2 orbifold.  Perturbation: Phi=e^{i a} O + e^{-i a} Obar ; a=0 row geometry, a=pi/2 diagonal.
delta x_j = gamma*2cos(a)*M_jj - gamma^2 (S_j - S_0),  gamma ~ L^{-x_p}.  Divergent mode sums are defined by zeta regularisation (non-integer powers)."""
import numpy as np, mpmath as mp
mp.mp.dps=70
NM=260
def ser_pow(alpha,n=NM):            # (1-z)^alpha
    c=[mp.mpf(1)]
    for k in range(1,n): c.append(c[-1]*(k-1-alpha)/k)
    return c
def mul(a,b):
    n=min(len(a),len(b)); A=np.array(a[:n],dtype=object);B=b[:n]; r=[mp.mpf(0)]*n
    for i in range(n): r[i]=mp.fdot(a[:i+1],b[i::-1])
    return r
def add(*t): return [mp.fsum(x) for x in zip(*t)]
def sc(c,a): return [c*x for x in a]
def const(c,n=NM): return [mp.mpf(c)]+[mp.mpf(0)]*(n-1)
def sh(a,k): return [mp.mpf(0)]*k+a[:len(a)-k]
def coeffs(x):
    q2=mp.mpf(x); q=mp.sqrt(q2); a=mp.mpf(3)/(2*(q2+1)); return q,a,mp.mpf(1)/2-a*q2,2*q2+mp.mpf(1)/2-3*a*q2   # q,a,c2,b
def untw(x,p,s1,s2):
    """series a_n,b_n,m_n for in-state charge p, first operator charge s1 q (at z), second s2 q (at 1)"""
    q,a,c2,b=coeffs(x); q1,q2=s1*q,s2*q; c11,c12=q1*(1-a),q2*(1-a); i1,i2,i3,i4=[ser_pow(-k) for k in (1,2,3,4)]
    A1=add(const(p),sc(-q2,sh(i1,1))); A1p=add(const(-p),sc(-q2,sh(i2,2))); A2=add(const(p),sc(q1,i1)); A2p=add(const(-p),sc(-q1,i2))
    C=sh(i2,1); C1p2=sc(2,sh(i3,2)); C12p=sc(-2,sh(i3,1)); C1p2p=sc(-6,sh(i4,2))
    Mz=add(sc(c11,A1p),sc(c2,mul(A1,A1)),const(-b/12)); M1=add(sc(c12,A2p),sc(c2,mul(A2,A2)),const(-b/12)); G=ser_pow(q1*q2)
    UU=add(mul(M1,Mz),sc(c11*c12,C1p2p),sc(2*c11*c2,mul(A2,C1p2)),sc(2*c2*c12,mul(A1,C12p)),sc(4*c2**2,mul(mul(A1,A2),C)),sc(2*c2**2,mul(C,C)))
    return mul(G,UU),G,mul(G,Mz),mul(G,M1)
def twis(x):
    """same in the twisted sector, series in s=sqrt z, charges +q (z), -q (1); without the factor 4^{-q^2}"""
    q,a,c2,b=coeffs(x); q1,q2=q,-q; c11,c12=q1*(1-a),q2*(1-a)
    def inv(k):   # 1/(1-s^2)^k
        c=ser_pow(-k,NM//2+1); r=[mp.mpf(0)]*NM
        for i in range(NM//2): r[2*i]=c[i]
        return r
    j1,j2,j3,j4=[inv(k) for k in (1,2,3,4)]
    A1=add(const(-q1/2),sc(-q2,sh(j1,1))); A1p=add(const(3*q1/8),sc(q2/2,sh(j1,1)),sc(-q2,sh(j2,3)))
    A2=add(const(-q2/2),sc(q1,sh(j1,1))); A2p=add(const(3*q2/8),sc(-q1/2,sh(j1,1)),sc(-q1,sh(j2,1)))
    half=mp.mpf(1)/2
    # D(w,z)=1/2 (sqrt(w/z)+sqrt(z/w))/(w-z)^2 ; products with z, z^2 at w=1, s=sqrt z
    C=sc(half,add(sh(j2,1),sh(j2,3)))
    # z^2 d_z D at w=1: 1/2[(-1/2 z^{1/2}+1/2 z^{3/2})/(1-z)^2 + 2 (z^{3/2}+z^{5/2})/(1-z)^3]
    C1p2=sc(half,add(sc(-half,sh(j2,1)),sc(half,sh(j2,3)),sc(2,sh(j3,3)),sc(2,sh(j3,5))))
    # z d_w D at w=1: 1/2[(1/2 z^{1/2}-1/2 z^{3/2})/(1-z)^2 - 2 (z^{1/2}+z^{3/2})/(1-z)^3]
    C12p=sc(half,add(sc(half,sh(j2,1)),sc(-half,sh(j2,3)),sc(-2,sh(j3,1)),sc(-2,sh(j3,3))))
    # z^2 d_w d_z D at w=1
    C1p2p=sc(half,add(sc(-half/2,sh(j2,1)),sc(-half/2,sh(j2,3)),sc(1,sh(j3,1)),sc(-1,sh(j3,3)),sc(1,sh(j3,3)),sc(-1,sh(j3,5)),sc(-6,sh(j4,3)),sc(-6,sh(j4,5))))
    v0=c2/8-b/12
    Mz=add(sc(c11,A1p),sc(c2,mul(A1,A1)),const(v0)); M1=add(sc(c12,A2p),sc(c2,mul(A2,A2)),const(v0))
    # [(1+s)/(1-s)]^{q^2}
    u=ser_pow(-q*q); v=[(-1)**k*c for k,c in enumerate(ser_pow(q*q))]; G=mul(u,v)
    UU=add(mul(M1,Mz),sc(c11*c12,C1p2p),sc(2*c11*c2,mul(A2,C1p2)),sc(2*c2*c12,mul(A1,C12p)),sc(4*c2**2,mul(mul(A1,A2),C)),sc(2*c2**2,mul(C,C)))
    u0=c11*3*q1/8+c2*(q1*q1/4+mp.mpf(1)/8)-b/12
    return mul(G,UU),G,mul(G,Mz),mul(G,M1),u0
def regsum(t,E0,dE,lead,n0=0,nfit=22):
    """zeta-regularised sum_{n>=n0} t_n/(E0+dE n); t_n/(..) ~ sum_k c_k (n+d)^{lead-k}, d=E0/dE"""
    d=mp.mpf(E0)/dE; f=[t[n]/(E0+dE*n) for n in range(n0,len(t))]; N=len(f); ns=[n0+i for i in range(N)]
    pts=[int(N-1-round(j*(N*0.6)/nfit)) for j in range(nfit)]; A=mp.matrix(nfit,nfit); B=mp.matrix(nfit,1)
    for i,p in enumerate(pts):
        X=(ns[p]+d); B[i]=f[p]/X**lead
        for k in range(nfit): A[i,k]=(mp.mpf(100)/X)**k
    c=mp.lu_solve(A,B); M=N-30
    s=mp.fsum(f[:M])
    for k in range(nfit): s+=c[k]*mp.mpf(100)**k*mp.zeta(k-lead,ns[M]+d)
    return s
def regsum_multi(t,E0,dE,fams,n0=1,K=11):
    """as regsum, with several asymptotic families (sign,lead): t_n/(..) ~ sum_fam sign^n sum_k c_k (n+d)^{lead-k}"""
    d=mp.mpf(E0)/dE; f=[t[n]/(E0+dE*n) for n in range(n0,len(t))]; N=len(f); nu=K*len(fams)
    pts=[int(N-1-round(j*(N*0.65)/nu)) for j in range(nu)]; pts=[p-((j%2)^((p)%2)) if False else p-(j%2) for j,p in enumerate(pts)]; pts=sorted(set(pts)); 
    while len(pts)<nu:
        c=[p for p in range(N-1,0,-1) if p not in pts][0]; pts.append(c)
    A=mp.matrix(nu,nu); B=mp.matrix(nu,1)
    for i,p in enumerate(pts):
        X=n0+p+d; B[i]=f[p]
        for a,(sg,ld) in enumerate(fams):
            for k in range(K): A[i,a*K+k]=(sg**(n0+p))*(X/100)**(ld-k)
    c=mp.lu_solve(A,B); M=N-40; s=mp.fsum(f[:M]); m0=n0+M; eps=mp.mpf(10)**(-25)
    for a,(sg,ld) in enumerate(fams):
        for k in range(K):
            e=k-ld+eps; pre=c[a*K+k]*mp.mpf(100)**(e)
            if sg>0: s+=pre*mp.zeta(e,m0+d)
            else: s+=pre*(-1)**m0*mp.mpf(2)**(-e)*(mp.zeta(e,(m0+d)/2)-mp.zeta(e,(m0+d+1)/2))
    return s
def S_all(x):
    """returns dict of S_j = (S^{ab}_j , S^{mm}_j) with S_j(alpha)=cos(2 alpha) S^{ab}+S^{mm} (products <j|H|k><k|H|j>; the diagonal perturbation is anti-Hermitian), and u0-related first-order element of sigma"""
    x=mp.mpf(x); q=mp.sqrt(x); out={}
    def pair(a,b,m,m2,E0,dE,la,lm,n0=0,sha=0):
        ab=[2*a[n]*b[n] for n in range(len(a))]; mm=[2*m[n]*m2[n] for n in range(len(a))]
        return regsum(ab,E0,dE,la,n0),regsum(mm,E0,dE,lm,n0)
    # identity
    a,b,m,m1=untw(x,mp.mpf(0),1,-1); r=pair(a,b,m,m1,x,2,2*x+1,2*x+1); out['0']=r
    # polarization k=1
    p=q; au=untw(x,p,1,-1); ad=untw(x,p,-1,1); af=untw(x,p,-1,-1)
    ru=pair(*au,2*(p*q+x/2),2,2*x+1,2*x+1); rd=pair(*ad,2*(-p*q+x/2),2,2*x+1,2*x+1); rf=pair(*af,2*(-p*q+x/2),2,-2*x+1,-2*x+1)
    out['p']=tuple((ru[i]+rd[i])/2+rf[i]/2 for i in (0,1))
    # energy k=2
    p=2*q; au=untw(x,p,1,-1); ad=untw(x,p,-1,1); ru=pair(*au,2*(p*q+x/2),2,2*x+1,2*x+1); rd=pair(*ad,2*(-p*q+x/2),2,2*x+1,2*x+1); out['t']=tuple((ru[i]+rd[i])/2 for i in (0,1))
    # plaquette (0,1): left P=1/(2q), right -P ; channel +q: left level n, right level n+1 ; energy 1+x+2n ; channel -q mirror image
    P=1/(2*q); L=untw(x,P,1,-1); R=untw(x,-P,1,-1)
    ab=[L[0][n]*R[1][n+1]+L[1][n]*R[0][n+1] for n in range(NM-1)]; mm=[2*L[2][n]*R[2][n+1] for n in range(NM-1)]
    # n=-1 term of the left level does not exist; total of the two channels (each 1/2) gives one full channel; first right level 0 has no left partner
    out['pl']=(regsum(ab,1+x,2,2*x+1),regsum(mm,1+x,2,2*x+1))
    a,b,m,m1,u0=twis(x); f=mp.mpf(4)**(-2*x)
    ab=[4*a[s]*b[s] for s in range(NM)]; mm=[4*m[s]*m1[s] for s in range(NM)]
    fam=[(1,2*x+1),(1,-2*x+1),(-1,mp.mpf(1))]; out['s']=(f*regsum_multi(ab,0,1,fam),f*regsum_multi(mm,0,1,fam)); out['s_K9']=(f*regsum_multi(ab,0,1,fam,K=9),f*regsum_multi(mm,0,1,fam,K=9)); out['u']=mp.sqrt(2)*mp.mpf(4)**(-x)*u0
    return out
if __name__=='__main__':
    import sys
    x=mp.mpf('0.218'); a,b,m,m1=untw(x,mp.mpf(0),1,-1); print('identity channel a_n',[mp.nstr(t,6) for t in a[:5]],'\n m (two orders)',[mp.nstr(t,8) for t in m[:5]],[mp.nstr(t,8) for t in m1[:5]])
    a,b,m,m1,u0=twis(x); print('twisted a_s',[mp.nstr(t,6) for t in a[:6]],'u0^2',mp.nstr(u0**2,6),'\n m',[mp.nstr(t,8) for t in m[:6]],[mp.nstr(t,8) for t in m1[:6]])
