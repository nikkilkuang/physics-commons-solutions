"""Sec. 2.5: the loop without frozen insertion for large y = chi |dg/dln t|, and for a slope that changes on the scale ell_0.
The two solvers were written by the fresh-context reviewer of this part (reviews/review_dynamic_loops.md); they are collected here with small changes.

grid : L_B of dyn_loops.py for g = -ln t on a logarithmic time grid, i.e. for a practically unlimited range of ln t.  The replica set {0, P_i, Q_i} may have unequal steps:
       P_i sits at t_i, Q_i (weight -1) at t_i for earlier times and at t_(i-1) for later ones; copies in one slot have the overlap g(t_i - t_(i-1)).
chain: scaling limit of (E) for uniform g and constant chi: slope -dg/dln t = s(ln t/Lam), chi = c Lam, evaluated at ln t = Lam; Lam plays the role of ell_0 ~ (mu3 g0)^(-1/2).
       slots of width 1 at the source, coarsened by the factor R away from it (R = 1: exact uniform lattice).
Printed for chain: kappa_eff = (2-F)/(2 chi^2 |J|), the reduction of J[g] divided by 2 T chi^3, and (2-F)/Lam.  If the latter stays constant, the relative change of J falls as 1/Lam.

python3 dyn_loops_log.py grid lmax R0,R1,R2 d1,d2,.. h          R: range of ln t before the source, close to it, after it;  d: grid spacing in ln t;  h: step in lambda
python3 dyn_loops_log.py chain const|cub|exp N1,N2,.. R
stored output: dyn_loops_log.out (the commands are printed there)"""
import numpy as np, sys, time
from scipy.special import digamma
EG=0.5772156649015329
# ---- logarithmic grid
def grid(R0,R1,R2,d):
    lo=np.exp(np.arange(-R0,np.log(.5)-d/2,d)); lo=np.append(lo,.5)
    k=np.arange(np.log(.5)-d,-R1-6-1e-9,-d); olo=-np.exp(k)                      # 1-t ; finer than above 1, so that the finite difference in tau_c is accurate
    ohi=np.exp(np.arange(-R1-6,R2+1e-9,d))
    o=np.concatenate([lo-1,olo,[0.],ohi]); t=np.concatenate([lo,1+olo,[1.],1+ohi]); s=len(lo)+len(olo)
    return t,o,s
class Solver:
    def __init__(S,R0,R1,R2,d):
        t,o,s=grid(R0,R1,R2,d); n=len(t); S.R1=R1; S.n=n; S.t=t; S.o=o; S.s=s
        T=np.concatenate([[0.],t]); O=np.concatenate([[-1.],o])                   # slot 0 = initial time
        M=2*n+1; slot=np.zeros(M,int); early=np.zeros(M,int); w=np.ones(M)
        for i in range(1,n+1): slot[2*i-1]=slot[2*i]=i; early[2*i-1]=i; early[2*i]=i-1; w[2*i]=-1
        TL=T.copy(); OL=O.copy(); TL[1:]=(T[1:]+T[:-1])/2; OL[1:]=(O[1:]+O[:-1])/2   # late coordinate: midpoint of the slot (second order)
        def diff(i,j):                                                            # late_i - early_j, accurate near 0 and near 1
            return np.where((TL[i]>.4)&(T[j]>.4),OL[i]-O[j],TL[i]-T[j])
        a,b=np.meshgrid(slot,slot,indexing='ij'); ea,eb=np.meshgrid(early,early,indexing='ij')
        D=np.where(a>b,diff(a,eb),np.where(a<b,diff(b,ea),1.)); S.phi=np.log(D)
        r=np.zeros(M); i=slot[1:]; r[1:]=np.log(diff(i,i-1)); S.r=r; S.phi=np.where(a==b,r[:,None],S.phi)   # copies in the same slot
        S.w=w; S.M=M; S.TL=TL; S.OL=OL
        S.err=abs(S.phi@w-r).max(); S.pw=S.phi*w[None,:]; S.iP=2*(s+1)-1; S.iQ=2*(s+1); S.Ds=-o[s-1]
    def init(S):
        e0=np.zeros(S.M); e0[0]=1; return e0+1,e0[:,None]+e0[None,:]-4
    def W(S,c,a,F):
        pc=S.phi[c]; Y=S.pw@F-S.r[:,None]*F+np.outer(pc,a); d=np.diag(F)
        return S.pw@a-S.r*a-S.r[c]*a+2*pc*(a-a[c]), Y+Y.T+S.phi*(2*F-d[:,None]-d[None,:])
    def L(S,st):
        (aP,FP),(aQ,FQ)=st; idx=2*np.arange(S.s+2,S.n+1)-1                         # P points with t>1
        f=lambda c,a,F: F[:,c]+a
        fP=f(S.iP,aP,FP); fQ=f(S.iQ,aQ,FQ); D=(fP[idx]-fQ[idx])/S.Ds; u=S.TL[S.s+2:]; o=S.OL[S.s+2:]; y=D*o/u; x=np.log(o); k=x>=-S.R1-1e-9; idx=idx[k]; y=y[k]; x=x[k]    # start well above the finest slot
        return np.sum((y[1:]+y[:-1])/2*np.diff(x))-fP[idx[0]]+FP[S.iP,0]+aP[0]      # unresolved part of the c-integral: f(coinc)-f(first distance)
    def series(S,K):
        st=[S.init(),S.init()]; out=[]
        for k in range(K+1): out.append(S.L(st)); st=[S.W(c,*q) for c,q in zip((S.iP,S.iQ),st)]
        return out
    def borel(S,lmax,h,every=1):
        st=[S.init(),S.init()]; out=[(0.,S.L(st))]; K=int(round(lmax/h))
        for k in range(K):
            new=[]
            for c,(a,F) in zip((S.iP,S.iQ),st):
                W=lambda a,F: tuple(-q for q in S.W(c,a,F))
                k1=W(a,F); k2=W(a+h/2*k1[0],F+h/2*k1[1]); k3=W(a+h/2*k2[0],F+h/2*k2[1]); k4=W(a+h*k3[0],F+h*k3[1])
                new.append((a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),F+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])))
            st=new
            if (k+1)%every==0: out.append(((k+1)*h,S.L(st)))
        return np.array(out)
