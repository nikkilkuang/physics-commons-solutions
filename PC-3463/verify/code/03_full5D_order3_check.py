"""Substitute the slowly rotating solution through O(alpha^3) into the FULL five-dimensional field equations
      R_mn = 2(F_ma F_n^a - g F^2/6),   d*F + (2 lam/sqrt3) F^F = 0
   (curvature computed from the 5x5 metric; no use of the reduced Lagrangian).  At a point x0 the functions are replaced
   by their 2-jets in x; b3(x0), b3'(x0) are ARBITRARY numbers and b3'' is eliminated with L b3 = S3.
   Expected: residuals scale as alpha^4 (ratio 2^4=16 or higher even power when alpha doubles) for the true equation, and
   as alpha^3 (ratio 8) if S3 is deliberately perturbed."""
import sympy as sp, mpmath as mp, pickle, time, sys
from cas import *
mp.mp.dps=60; t0=time.time(); d=pickle.load(open('pert.pkl','rb'))
def run(U,V,la,X0,al,spoil=0,b3v=mp.mpf('0.37'),b3p=mp.mpf('-1.21')):
    sub={u:sp.Rational(U),v:sp.Rational(V),lam:sp.Rational(la)}; qn=sub[u]*sub[v]
    lpn=mp.log(1-mp.mpf(sub[v].p)/sub[v].q*mp.mpf(sub[v].p)/sub[v].q/(mp.mpf(sub[u].p)/sub[u].q)**2)
    X0=sp.Rational(X0); ln=mp.log(1-mp.mpf((sub[v]**2/X0).p)/(sub[v]**2/X0).q)
    num=lambda e: mp.mpf(sp.N(e.subs(sub).subs(x,X0).subs(lp,sp.Float(lpn,60)),60))
    def jet(L):                                                 # value, first, second derivative of element of ring
        out=[]
        for _ in range(3): out.append(sum(num(c)*ln**k for k,c in enumerate(L))); L=der(L)
        return out
    h,F2,P2,S=[jet(d[k]) for k in ('h2','F2','P2','S3')]
    fj=jet([De/x**2]); Dj=jet([De/4]); b1j=jet([b1])
    c=jet([De/x]); r=num(-1/x-3*q**2/x**3+2*lam*q/x**2)
    b3pp=(S[0]*(1+spoil)-c[1]*b3p-r*b3v)/c[0]
    T=sp.Symbol('T')                                            # T=x-x0
    ser=lambda j: j[0]+j[1]*T+j[2]*T**2/2
    al=mp.mpf(al); x0=mp.mpf(X0.p)/X0.q
    toS=lambda e: sum(sp.Float(cc,55)*T**k for k,cc in enumerate(e))
    def mul2(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(3)]
    tay=lambda j:[j[0],j[1],j[2]/2]
    one=[mp.mpf(1),mp.mpf(0),mp.mpf(0)]
    def comb(a,b,k): return [p+k*r_ for p,r_ in zip(a,b)]
    Xs=[x0,mp.mpf(1),mp.mpf(0)]
    F_=mul2(tay(fj),comb(one,tay(F2),al**2)); B_=mul2([c_/4 for c_ in Xs],comb(one,tay(h),al**2)); A_=[c_/4 for c_ in Xs]
    P_=mul2(tay(Dj),comb(one,tay(P2),al**2)); bt=[al*p+al**3*r_ for p,r_ in zip(tay(b1j),[b3v,b3p,b3pp/2])]
    def inv2(a):
        i0=1/a[0]; i1=-a[1]*i0**2; i2=-(a[2]*i0+a[1]*i1)*i0; return [i0,i1,i2]
    iP=inv2(P_); G_=mul2(mul2(mul2(A_,A_),mul2(F_,B_)),mul2(iP,iP))
    s3=mp.sqrt(3); a_=[s3*c_ for c_ in bt]; lan=mp.mpf(sub[lam].p)/sub[lam].q; kap=2*lan/s3
    qn_=mp.mpf(qn.p)/qn.q; Qn=s3*qn_/8; Jn=al*num(J1)
    a2=mul2(a_,a_); a3=mul2(a2,a_)
    E_=mul2(mul2(F_,iP),[Qn-kap*a2[0],-kap*a2[1],-kap*a2[2]])                    # E = phi'+w a'
    wp=mul2(mul2(mul2(F_,iP),inv2(B_)),[Jn+4*Qn*a_[0]-mp.mpf(4)/3*kap*a3[0],4*Qn*a_[1]-mp.mpf(4)/3*kap*a3[1],4*Qn*a_[2]-mp.mpf(4)/3*kap*a3[2]])
    w0=mp.mpf('0.3')*al; w_=[w0,wp[0],wp[1]/2]                                   # w(x0) arbitrary
    ap=[a_[1],2*a_[2],mp.mpf(0)]
    php=[E_[k]-mul2(w_,ap)[k] for k in range(2)]; ph_=[mp.mpf(0),php[0],php[1]/2]
    # ------- 5D geometry with exact polynomials in T, evaluated at T=0; theta symbolic then numeric -------
    th=sp.Symbol('th'); C,Sn=sp.cos(th),sp.sin(th)
    f_={n:toS(e) for n,e in dict(F=F_,G=G_,A=A_,B=B_,w=w_,ph=ph_,a=a_).items()}
    F,G,A,B,w,ph,a=[f_[k] for k in ('F','G','A','B','w','ph','a')]
    g=sp.Matrix([[-F+B*w**2,0,0,-B*w*C,-B*w],[0,G,0,0,0],[0,0,A,0,0],[-B*w*C,0,0,A*Sn**2+B*C**2,B*C],[-B*w,0,0,B*C,B]])
    Ap=[ph,0,0,a*C,a]; X=[sp.Symbol('t'),T,th,sp.Symbol('p1'),sp.Symbol('p2')]; th0=sp.Rational(7,10)
    ev=lambda e: mp.mpf(sp.N(e.subs(th,th0).subs(T,0),55)) if e!=0 else mp.mpf(0)
    N=5; rg=range(N)
    g0=mp.matrix(5,5); dg=[mp.matrix(5,5) for _ in rg]; ddg=[[mp.matrix(5,5) for _ in rg] for _ in rg]
    dA=mp.matrix(5,5); ddA=[mp.matrix(5,5) for _ in rg]
    for i in rg:
        for j in (1,2): dA[j,i]=ev(sp.diff(Ap[i],X[j]))                          # dA[j,i]=d_j A_i
        for j in (1,2):
            for k in (1,2): ddA[k][j,i]=ev(sp.diff(Ap[i],X[j],X[k]))
        for j in rg:
            g0[i,j]=ev(g[i,j])
            for k in (1,2):
                dg[k][i,j]=ev(sp.diff(g[i,j],X[k]))
                for l in (1,2): ddg[k][l][i,j]=ev(sp.diff(g[i,j],X[k],X[l]))
    gi=g0**-1
    Gl=lambda l,j,k:(dg[k][l,j]+dg[j][l,k]-dg[l][j,k])/2                         # Gamma_{l jk}
    Gam=[[[sum(gi[i,l]*Gl(l,j,k) for l in rg) for k in rg] for j in rg] for i in rg]
    dgi=[-(gi*dg[m_]*gi) for m_ in rg]
    dGl=lambda m_,l,j,k:(ddg[m_][k][l,j]+ddg[m_][j][l,k]-ddg[m_][l][j,k])/2
    dGam=lambda m_,i,j,k: sum(dgi[m_][i,l]*Gl(l,j,k)+gi[i,l]*dGl(m_,l,j,k) for l in rg)
    Ric=mp.matrix(5,5)
    for j in rg:
        for k in rg: Ric[j,k]=sum(dGam(i,i,j,k)-dGam(k,i,i,j) for i in rg)+sum(Gam[i][i][l]*Gam[l][j][k]-Gam[i][k][l]*Gam[l][i][j] for i in rg for l in rg)
    Fd=mp.matrix(5,5)
    for i in rg:
        for j in rg: Fd[i,j]=dA[i,j]-dA[j,i]
    Fm=Fd*gi.T                                                                    # F_i^k = F_ij g^{jk}
    Fu=gi*Fd*gi.T; F2_=sum(Fd[i,j]*Fu[i,j] for i in rg for j in rg)
    Ein=mp.matrix(5,5)
    for i in rg:
        for j in rg: Ein[i,j]=Ric[i,j]-2*(sum(Fm[i,k]*Fd[j,k] for k in rg)-F2_*g0[i,j]/6)
    # orthonormal-ish normalisation: use mixed components g^{ik}E_kj, all O(1)
    Emix=gi*Ein; eins=max(abs(Emix[i,j]) for i in rg for j in rg)
    detg=mp.det(g0); sq=mp.sqrt(-detg); dls=[sum(gi[i,j]*dg[m_][i,j] for i in rg for j in rg)/2 for m_ in rg]   # d ln sqrt(-g)
    dF=[mp.matrix(5,5) for _ in rg]
    for m_ in (1,2):
        for i in rg:
            for j in rg: dF[m_][i,j]=(ddA[m_][i,j] if i in(1,2) else 0)-(ddA[m_][j,i] if j in(1,2) else 0)
    def dFu(m_): return dgi[m_]*Fd*gi.T+gi*dF[m_]*gi.T+gi*Fd*dgi[m_].T
    dFuu={m_:dFu(m_) for m_ in (1,2)}
    div=[sum(dFuu[m_][m_,n_]+dls[m_]*Fu[m_,n_] for m_ in (1,2)) for n_ in rg]       # nabla_m F^{mn}
    from itertools import permutations
    cs=[mp.mpf(0)]*5
    for p in permutations(rg):
        sgn=1
        for i in rg:
            for j in range(i): sgn*= -1 if p[j]>p[i] else 1
        cs[p[0]]+=sgn*Fd[p[1],p[2]]*Fd[p[3],p[4]]
    # d*F + (2lam/sqrt3) F^F=0  <=>  nabla_m F^{mn} = (orientation sign) * (2lam/sqrt3)/4 * eps^{nabcd}F_ab F_cd / sqrt(-g)
    res=[max(abs(div[n_]+o*2*lan/s3/4*cs[n_]/sq) for n_ in rg) for o in (1,-1)]
    return eins,res[0],res[1]
if __name__=='__main__':
    tests=[('2','1','0','6'),('3','2','0','19/2'),('2','1','1/3','6'),('2','1','1','7')]
    for tcase in tests:
        r1=run(*tcase,'1e-6'); r2=run(*tcase,'2e-6')
        print('u,v,lam,x0=',tcase,' max|Einstein|, max|Maxwell|(two orientations):',[mp.nstr(t,4) for t in r1],' ratio(2a/a):',[mp.nstr(b/a,6) for a,b in zip(r1,r2)])
    for tcase in tests[:1]:
        r1=run(*tcase,'1e-6',spoil=mp.mpf('0.01')); r2=run(*tcase,'2e-6',spoil=mp.mpf('0.01'))
        print('CONTROL, S3 spoiled by 1%:',[mp.nstr(t,4) for t in r1],' ratio:',[mp.nstr(b/a,6) for a,b in zip(r1,r2)])
    print('time %.0fs'%(time.time()-t0))
