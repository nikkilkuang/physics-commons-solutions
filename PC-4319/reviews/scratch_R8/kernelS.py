# Independent numerical test of Prop. 4.6 (and of Lemma 4.5): solutions of L_S k = DEin(k)-1/2 Lie_{div k} g_S = 0 that are regular at r=2,
# for type l, even (A,B,I,J,G) and odd (P,Q). Which combinations decay at infinity?
import sympy as sp, numpy as np, sys
src=open('reviews/scratch_R8/modes.py').read().split("l,m=int(sys.argv[1])")[0]
exec(src)
def div2(k):  # (div k)_b = g^{ac} nabla_c k_ab
    out=[]
    for b in range(4):
        s=0
        for a in range(4):
            s+=g0i[a,a]*(sp.diff(k[a,b],X[a])-sum(G0[d][a][a]*k[d,b]+G0[d][a][b]*k[a,d] for d in range(4)))
        out.append(sp.simplify(s))
    return out
c0,s0=sp.Rational(3,5),sp.Rational(4,5)
def at(expr): # value at a generic point theta with cos=3/5, sin=4/5
    e_=sp.expand_trig(expr); return sp.simplify(e_.subs({sp.sin(th):s0,sp.cos(th):c0}))
def coef(eq,fn,j,o):
    # replace functions and derivatives by independent symbols, then differentiate (eq is linear)
    reps=[];sy={}
    for jj,g_ in enumerate(fn):
        for q in (2,1,0):
            sy[jj,q]=sp.Symbol('u_%d_%d'%(jj,q)); reps.append((sp.diff(g_,r,q) if q else g_,sy[jj,q]))
    e2=eq
    for a_,b_ in reps: e2=e2.subs(a_,b_)
    return sp.simplify(sp.diff(e2,sy[j,o]))
def system(l,par):
    Y=Yreal(l,0); dY=grad(Y); sY=stargrad(Y); H=hessS(dY); SS=hessS(sY); SS=SS+SS.T
    if par=='even': fn=[A,B,I,J,Gm] if l>=2 else ([A,B,I,J] if l==1 else [A,B,J])
    else: fn=[P,Q] if l>=2 else [P]
    kw={'A':A,'B':B,'I':I,'J':J,'G':Gm,'P':P,'Q':Q}
    kw={n:F for n,F in kw.items() if F in fn}
    k=tensor(Y,**kw)
    E=DEin(k)-sp.Rational(1,2)*lie(div2(k))
    eqs=[]
    if par=='even':
        eqs.append(at(E[0,0])/(f*at(Y))); eqs.append(at(E[1,1])*f/at(Y))
        if l>=1: eqs.append(at(E[1,2])/at(dY[0]))
        a11,a12=at(Y),at(H[0,0]); a21,a22=at(Y)*s0**2,at(H[1,1])
        b1,b2=at(E[2,2])/r**2,at(E[3,3])/r**2
        if l>=2:
            D_=a11*a22-a12*a21
            eqs.append((b1*a22-a12*b2)/D_); eqs.append((a11*b2-a21*b1)/D_)
        else: eqs.append(b1/a11)
    else:
        eqs.append(at(E[1,3])/at(sY[1]))
        if l>=2: eqs.append(at(E[2,3])/at(SS[0,1])/r**2)
    n=len(fn); M=[]
    for o in (2,1,0):
        M.append(sp.Matrix(n,n,lambda i,j: coef(eqs[i],fn,j,o)))
    return M,fn
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N); c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1)
    X_=np.tile(x,(N+1,1)).T; dX=X_-X_.T; D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1)); return x,D
def analyse(l,par,Rmax,N):
    M,fn=system(l,par); n=len(fn)
    names=[str(F.func) for F in fn]
    fM=[sp.lambdify(r,sp.simplify(m_*r**2),'numpy') for m_ in M]
    # variable xi=log r scaled? use t in [-1,1] with r=2+ (Rmax-2)*sinh-type map
    t,D=cheb(N); a_=np.arcsinh((Rmax-2)/1.0); u=(t+1)/2*a_; rr=2+np.sinh(u); drdt=np.cosh(u)*a_/2
    D1=np.diag(1/drdt)@D; D2=D1@D1
    K=np.zeros((n*(N+1),n*(N+1)))
    # rescale unknown functions so that they are orthonormal components: I=r*Ihat, P=r*Phat
    sc=[rr if nm in('I','P') else np.ones_like(rr) for nm in names]
    for iq,rq in enumerate(rr):
        rq2=rq if rq>2 else 2.0
        m2,m1,m0=[np.array(g_(rq2),float) if rq2>2 else np.array(sp.Matrix(sp.limit(e_,r,2) for e_ in (M[q]*r**2*(1)) ).reshape(n,n),float) if False else np.array(g_(2+1e-13) if rq2==2 else g_(rq2),float) for q,g_ in enumerate(fM)]
        for i in range(n):
            nrm=0
            row=np.zeros(n*(N+1))
            for j in range(n):
                row[j*(N+1):(j+1)*(N+1)]=(m2[i,j]*D2[iq]+m1[i,j]*D1[iq]+m0[i,j]*np.eye(N+1)[iq])*sc[j]
            if rq2==2: row=row*1e-13 if np.abs(row).max()>1e10 else row
            K[i*(N+1)+iq]=row/np.abs(row).max()
    U,sv,Vt=np.linalg.svd(K)
    order=np.argsort(sv); 
    k0=0
    s_sorted=sv[order]
    # number of null vectors: largest gap
    gaps=s_sorted[1:n*2+3]/np.maximum(s_sorted[:n*2+2],1e-300); 
    nn=int(np.argmax(gaps[:2*n+1]))+1
    V=Vt[order[:nn]].T
    near=np.concatenate([np.arange(N+1)[rr<6]+j*(N+1) for j in range(n)]); 
    end=np.array([j*(N+1) for j in range(n)])   # t=1 -> r=Rmax index 0
    Qn,Rn=np.linalg.qr(V[near]); W=V[end]@np.linalg.inv(Rn)*np.sqrt(len(near))
    sw=np.linalg.svd(W)[1]
    if len(sw)<nn: sw=np.r_[sw,np.zeros(nn-len(sw))]
    print('l=%d %-4s unknowns %d, regular solutions found %d (sv %.1e | next %.1e); size at r=%g of the most decaying regular solution (normalised on [2,6]): %.2e, next %s'%(l,par,n,nn,s_sorted[nn-1],s_sorted[nn],Rmax,sw[-1],np.array2string(sw[-2:-3:-1],precision=2) if nn>1 else '-'))
    return sw
if __name__=='__main__':
    for l in (0,1,2,3):
        for par in ('even','odd'):
            if l==0 and par=='odd': continue
            for Rm,N in ((40,70),(160,90)): analyse(l,par,Rm,N)