class Causal(Solver):
    def setup(S):
        n=S.n; sl=np.zeros(S.M,int); sl[1:]=(np.arange(1,S.M)+1)//2; s=S.s+1; S.sl=sl
        S.mask=(sl[:,None]>=np.maximum(sl[None,:],s)); S.ma=sl>=s
        S.sw=np.arange(S.M); S.sw[1::2]+=1; S.sw[2::2]-=1                       # partner index P<->Q
        S.below=(sl[:,None]<=s)&(sl[None,:]<=s); S.belowa=sl<=s
    def proj(S,st):
        out=[]
        for a,F in st:
            a=np.where(S.ma,(a+a[S.sw])/2,a); F=np.where(S.mask,(F+F[S.sw])/2,F); F=np.where(S.mask.T,(F+F[:,S.sw])/2,F); out.append((a,(F+F.T)/2))
        (a1,F1),(a2,F2)=out; am=(a1+a2)/2; Fm=(F1+F2)/2
        out=[(np.where(S.belowa,am,a),np.where(S.below,Fm,F)) for a,F in out]; res=[]; S.viol=0
        for c,(a,F) in zip((S.iP,S.iQ),out):                                    # equal row sums (=2) of the off-diagonal field: sum_y Psi_xy = 2 for all x, sum_y Psi_cy = 2
            q=a@S.w-2*a[c]; a=a+q; eta=F@S.w-np.diag(F)+a-2; S.viol=max(S.viol,abs(q),abs(eta).max()); res.append((a,F+eta[:,None]+eta[None,:]))
        return res
    def violation(S,st):
        return max(abs(np.where(S.mask,F-F[S.sw],0)).max() for a,F in st)
    def borel(S,lmax,h,proj=True):
        S.setup(); st=[S.init(),S.init()]; out=[(0.,S.L(st))]; K=int(round(lmax/h)); S.st=st
        for k in range(K):
            new=[]
            for c,(a,F) in zip((S.iP,S.iQ),st):
                W=lambda a,F: tuple(-q for q in S.W(c,a,F))
                k1=W(a,F); k2=W(a+h/2*k1[0],F+h/2*k1[1]); k3=W(a+h/2*k2[0],F+h/2*k2[1]); k4=W(a+h*k3[0],F+h*k3[1])
                new.append((a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),F+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])))
            st=S.proj(new) if proj else new; S.vmax=max(getattr(S,'vmax',0),S.viol); out.append(((k+1)*h,S.L(st)))
        return np.array(out)
# ---- chain with coarsened slots
def dist(R,xmax):
    x=[1]
    while x[-1]<xmax: x.append(max(x[-1]+1,int(round(x[-1]*R))))
    return x
