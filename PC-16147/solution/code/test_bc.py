"""Definition-level check of an exact pole: rebuild psi as a sum of outgoing waves from the four centres and test psi=0 on
every sphere surface at random points. No translation theorem, no sector matrices are used in the evaluation."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import sys, numpy as np
from scipy.special import sph_harm_y
from exact import *
import tetra
from test_exact2_dense import dense
def polish(X,k):
    f=lambda k:(lambda m:m[np.argmin(np.abs(m-1))])(np.linalg.eigvals(dense(X,k)))-1
    a,b=k,k+1e-4; fa,fb=f(a),f(b)
    for _ in range(8):
        c=b-fb*(b-a)/(fb-fa); a,fa,b=b,fb,c; fb=f(b)
        if abs(fb)<1e-13: break
    return b
irr=sys.argv[1]; k0=complex(sys.argv[2]); k=k0.real; L=int(np.ceil(k+4.5*k**(1/3)+8)); M=int(np.ceil(k/6+3*k**(1/3)+6)); d=6.0
X=Exact(d,irr,L,M); kz=polish(X,k0); T=dense(X,kz); w,V=np.linalg.eig(T); i=np.argmin(np.abs(w-1)); beta=np.zeros((X.dim,M+1,L+1,1),complex); idx=tuple(np.array(X.free).T); beta[idx+(0,)]=V[:,i]
X.setk(kz)
# amplitudes scattered at sphere 0 by the wave coming from sphere i: c = -t G_z beta^{i0} (surface-scaled by h_l on both sides)
def trans(be):
    out=np.empty_like(be)
    for m in range(M+1):
        out[:,m]=np.moveaxis(X.PA[m]@((X.PB[m]*X.H)@np.moveaxis(be[:,m],0,1).reshape(L+1,-1)),0,1).reshape(X.dim,L+1,1)
    return -out
c=trans(beta)                      # components in the basis of V diagonal for sigma, scaled: c_l = h_l(k) * coefficient
C=tetra.centers(d); D=tetra.IRREPS[irr]; VV=X.V
def realharm(l,m,n):               # arrays over points
    th=np.arccos(np.clip(n[:,2],-1,1)); ph=np.arctan2(n[:,1],n[:,0]); return sph_harm_y(l,m,th,ph)
def outgoing(pts,comp):
    """sum over the 12 directed pairs (i->j): waves leaving sphere j after arrival from i ; comp: unit vector in V_alpha"""
    tot=np.zeros(len(pts),complex); done=set()
    for gi,g in enumerate(tetra.PERMS):
        pr=(g[0],g[1])
        if pr in done: continue
        done.add(pr); j=g[1]; Rg=tetra.OMAT[gi]@X.R                 # wave travelled 0->1, now leaves sphere g(1)
        a=VV.T@D[gi].T@comp                                          # component along comp of D(g) c, c in the sigma basis
        r=pts-C[j]; rr=np.linalg.norm(r,axis=1); n=(r/rr[:,None])@Rg; H=np.array([sph_h_all(L,kz*x) for x in rr])/X.hl[None]
        for v in range(X.dim):
            if abs(a[v])<1e-14: continue
            for m in range(0 if X.eta[v]>0 else 1,M+1):
                for l in range(m,L+1):
                    cc=c[v,m,l,0]
                    if abs(cc)<1e-16: continue
                    y=realharm(l,m,n); s=(-1)**m; y=y.real if m==0 else np.sqrt(2)*s*(y.real if X.eta[v]>0 else y.imag)
                    tot+=a[v]*cc*H[:,l]*y
    return tot
rng=np.random.default_rng(3); comp=np.ones(X.dim)/np.sqrt(X.dim) if X.dim>1 else np.ones(1); comp=comp+0.3*np.arange(X.dim); mx=[];ref=[]
for s in range(4):
    n=rng.normal(size=(12,3)); n/=np.linalg.norm(n,axis=1)[:,None]; f=-C[s]/np.linalg.norm(C[s]); n[:6]=n[:6]*0.35+f; n/=np.linalg.norm(n,axis=1)[:,None]
    mx.append(np.abs(outgoing(C[s]+n,comp)).max()); ref.append(np.abs(outgoing(C[s]+1.12*n,comp)).max())
print(irr,"pole %.8f%+.8fi"%(kz.real,kz.imag),"L",L,"M",M,"max|psi| on the 4 surfaces:",' '.join('%.1e'%x for x in mx)," max|psi| at r=1.12:",' '.join('%.1e'%x for x in ref),flush=True)
