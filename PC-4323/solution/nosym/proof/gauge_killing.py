"""Positivity of the quadratic form b(X,X) = int 1/2 |D_i X|^2 + 1/2 [3/2 (p.X)^2 + 6 (b.X)^2 - v1 |X|^2]  (p=s phi_i, b=s z A_i, v1=s^2 V1)
on vector fields X (components in the orthonormal frame) in the two sectors im=0 (invariant under a,b, odd under complex conjugation) and im=1 (invariant): if |b(X,v)| <= kappa |X|_1 |v|_1 for all v (|.|_1: H^1 norm), then X=0.
usage: gauge_killing.py pointwise fields40.pkl r tB lamB2 gy,gu out1.json | gauge_killing.py matrix fields64.pkl DX M1 M out1.json nu kappa out.json [output file for the coefficient polynomials]"""
import sys,json,os; from pointwise import *

def data(S,G,ix):
    o=[]
    for k in ('P','N','kap','p','b','v1'): V,Q=S[k].vals(G,ix); o.append(V[0]); evs.append(float(np.sqrt((Q[0].e**2).sum())))
    a=np.concatenate(o); return np.ascontiguousarray(a.reshape(len(a),-1).T)
J1=JT[:,7:10,7:10].copy()
@nb.njit(cache=True,fastmath=False)
def mat12(f,t,lam2,J1,B,S,P,N,X):
    S[:]=0.
    for i in range(3):
        for j in range(3):
            a=0.;b=0.
            for k in range(6): a+=B[k,i,j]*f[k]
            for k in range(9): b+=B[k,i,j]*f[6+k]
            P[i,j]=a;N[i,j]=b
    kap=f[15:18];p=f[18:21];bb=f[21:24];v1=f[24]
    for i in range(3):
        for k in range(3):
            for m in range(3): X[i,k,m]=N[i,0]*J1[0,k,m]+N[i,1]*J1[1,k,m]+N[i,2]*J1[2,k,m]
            X[i,k,k]+=kap[i]
    for a in range(3):
        for b in range(a+1):
            q=P[0,a]*P[0,b]+P[1,a]*P[1,b]+P[2,a]*P[2,b]
            for k in range(3): S[3*a+k,3*b+k]=.5*t*q-(1. if a==b else 0.)
        for k in range(3):
            for m in range(3): S[9+m,3*a+k]=.5*t*(P[0,a]*X[0,k,m]+P[1,a]*X[1,k,m]+P[2,a]*X[2,k,m])
    for m in range(3):
        for n in range(m+1):
            q=0.
            for i in range(3):
                for k in range(3): q+=X[i,k,m]*X[i,k,n]
            S[9+m,9+n]=.5*t*(q+1.5*p[m]*p[n]+6*bb[m]*bb[n]-(v1 if m==n else 0.))+(lam2 if m==n else 0.)