def times(c,N,R):
    lo=[0]+[x for x in dist(R,c) if x<=c/2]+[c-x for x in dist(R,c) if x<c/2]+[c]; lo=sorted(set(lo))
    if c-1 not in lo: lo=sorted(set(lo+[c-1]))
    s=lo.index(c); T=lo
    if c<N:
        hi=[c+x for x in dist(R,N) if x<=(N-c)/(1+(R-1)/2) and c+x<N]; T=lo+hi; T=T+[2*N-T[-1]-1]
    return np.array(T,float),s
def chain(T,g):
    n=len(T)-1; M=2*n+1; slot=np.zeros(M,int); early=np.zeros(M,int); w=np.ones(M)
    for i in range(1,n+1): slot[2*i-1]=slot[2*i]=i; early[2*i-1]=i; early[2*i]=i-1; w[2*i]=-1
    TL=T.copy(); TL[1:]=(T[1:]+T[:-1]+1)/2; a,b=np.meshgrid(slot,slot,indexing='ij'); ea,eb=np.meshgrid(early,early,indexing='ij')
    D=np.where(a>b,TL[a]-T[eb],np.where(a<b,TL[b]-T[ea],1.)); r=np.zeros(M); r[1:]=g(TL[slot[1:]]-T[slot[1:]-1]); phi=np.where(a==b,r[:,None],g(D)); return M,w,slot,phi,r
def evolve(T,sidx,Q,g,lmax,h,outs):
    M,w,slot,phi,r=chain(T,g); assert abs(phi@w-r).max()<1e-8*(1+abs(phi).max()); c=2*sidx-(0 if Q else 1); A=M-2; pw=phi*w; pc=phi[c]; rc=r[c]; R1=r[:,None]; sw=np.arange(M); sw[1::2]+=1; sw[2::2]-=1; s=slot[c]
    e0=np.zeros(M); e0[0]=1; a=e0+1; F=e0[:,None]+e0[None,:]-4; mask=slot[:,None]>=np.maximum(slot[None,:],s); ma=slot>=s; K=int(round(lmax/h)); o=np.zeros((K+1,2))
    def W(a,F):
        d=np.diag(F); Y=pw@F-R1*F+np.outer(pc,a); return pw@a-r*a-rc*a+2*pc*(a-a[c]), Y+Y.T+phi*(2*F-d[:,None]-d[None,:])
    for k in range(K+1):
        o[k]=F[A,c]+a[A],F[A,0]+a[0]
        if k==K: break
        k1=W(a,F); k2=W(a+h/2*k1[0],F+h/2*k1[1]); k3=W(a+h/2*k2[0],F+h/2*k2[1]); k4=W(a+h*k3[0],F+h*k3[1])
        a=a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); F=F+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        a=np.where(ma,(a+a[sw])/2,a); F=np.where(mask,(F+F[sw])/2,F); F=np.where(mask.T,(F+F[:,sw])/2,F)
        q=a@w-2*a[c]; a=a+q; eta=F@w-np.diag(F)+a-2; F=F+eta[:,None]+eta[None,:]
    return o
