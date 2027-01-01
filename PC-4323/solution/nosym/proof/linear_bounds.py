"""Certified bounds for the matrices of the weighted operator L (polynomial coefficients of degree DX, assembled exactly up to rounding).
 1. sigma:  |p - L~*K~p| <= sigma |p|_X  for p in V_M, K~: V_M -> V_M1 (any matrix), |p|_X^2 = sum (l(l+2)+nu)|p_l|^2 ; norms k_i of K~ (E w, w, b, E b) from |.|_X
 2. Galerkin inverse K^ on V_M1: norms (w,b,Ew,Eb) <- (f2,f1), |1-L_V K^| ; defects (1-P)L~K^ (rows w / rows b) <- (f2,f1)
The numbers written to out.json are bounds for the EXACT matrices of the form with the given polynomial coefficients: |T-exact|(v,u) <= rho |v|_H1 |u|_H1, |v|_H1^2=|Ev|^2+|v|^2 <= (n(n+2)+1)|v|^2
 in degree <= n, is added to every bound (rho2 for the transposed matrix).
All matrix products are computed in floating point; |computed - exact| <= gamma_n |A||B| entrywise. A bound |A|_2 <= s is proved from a factorisation s^2 - A^T A = C C^T + (small residual).
usage: linear_bounds.py bilinear52.pkl M1 M out.json"""
import sys,json,time; from galerkin import *; from pointwise import loadF; from bilinear import Clist,blocks; import scipy.linalg as sl
NU=20.; gam=lambda n: n*U/(1-n*U)
t_=time.time(); say=lambda *a: print('[%.0f]'%(time.time()-t_),*a,flush=True); fro=lambda A: float(np.sqrt(np.einsum('ij,ij->',A,A,optimize=True)))*(1+(A.size+10)*U)
def lammax(S,e,name=''):
    """rigorous upper bound of the largest eigenvalue of a symmetric matrix A with |S-A|_2 <= e (S computed)"""
    n=len(S); S=.5*(S+S.T); x=np.random.default_rng(0).standard_normal(n); lam=0.
    for k in range(60): y=S@x; lam=np.linalg.norm(y)/np.linalg.norm(x); x=y/np.linalg.norm(y)
    s=lam
    for f in (1e-3,1e-2,.05,.2,1.):
        s=lam*(1+f)+1e-300; A=-S; A[np.arange(n),np.arange(n)]+=s
        try: C=np.linalg.cholesky(A)
        except np.linalg.LinAlgError: continue
        res=fro(C@C.T-A)+gam(n+3)*fro(C)**2+4*U*(s*np.sqrt(n)+fro(S)); return s+res+e
    raise RuntimeError('no bound')
def norm2(A,errF=0.,name=''):
    """|A|_2 for a computed matrix A (error |A-exact|_F <= errF)"""
    if A.size==0: return errF
    B=A if A.shape[0]>=A.shape[1] else A.T; S=B.T@B; return float(np.sqrt(lammax(S,gam(B.shape[0]+2)*fro(B)**2))+errF)
class Gram:
    """accumulates A^T A for a matrix given in slices of rows"""
    def __init__(s,n): s.S=np.zeros((n,n)); s.f=0.; s.m=0
    def add(s,A): s.S+=A.T@A; s.f+=fro(A)**2; s.m+=A.shape[0]
    def norm(s,errF=0.): return float(np.sqrt(lammax(s.S,gam(s.m+200)*s.f))+errF)
