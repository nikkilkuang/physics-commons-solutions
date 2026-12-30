# Numerical test of Prop. 4.3: solutions of L_0 k = DEin(k)+3k-1/2 Lie_{div k} g_0 = 0 on de Sitter (f=1-r^2), regular at the horizon r=1,
# type l even/odd: how fast do they blow up at r->0 ?  (Prop. 4.3 says: none is O(r^delta) with delta>-1.)
import sympy as sp, numpy as np
src=open('reviews/scratch_R8/kernelS.py').read()
head=src.split("if __name__")[0]
modes=open('reviews/scratch_R8/modes.py').read().split("l,m=int(sys.argv[1])")[0].replace("f=1-2/r","f=1-r**2")
head=head.replace("src=open('reviews/scratch_R8/modes.py').read().split(\"l,m=int(sys.argv[1])\")[0]\nexec(src)","")
exec(modes); exec(head)
def DEinL(k):   # DEin+3 at an Einstein metric with Ric=3g
    R=DRic(k); trk=sum(g0i[a_,a_]*k[a_,a_] for a_ in range(4))
    DR=sum(g0i[a_,a_]*R[a_,a_] for a_ in range(4))-3*trk
    return R-3*k-sp.Rational(1,2)*DR*g0
DEin=DEinL
def analyse0(l,par,rmin,N):
    M,fn=system(l,par); n=len(fn); names=[str(F.func) for F in fn]
    fM=[sp.lambdify(r,sp.simplify(m_),'numpy') for m_ in M]
    t,D=cheb(N)                       # t=1 -> r=rmin ; t=-1 -> r=1
    a_=np.log(1/rmin); rr=np.exp(-(t+1)/2*a_); drdt=-rr*a_/2
    D1=np.diag(1/drdt)@D; D2=D1@D1; K=np.zeros((n*(N+1),)*2)
    sc=[rr if nm in('I','P') else np.ones_like(rr) for nm in names]
    for iq,rq in enumerate(rr):
        rq2=min(rq,1-1e-13); m2,m1,m0=[np.array(g_(rq2),float) for g_ in fM]
        for i in range(n):
            row=np.zeros(n*(N+1))
            for j in range(n): row[j*(N+1):(j+1)*(N+1)]=(m2[i,j]*D2[iq]+m1[i,j]*D1[iq]+m0[i,j]*np.eye(N+1)[iq])*sc[j]
            K[i*(N+1)+iq]=row/np.abs(row).max()
    sv,Vt=np.linalg.svd(K)[1:]; o=np.argsort(sv); s_=sv[o]
    nn=int(np.argmax(s_[1:2*n+2]/np.maximum(s_[:2*n+1],1e-300)))+1
    V=Vt[o[:nn]].T; near=np.concatenate([np.arange(N+1)[rr>0.4]+j*(N+1) for j in range(n)]); end=np.array([j*(N+1) for j in range(n)])
    Rn=np.linalg.qr(V[near])[1]; sw=np.linalg.svd(V[end]@np.linalg.inv(Rn)*np.sqrt(len(near)))[1]
    return nn,s_[nn-1],s_[nn],(sw[-1] if len(sw)==nn else 0.)
for l in (0,1,2,3):
    for par in ('even','odd'):
        if l==0 and par=='odd': continue
        r1_,r2_=analyse0(l,par,0.05,50),analyse0(l,par,0.0125,64)
        print('l=%d %-4s regular at horizon: %d,%d; slowest blow-up at r=1/20: %.3e, r=1/80: %.3e => exponent %.2f'%(l,par,r1_[0],r2_[0],r1_[3],r2_[3],-np.log(r2_[3]/r1_[3])/np.log(4) if r1_[3]>0 and r2_[3]>0 else float('nan')))