def LB(N,g,lmax,h,R=1.5,ncut=4,per=2):
    lo=list(range(1,min(ncut,N)+1)); x=ncut*1.
    while x<N/2: x*=2**(1/per); lo.append(int(round(x)))
    cs=sorted(set([c for c in lo if c<=N//2]+[N-c for c in lo if c<=N//2]+[N//2])); cs=[c for c in cs if 1<=c<N]; D=[]
    for c in cs:
        T,s=times(c,N,R); D.append(evolve(T,s,False,g,lmax,h,None)[:,0]-evolve(T,s,True,g,lmax,h,None)[:,0])
    T,s=times(N,N,R); own=evolve(T,s,False,g,lmax,h,None)[:,1]; last=evolve(T,s,True,g,lmax,h,None)[:,0]; D=np.array(D); c=np.array(cs,float); allc=np.arange(1,N,dtype=float); wt=lambda q:q*(N-q)/N; xq=np.log(allc/(N-allc)); xc=np.log(c/(N-c)); W1=1/wt(allc)
    # linear interpolation weights once
    Wm=np.array([np.sum(np.interp(xq,xc,np.eye(len(c))[i])*W1) for i in range(len(c))])*wt(c); return h*np.arange(len(own)),Wm@D-last+own,len(cs),len(T)
shapes={'const':(lambda u:u,lambda u:1.),'cub':(lambda u:.5*(1-1/(1+u)**2),lambda u:(1+u)**-3.),'exp':(lambda u:.5*(1-np.exp(-2*u)),lambda u:np.exp(-2*u))}
def result(shape,N,R=1.5,lmax=None,h=None,cc=(1.,3.),ncut=4,per=2):
    ell=lambda x:digamma(x)+EG; Lam=ell(float(N)); G,s=shapes[shape]; g=lambda x:-Lam*G(ell(np.asarray(x,float))/Lam); rng=abs(g(float(N))); h=h or min(.1,1.1/(2*rng+1)); lmax=lmax or max(14.,3.5*Lam); t0=time.time(); lam,L,nc,nT=LB(N,g,lmax,h,R,ncut,per); u=2-L
    k=int(round(3/h)); sl=(u[-1]-u[-1-k])/(k*h); out=[]
    for c in cc:
        chi=c*Lam; S=lam/chi; q=np.exp(-S)*u; I=np.sum((q[1:]+q[:-1])/2*np.diff(S))+np.exp(-S[-1])*(u[-1]+sl*chi); out.append(I)          # linear continuation beyond lmax
    J=directJ(g,N); return Lam,out,J,sl,nc,nT,time.time()-t0,[(2-L[int(round(z/h))]) for z in (4,8,12)]
def directJ(g,N):
    """J[g](N) = -(sum_c w_c g(N,c) g(c,0) + g^2) on the uniform lattice, for g(1) = 0"""
    j=np.arange(1,N,dtype=float); return float(-(np.sum((g(N-j)-g(N-j+1))*g(j))+g(float(N))**2))
def kappa(x,D,y):
    """kappa(y) from D = 2-L_B(-x): interpolation of D/x^2 below, linear continuation beyond the last x"""
    z2=np.pi**2/6; S=np.linspace(1e-6,60,240001); X=S*y; sl=(D[-1]-D[len(D)*3//4])/(x[-1]-x[len(D)*3//4]); r=np.concatenate([[1.],D[1:]/x[1:]**2/z2]); v=np.where(X<=x[-1],np.interp(X,x,r)*z2*X*X,D[-1]+sl*(X-x[-1])); return np.sum(np.exp(-S)*v)*(S[1]-S[0])/(2*z2*y*y)
if __name__=='__main__':
    z2=np.pi**2/6; print('$ python3 dyn_loops_log.py',' '.join(sys.argv[1:]))
    if sys.argv[1]=='grid':
        lmax=float(sys.argv[2]); R=[float(x) for x in sys.argv[3].split(',')]; ds=[float(x) for x in sys.argv[4].split(',')]; h=float(sys.argv[5]); tab=[]
        for d in ds:
            t0=time.time(); S=Causal(*R,d); o=S.borel(lmax,h); tab.append(2-o[:,1]); lam=o[:,0]; print(f'  spacing {d}: {S.M} points, {time.time()-t0:.0f} s, largest correction of the row sums per step {S.vmax:.1e}',flush=True)
        k=lambda x:int(round(x/h)); print('  x        2-L_B(-x) for each spacing')
        for x in (.5,1,2,3,4,6,8,12,16,24,32):
            if x<=lmax: print(f'  {x:5.1f} ',' '.join(f'{t[k(x)]:9.4f}' for t in tab))
        for A,B in ((4,8),(8,16),(16,24),(24,32)):
            if B<=lmax: print(f'  slope between x={A} and {B}:',' '.join(f'{(t[k(B)]-t[k(A)])/(B-A):8.3f}' for t in tab))
        print('  kappa(y) for each spacing')
        for y in (.25,.5,1,2,4,8,16,32): print(f'  {y:5.2f} ',' '.join(f'{kappa(lam,t,y):8.3f}' for t in tab))
        if len(sys.argv)>6: np.save(sys.argv[6],np.column_stack([lam]+tab))
    else:
        shape=sys.argv[2]; R=float(sys.argv[4]) if len(sys.argv)>4 else 1.5; print('  slope s(u) = '+{'const':'1','cub':'(1+u)^-3','exp':'exp(-2u)'}[shape]+'; coarsening factor',R); print('        N     Lam    kappa_eff, (2-F)/Lam for chi = Lam    the same for chi = 3 Lam')
        for N in [int(x) for x in sys.argv[3].split(',')]:
            Lam,out,J,sl,nc,nT,tm,chk=result(shape,N,R); print(f'  {N:7d}  {Lam:6.3f}  '+'          '.join(f'{o/(-2*(q*Lam)**2*J):7.4f} {o/Lam:8.4f}' for q,o in zip((1.,3.),out))+f'     ({nc} sources, {nT} slots, {tm:.0f} s)',flush=True)