def main(fx,M1,M,fout,types=MAIN):
    X=loadF(fx); C=Clist(); DX=max(F.n for F in X.values()); E=blocks(X); J=M1+DX; Bv=UB(MAIN,M1,11); Bu=UB(MAIN,J,11); o=dict(DX=DX,M1=M1,M=M,nu=NU,E=E.tolist()); say('degrees',M1,J,'dimensions',Bv.N,Bu.N)
    Bs=UB(MAIN,min(M1,8),11); fa,info=assemble(Bv,Bu,X,C,say,absolute=True); ops_=2*(info['Nx']+info['terms']+info['J']+60); rho=gam(ops_)*fa; o['rho']=rho; hJ,h1M=np.sqrt(J*(J+2)+1.)*(1+1e-12),np.sqrt(M1*(M1+2)+1.)*(1+1e-12); say('rounding error of the matrix entries: relative to H1 x H1 norms (Frobenius) %.1e'%rho,info)
    T=assemble(Bv,Bu,X,C,say); one=lambda B: np.isin(B.ty,[i for i,t in enumerate(B.types) if t[0] in ('a3','q','a')]); ov,ou=one(Bv),one(Bu); lv,lu=Bv.lv.astype(float),Bu.lv.astype(float)
    pos={}; [pos.setdefault((it,al,be),k) for it,bl in enumerate(Bu.blk) for (i,al,be,nl,k,f) in bl]; V=np.concatenate([np.arange(pos[it,al,be],pos[it,al,be]+nl) for it,bl in enumerate(Bv.blk) for (i,al,be,nl,k,f) in bl]); assert np.array_equal(Bu.lv[V],Bv.lv) and np.array_equal(Bu.ty[V],Bv.ty)
    nv,nJ=T.shape; step=16384; sl_=[slice(i,min(i+step,nJ)) for i in range(0,nJ,step)]
    # --- 1. sigma
    G=np.zeros((nv,nv)); rn=np.zeros(nv)
    for q in sl_: Tq=T[:,q]; G+=Tq@Tq.T; rn+=(Tq**2).sum(1)
    say('Gram matrix'); D=np.sqrt(rn); pv=np.where(lv<=M)[0]; P=V[pv]; c=sl.cho_factor(G/D[:,None]/D[None],lower=True,overwrite_a=True,check_finite=False); K=sl.cho_solve(c,T[:,P]/D[:,None],check_finite=False)/D[:,None]; del G,c; say('K~'); N=np.sqrt(lv[pv]*(lv[pv]+2)+NU); KN=K/N[None]; g=Gram(len(pv))
    for q in sl_:
        R=-(T[:,q].T@KN); i=np.where((P>=q.start)&(P<q.stop))[0]; R[P[i]-q.start,i]+=1/N[i]; g.add(R)
    er=gam(nv+3)*(np.sqrt((1/N**2).sum())+np.sqrt(nv)*fro(np.abs(KN)*D[:,None]))*(1+1e-6); o['sigma']=g.norm(er); say('sigma %.5f (rounding %.1e)'%(o['sigma'],er)); del g
    h1=np.sqrt(lv*(lv+2)); o['kt']=dict(Ew=norm2(KN[~ov]*h1[~ov][:,None]),w=norm2(KN[~ov]),b=norm2(KN[ov]),Eb=norm2(KN[ov]*h1[ov][:,None])); say('norms of K~ from X:',o['kt']); o['sigma']+=hJ*rho*sum(o['kt'].values()); del K,KN,R
    # --- 2. Galerkin inverse
    LV=T[:,V].copy(); del T; Ki=np.linalg.inv(LV); I_=-(LV@Ki); I_[np.arange(nv),np.arange(nv)]+=1; o['Delta']=fro(I_)+gam(nv+3)*fro(LV)*fro(Ki); say('Galerkin inverse, |1-L_V K^| <= %.1e'%o['Delta']); col=dict(f2=~ov,f1=ov); rows=dict(w=(~ov,None),b=(ov,None),Ew=(~ov,h1),Eb=(ov,h1)); o['K']={}
    for a,(r,h) in rows.items():
        for f,cc in col.items(): A=Ki[np.ix_(r,cc)]; o['K'][a+'<-'+f]=norm2(A if h is None else A*h[r][:,None]*(1+4*U))
    say('norms of the Galerkin inverse',o['K']); o['Delta']+=h1M*rho*sum(o['K'].values())
    del LV,I_
    fa,info=assemble(Bu,Bv,X,C,say,absolute=True); rho2=gam(2*(info['Nx']+info['terms']+info['J']+60))*fa; o['rho2']=rho2; say('rounding error of the transposed matrix %.1e'%rho2); TB=assemble(Bu,Bv,X,C,say); hi=np.where(lu>M1)[0]; o['d']={}
    for nm,rr in (('rows2',hi[~ou[hi]]),('rows1',hi[ou[hi]])):
        g={f:Gram(int(cc.sum())) for f,cc in col.items()}; e2=0.
        for i in range(0,len(rr),step):
            t=TB[rr[i:i+step]]; Z=t@Ki; e2+=fro(t)**2
            for f,cc in col.items(): g[f].add(Z[:,cc])
        er=gam(nv+3)*np.sqrt(e2)*fro(Ki)
        for f in col: o['d'][nm+'<-'+f]=g[f].norm(er)+hJ*rho2*sum(o['K'][a+'<-'+f] for a in rows)
        say(nm,'defects',{f:o['d'][nm+'<-'+f] for f in col},'(rounding %.1e, %.1e)'%(er,hJ*rho2*max(sum(o['K'][a+'<-'+f] for a in rows) for f in col)))
    say('sigma %.6f, |1-L_V K^| <= %.2e (including the rounding errors of the matrix)'%(o['sigma'],o['Delta'])); json.dump(o,open(fout,'w'),indent=1); say('written',fout)
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
