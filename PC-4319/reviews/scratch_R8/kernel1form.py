# Numerical test of Lemma 4.5: regular solutions of div(Lie_xi g_S)=0, type l, even (a,b) and odd (p): growth at infinity
import sympy as sp, numpy as np
src=open('reviews/scratch_R8/kernelS.py').read().split("def system(l,par):")[0]
exec(src)
src2=open('reviews/scratch_R8/kernelS.py').read()
exec("def cheb(N):"+src2.split("def cheb(N):")[1].split("def analyse")[0])
def system1(l,par):
    Y=Yreal(l,0); dY=grad(Y); sY=stargrad(Y)
    fn=[a,b] if (par=='even' and l>=1) else ([a] if par=='even' else [p])
    aa=a if a in fn else 0; bb=b if b in fn else 0; pp=p if p in fn else 0
    xi=[0,aa*Y,bb*dY[0]+pp*r**2*sY[0],bb*dY[1]+pp*r**2*sY[1]]
    w=div2(lie(xi))
    eqs=[]
    if par=='even':
        eqs.append(at(w[1])/at(Y))
        if l>=1: eqs.append(at(w[2])/at(dY[0]))
    else: eqs.append(at(w[3])/at(sY[1])/r**2)
    n=len(fn)
    return [sp.Matrix(n,n,lambda i,j: coef(eqs[i],fn,j,o)) for o in (2,1,0)],fn
def analyse1(l,par,Rmax,N):
    M,fn=system1(l,par); n=len(fn); names=[str(F.func) for F in fn]
    fM=[sp.lambdify(r,sp.simplify(m_*r**2),'numpy') for m_ in M]
    t,D=cheb(N); a_=np.arcsinh(Rmax-2); u=(t+1)/2*a_; rr=2+np.sinh(u); drdt=np.cosh(u)*a_/2
    D1=np.diag(1/drdt)@D; D2=D1@D1; K=np.zeros((n*(N+1),)*2)
    sc=[rr if nm=='b' else (1/rr if nm=='p' else np.ones_like(rr)) for nm in names]   # |xi|: a, b/r, p r
    for iq,rq in enumerate(rr):
        rq2=max(rq,2+1e-13); m2,m1,m0=[np.array(g_(rq2),float) for g_ in fM]
        for i in range(n):
            row=np.zeros(n*(N+1))
            for j in range(n): row[j*(N+1):(j+1)*(N+1)]=(m2[i,j]*D2[iq]+m1[i,j]*D1[iq]+m0[i,j]*np.eye(N+1)[iq])*sc[j]
            K[i*(N+1)+iq]=row/np.abs(row).max()
    sv,Vt=np.linalg.svd(K)[1:]; o=np.argsort(sv); s_=sv[o]
    nn=int(np.argmax(s_[1:2*n+2]/np.maximum(s_[:2*n+1],1e-300)))+1
    V=Vt[o[:nn]].T; near=np.concatenate([np.arange(N+1)[rr<6]+j*(N+1) for j in range(n)]); end=np.array([j*(N+1) for j in range(n)])
    Rn=np.linalg.qr(V[near])[1]; sw=np.linalg.svd(V[end]@np.linalg.inv(Rn)*np.sqrt(len(near)))[1]
    return nn,s_[nn-1],s_[nn],sw[-1]
for l in (0,1,2,3):
    for par in ('even','odd'):
        if l==0 and par=='odd': continue
        A1=analyse1(l,par,40,70); A2=analyse1(l,par,160,90)
        print('l=%d %-4s regular solutions %d; smallest size at r=40: %.3e, r=160: %.3e => growth exponent %.2f'%(l,par,A1[0],A1[3],A2[3],np.log(A2[3]/A1[3])/np.log(4)))
