"""Independent check of the numerical horizon without Killing field (Section 14) against the five-dimensional field equations.
Reads only the list of coefficients; no reduced equation and no formula of the solver is used.  5D metric G(-r^2dv^2+2dvdr)+gamma, F=(sqrt3/2)(e dr^dv+dA) in the coordinates (v,r,x,phi1,phi2);
gamma, A from the frame components with the coframe sigma1=sin(chi)dx/(2s)+cos(chi)V, sigma2=-cos(chi)dx/(2s)+sin(chi)V, sigma3=y dphi1+x dphi2, V=s(dphi2-dphi1), chi=phi1+phi2, s=sqrt(xy).
Residuals of R_mn-2(F_mr F_n^r-g_mn F^2/6) and of the Maxwell-Chern-Simons equation in an orthonormal frame at random points.   usage: verify_nosym_5d.py coef.npz [number of points]"""
import sys,numpy as np
from itertools import permutations
from fields import *
class J:                                            # 2-jets in five variables, vectorised over points
    def __init__(s,v,g,h): s.v,s.g,s.h=v,g,h
    def __add__(a,b): return J(a.v+b.v,a.g+b.g,a.h+b.h) if isinstance(b,J) else J(a.v+b,a.g,a.h)
    __radd__=__add__
    def __mul__(a,b):
        if not isinstance(b,J): return J(a.v*b,a.g*b,a.h*b)
        o=a.g[:,None]*b.g[None]; return J(a.v*b.v,a.g*b.v+a.v*b.g,a.h*b.v+a.v*b.h+o+np.swapaxes(o,0,1))
    __rmul__=__mul__
    def fn(a,f0,f1,f2): return J(f0,f1*a.g,f1*a.h+f2*a.g[:,None]*a.g[None])
def var(i,v): N=len(v); g=np.zeros((5,N)); g[i]=1; return J(v.copy(),g,np.zeros((5,5,N)))
def emb(t):                                        # 2-jet in (x,phi1,phi2) -> (v,r,x,phi1,phi2)
    v,g,h=t; N=len(v); G=np.zeros((5,N)); H=np.zeros((5,5,N)); G[2:]=g; H[2:,2:]=h; return J(v.copy(),G,H)
def sgn(p):
    s=1; p=list(p)
    for i in range(len(p)):
        for k in range(i): s*=(1 if p[k]<p[i] else -1)
    return s