@nb.njit(parallel=True,cache=True,fastmath=False)
def scan12(V,t,lam2,J1,B,G0,G1,nth):
    n=V.shape[0]; lo=np.full(nth,1e300); hi=np.full(nth,1e300)
    for h in nb.prange(nth):
        S=np.empty((12,12)); A=np.empty((12,12)); X=np.empty((3,3,3)); P=np.empty((3,3)); N=np.empty((3,3)); v=np.empty(12); f=np.empty(25)
        for i in range(h*n//nth,(h+1)*n//nth):
            f[:]=V[i]; mat12(f,t,lam2,J1,B,S,P,N,X)
            for k in range(12):
                for l in range(k+1): A[k,l]=-S[k,l]
                A[k,k]+=G1[k]; S[k,k]-=G0[k]
            q=chol(A,12,v); hi[h]=min(hi[h],q); q=chol(S,12,v); lo[h]=min(lo[h],q)
            if lo[h]<=0 or hi[h]<=0: break
    return lo,hi
def errB(S,t):
    e={k:S[k].eps+1e-10 for k in ('P','N','kap','p','b','v1')}; m={k:S[k].sup for k in e}; q2=np.sqrt(2.); A=np.array([m['P'],q2*m['N']+m['kap']]); dA=np.array([e['P'],q2*e['N']+e['kap']]); E=t*np.outer(A,dA); E[1,1]+=.5*t*(3*m['p']*e['p']+12*m['b']*e['b']+e['v1']); E=.5*(E+E.T); d=np.array([10.,1.]); return (E@d)/d
def lmi(S,rr,t,lam2,G1v):
    nb.set_num_threads(NT); DF=max(S[k].n for k in ('P','N','kap','p','b','v1')); G=CGrid.cover(2*DF,rr,nmax=DF); L=G.loss(2*DF); dl=(L-1)/2*(1+1e-9); E=errB(S,t); f=lambda v: np.concatenate([np.full(9,v[0]),np.full(3,v[1])]); G1=f(G1v); G0=(f(E)+dl*G1+1e-6)/(1+dl)*(1+1e-9)+1e-9; say('grid',G.shape,'loss %.4f'%L,'error part',E,'G0',G0[[0,9]],'G1',G1[[0,9]]); lo=hi=1e300
    for c,ix in enumerate(chunks(G,max(1,int(2e7//(G.n1*G.N2))))): a,b=scan12(data(S,G,ix),t,lam2,J1,B9,G0,G1,4*NT); lo,hi=min(lo,a.min()),min(hi,b.min()); assert lo>0 and hi>0,(ix,lo,hi)
    say('smallest pivots %.2e %.2e'%(lo,hi)); assert max(evs)<1e-10; print('VERIFIED: t b(X,X) - |EX|^2 + lam2 |X|^2 >= 0 pointwise with t=%.3f lam2=%.2f'%(t,lam2)); return dict(tB=t,lB=lam2,grid=list(G.shape),loss=float(L),verified=True)
def fieldsB(S,n,r):
    d={k:(S[k],0) for k in ('P','N','kap','p','b','v1')}; D=2*max(F.n for F,o in d.values()); X={}; pick=lambda *k:{q:d[q] for q in k}
    def nd(name,f,keys,kind): X[name]=node(f,pick(*keys),kind,0,0,n,D,r=r,Dq=n+D//2+20,name=name)
    nd('PP',lambda q: es('ia...,ib...->ab...',q['P'][0],q['P'][0]),'P','M6'); nd('PN',lambda q: es('ia...,il...->al...',q['P'][0],q['N'][0]),'PN','M9'); nd('Pk',lambda q: es('ia...,i...->a...',q['P'][0],q['kap'][0]),('P','kap'),'V'); nd('NN',lambda q: es('il...,im...->lm...',q['N'][0],q['N'][0]),'N','M6'); nd('k2',lambda q: es('i...,i...->...',q['kap'][0],q['kap'][0]),('kap',),'S')
    nd('SB',lambda q: 1.5*es('i...,j...->ij...',q['p'][0],q['p'][0])+6.*es('i...,j...->ij...',q['b'][0],q['b'][0])+(-1.)*es('ij,...->ij...',I3,q['v1'][0]),('p','b','v1'),'M6'); return X
def ClistB():
    C={}; I=np.eye(3); z=lambda: np.zeros((4,3,4,3))
    def lst(nm,f,n): C[nm]=[f(np.eye(n)[k]).reshape(12,12) for k in range(n)]
    def fPP(x): o=z(); o[1:,:,1:,:]=.5*np.einsum('ab,kl->akbl',np.tensordot(x,B9[:6],1),I); return o
    def fPN(x): o=z(); q=.5*np.einsum('al,lkm->akm',np.tensordot(x,B9,1),J1); o[1:,:,0,:]=q; o[0,:,1:,:]=np.einsum('akm->mak',q); return o
    def fPk(x): o=z(); q=.5*np.einsum('a,kl->akl',x,I); o[1:,:,0,:]=q; o[0,:,1:,:]=np.einsum('akl->lak',q); return o
    def fNN(x): o=z(); o[0,:,0,:]=.5*np.einsum('lm,lak,mab->kb',np.tensordot(x,B9[:6],1),J1,J1); return o
    def fk2(x): o=z(); o[0,:,0,:]=.5*x[0]*I; return o
    def fS(x): o=z(); o[0,:,0,:]=.5*np.tensordot(x,B9[:6],1); return o
    for nm,f,n in (('PP',fPP,6),('PN',fPN,9),('Pk',fPk,3),('NN',fNN,6),('k2',fk2,1),('SB',fS,6)): lst(nm,f,n)
    return C
def crit(o,kap,ce,M,nu,tB,lB):
    """x0 of the lemma (|X| <= x0 |X|_nu) for the constants of a sector, and the number (lB+nu) x0^2 + tB kappa that must be < 1"""
    sg,dd=o['sigma'],(kap+ce+o['rho'])*o['k1']; La=(M+1.)*(M+3.)+nu; x=La**-.5
    rhs=lambda x: (1/La+La*(sg*x+dd)**2/4 if La*(sg*x+dd)/2<1 else sg*x+dd)*(1+1e-12)
    for it in range(200): x=np.sqrt(rhs(x))*(1+1e-9)
    assert rhs(x)<=x*x; return float(x),float(((lB+nu)*x*x+tB*kap)*(1+1e-12))
t_=time.time(); say=lambda *a: print('[%.0f]'%(time.time()-t_),*a,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='pointwise': o=lmi(loadF(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),[float(v) for v in sys.argv[6].split(',')]); json.dump(o,open(sys.argv[7],'w'),indent=1)
    else:
        from linear_bounds import gam,fro,norm2; from galerkin import UB,KILL,assemble
        import scipy.linalg as sl; from linear_bounds import Gram
        S=loadF(sys.argv[2]); DX,M1,M=[int(v) for v in sys.argv[3:6]]; pw=json.load(open(sys.argv[6])); assert pw['verified']; tB,lB=pw['tB'],pw['lB']; nu,kap=[float(v) for v in sys.argv[7:9]]; f=sys.argv[10] if len(sys.argv)>10 else ''
        X=fieldsB(S,DX,2.5)
        if f: pickle.dump({k:(F.save(),F.sup) for k,F in X.items()},open(f,'wb'))
        C=ClistB(); e={k:F.eps for k,F in X.items()}; q2=np.sqrt(2.); E=np.array([[.5*e['PP'],.5*(q2*e['PN']+e['Pk'])],[.5*(q2*e['PN']+e['Pk']),.5*(2*e['NN']+e['k2']+e['SB'])]]); ce=float(max(E.sum(1))); say('error of the coefficients',E.tolist(),'c_e %.2e'%ce); out=dict(tB=tB,lB=lB,nu=nu,kappa=kap,ce=ce,DX=DX,M1=M1,M=M)
        for im in (0,1):
            Bv=UB(KILL[im],M1,3); Bu=UB(KILL[im],M1+DX,3); fa,info=assemble(Bv,Bu,X,C,say,absolute=True); rho=gam(2*(info['Nx']+info['terms']+info['J']+60))*fa; T=assemble(Bv,Bu,X,C,say); lv,lu=Bv.lv.astype(float),Bu.lv.astype(float)
            pos={}; [pos.setdefault((it,al,be),k) for it,bl in enumerate(Bu.blk) for (i,al,be,nl,k,f_) in bl]; V=np.concatenate([np.arange(pos[it,al,be],pos[it,al,be]+nl) for it,bl in enumerate(Bv.blk) for (i,al,be,nl,k,f_) in bl]); assert np.array_equal(Bu.lv[V],Bv.lv); nv,nJ=T.shape
            G=T@T.T; D=np.sqrt(np.diag(G)); pv=np.where(lv<=M)[0]; P=V[pv]; c=sl.cho_factor(G/D[:,None]/D[None],lower=True); K=sl.cho_solve(c,T[:,P]/D[:,None])/D[:,None]; N=np.sqrt(lv[pv]*(lv[pv]+2)+nu); KN=K/N[None]; R=-(T.T@KN); R[P,np.arange(len(pv))]+=1/N; g=Gram(len(pv)); g.add(R)
            er=gam(nv+3)*(np.sqrt((1/N**2).sum())+np.sqrt(nv)*fro(np.abs(KN)*D[:,None]))*(1+1e-6); sg=g.norm(er); k1=norm2(KN*np.sqrt(lv*(lv+2)+1)[:,None])*(1+1e-12); T0=np.linalg.eigvalsh(.5*(T[:,V]+T[:,V].T))[:3]; o=out['sector%d'%im]=dict(sigma=sg,k1=k1,rho=rho,lowest=T0.tolist())
            for kp in (1e-3,5e-3,1e-2,1.5e-2,2e-2): x,q=crit(o,kp,ce,M,nu,tB,lB); say('sector im=%d'%im,T.shape,'sigma %.5f k1 %.3f rounding %.1e ; kappa %.4f : 1/x0 %.3f , (lamB^2+nu) x0^2 + tB kappa = %.4f'%(sg,k1,rho,kp,1/x,q))
            x,q=crit(o,kap,ce,M,nu,tB,lB); say('lowest Galerkin eigenvalues (not used)',T0); assert q<1; o.update(x0=x,q=q)
        print('VERIFIED: |b(X,v)| <= %.1e |X|_1 |v|_1 for all v implies X=0, in both sectors'%kap); json.dump(out,open(sys.argv[9],'w'),indent=1)