def check(D,N,seed,e=1.0,perturb=0.0):
    rng=np.random.default_rng(seed); x=rng.uniform(.03,.97,N); p1,p2=rng.uniform(0,2*np.pi,(2,N)); r=rng.uniform(.3,1.5,N); C=real_components(evaluate(D,x,p1,p2)); X=var(2,x); F1,F2=var(3,p1),var(4,p2); R=var(1,r)
    Y=-1*X+1; xy=X*Y; s=xy.fn(np.sqrt(xy.v),.5/np.sqrt(xy.v),-.25*xy.v**-1.5); is_=s.fn(1/s.v,-1/s.v**2,2/s.v**3); chi=F1+F2; c=chi.fn(np.cos(chi.v),-np.sin(chi.v),-np.cos(chi.v)); sn=chi.fn(np.sin(chi.v),np.cos(chi.v),-np.sin(chi.v)); O=0*X
    sig=[[.5*sn*is_,-1*s*c,s*c],[-.5*c*is_,-1*s*sn,s*sn],[O,Y,X]]; comp={k:emb(C[k]) for k in C if k!='imag'}
    if perturb: comp['g33']=comp['g33']*(1+perturb*X*X)
    ga=lambda a,b: comp['g%d%d'%(min(a,b)+1,max(a,b)+1)]; g=np.zeros((5,5,N)); dg=np.zeros((5,5,5,N)); ddg=np.zeros((5,5,5,5,N))                # dg[c,a,b]=d_c g_ab
    def put(a,b,t):
        for i,k in {(a,b),(b,a)}: g[i,k]=t.v; dg[:,i,k]=t.g; ddg[:,:,i,k]=t.h
    G=comp['Gam']; put(0,0,-1*(R*R*G)); put(0,1,G)
    for i in range(3):
        for k in range(i,3): put(2+i,2+k,sum((ga(a,b)*(sig[a][i]*sig[b][k]) for a in range(3) for b in range(3)),0*X))
    A=[sum((comp['A%d'%(a+1)]*sig[a][i] for a in range(3)),0*X) for i in range(3)]; k3=np.sqrt(3)/2; F=np.zeros((5,5,N)); dF=np.zeros((5,5,5,N)); F[1,0]=k3*e; F[0,1]=-k3*e
    for i in range(3):
        for k in range(3): F[2+i,2+k]=k3*(A[k].g[2+i]-A[i].g[2+k]); dF[:,2+i,2+k]=k3*(A[k].h[:,2+i]-A[i].h[:,2+k])
    gi=np.moveaxis(np.linalg.inv(np.moveaxis(g,2,0)),0,2); es=np.einsum
    low=.5*(es('acb...->cab...',dg)+es('bca...->cab...',dg)-dg)                       # Gamma_{c,ab}=(d_a g_cb+d_b g_ca-d_c g_ab)/2
    dlow=.5*(es('dacb...->dcab...',ddg)+es('dbca...->dcab...',ddg)-ddg); U=es('cdN,dabN->cabN',gi,low)
    dgi=-es('acN,ecdN,dbN->eabN',gi,dg,gi); dU=es('ecdN,dabN->ecabN',dgi,low)+es('cdN,edabN->ecabN',gi,dlow)
    Ric=es('ccabN->abN',dU)-es('bccaN->abN',dU)+es('ccdN,dabN->abN',U,U)-es('cbdN,dcaN->abN',U,U)
    Fu=es('mrN,nrN->mnN',F,es('nsN,srN->nrN',F,gi)); F2=es('abN,acN,bdN,cdN->N',F,gi,gi,F); Ei=Ric-2*(Fu-g*F2/6)
    cov=dF-es('qcmN,qnN->cmnN',U,F)-es('qcnN,mqN->cmnN',U,F); div=es('cmN,cmnN->nN',gi,cov); du=es('nqN,qN->nN',gi,div); sq=np.sqrt(abs(np.linalg.det(np.moveaxis(g,2,0)))); FF=np.zeros((5,N))
    for n in range(5):
        for p in permutations([i for i in range(5) if i!=n]): FF[n]+=sgn([n]+list(p))*F[p[0],p[1]]*F[p[2],p[3]]
    mx=[du+sg*FF/(2*np.sqrt(3)*sq) for sg in (1,-1)]
    # orthonormal (null) frame: e_-=d_r/sqrt G, e_+=(d_v+r^2/2 d_r)/sqrt G, e_a from the Cholesky factor of gamma
    fr=np.zeros((5,5,N)); sG=np.sqrt(G.v); fr[0,1]=1/sG; fr[1,0]=1/sG; fr[1,1]=r**2/2/sG; Lc=np.linalg.cholesky(np.moveaxis(g[2:,2:],2,0)); fr[2:,2:]=np.moveaxis(np.linalg.inv(Lc),0,2); co=np.moveaxis(np.linalg.inv(np.moveaxis(fr,2,0)),0,2)   # fr[A,m]=e_A^m, co[m,A]
    Ef=es('AmN,BnN,mnN->ABN',fr,fr,Ei); Rf=es('AmN,BnN,mnN->ABN',fr,fr,Ric); mf=[es('mAN,mN->AN',co,v) for v in mx]
    return abs(Ef).max(axis=(0,1)),abs(Rf).max(),[abs(v).max(axis=0) for v in mf],C['imag']
if __name__=='__main__':
    D=dict(np.load(sys.argv[1])); N=int(sys.argv[2]) if len(sys.argv)>2 else 400
    if float(D['xi'])!=1: print('coupling xi =',float(D['xi']),'is not 1: the 5D theory is not minimal supergravity')
    E,sc,M,im=check(D,N,1); print('%s: %d random points, imaginary parts %.1e'%(sys.argv[1],N,im)); q=lambda v:'max %.1e, median %.1e'%(v.max(),np.median(v))
    print('  Einstein      ',q(E),' (scale of the Ricci tensor %.1f)'%sc); print('  Maxwell-CS    ',q(M[1]),'  orientation used in the solver'); print('  control, opposite orientation: Maxwell-CS',q(M[0]))
    E,sc,M,im=check(D,N,1,perturb=.01); print('  control, g33 changed by 1 per cent of x^2: Einstein',q(E))
    D0={k:v for k,v in D.items()}; n=6
    for f in NAMES:                                 # control: drop all modes that are not invariant under K=6 d1+d2 (frame charge c: K-charge 6(m+c)+(n+c))
        c={'g3W':1,'AW':1,'gWW':2}.get(f,0); I=[i for i,(m,k,l) in enumerate(D[f+'_mnl']) if n*(int(m)+c)+int(k)+c==0]; D0[f+'_mnl'],D0[f+'_c']=D[f+'_mnl'][I],D[f+'_c'][I]
    E,sc,M,im=check(D0,N,1); print('  control, only the part invariant under K=6d1+d2: Einstein',q(E))
