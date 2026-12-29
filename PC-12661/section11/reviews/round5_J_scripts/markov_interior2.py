# Own test (reviewer J). R = 1.
# Outside r>1: rho_bar - rho harmonic, zero on the axis and at infinity (half plane, theta in (0,pi)).
# Inside B_R: ANY symmetric Markovian form with killing on the half circle r=1
#   (nonlocal conductances C_ij >= 0: handles / strips / arbitrary genus, k_i >= 0: arcs and circles of the axis,
#    absence of conductance: components of Sigma, slits).  This contains (as limits) every orbit surface and every measurable qbar.
# Exterior = lattice network in (log r, theta) -> its DtN map is an M-matrix, so the discrete maximum principle is exact.
# Adversary: maximise (1) max rho_bar on r=1, (2) |zbar^e| on r=2, (3) |Z| of a critical point in r>1.
import os, sys
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from scipy.optimize import minimize
import scipy.linalg as sla
import time
M=int(sys.argv[1]); seed=int(sys.argv[2]); what=sys.argv[3]; tmax=float(sys.argv[4])
rng=np.random.default_rng(seed)
h=np.pi/(M+1); th=h*np.arange(1,M+1); n=np.arange(1,M+1)
S=np.sin(np.outer(th,n))                  # g = S gn
Sinv=2.0/(M+1)*S.T                          # inverse
lam=2*np.arcsinh(np.sin(n*h/2))
A=S@np.diag(np.sinh(lam))@Sinv; A=(A+A.T)/2
off=A-np.diag(np.diag(A))
assert off.max()<1e-12, off.max()
b=2*np.sinh(lam[0])*np.sin(th)
iu=np.triu_indices(M,1); nc=len(iu[0])
lo,hi=-14.0,7.0
def build(x):
    C=np.zeros((M,M)); C[iu]=np.exp(x[:nc])*(np.exp(x[:nc])>1.01*np.exp(lo)); C=C+C.T
    k=np.exp(x[nc:])*(np.exp(x[nc:])>1.01*np.exp(lo))
    return A+np.diag(C.sum(1)+k)-C, C, k
def solve(x):
    B,C,k=build(x); cho=sla.cho_factor(B); g=sla.cho_solve(cho,b); return cho,g,C,k
def gradJ(cho,g,C,k,ell):
    w=sla.cho_solve(cho,ell)
    dC=-(np.subtract.outer(w,w))*(np.subtract.outer(g,g))
    return np.concatenate([dC[iu]*C[iu], -w*g*k])
def coeffs(g):
    a=Sinv@g; a[0]-=1; return a
# lattice radii: r = exp(j h) correspond to factors exp(-lam_n j); use continuous r^{-n} for n small (error O(h^2))
if what=='max':
    beta=40.
    def obj(x):
        cho,g,C,k=solve(x)
        m=g.max(); p=np.exp(beta*(g-m)); J=m+np.log(p.sum())/beta; ell=p/p.sum()
        return -J,-gradJ(cho,g,C,k,ell)
    def report(x):
        cho,g,C,k=solve(x); return g.max(), th[g.argmax()]/np.pi, k.max()
elif what=='zbar':
    r2=2.0; tg=np.linspace(0,np.pi,181)
    P=-(np.cos(np.outer(tg,n))*r2**(-n.astype(float)))   # zbar = r cos - sum a_n r^-n cos n th
    base=r2*np.cos(tg)
    beta=40.
    def obj(x):
        cho,g,C,k=solve(x); a=coeffs(g); zb=base+P@a
        m=zb.max(); p=np.exp(beta*(zb-m)); J=m+np.log(p.sum())/beta; p/=p.sum()
        ell=(p@P)@Sinv
        return -J,-gradJ(cho,g,C,k,ell)
    def report(x):
        cho,g,C,k=solve(x); a=coeffs(g); zb=base+P@a; i=np.abs(zb).argmax(); return np.abs(zb).max(), tg[i]/np.pi, g.max()
elif what=='crit':
    # follow the zero of D(om)=1+sum n a_n om^-(n+1) of largest modulus; maximise log|om|
    def zeros(a,nmax):
        c=np.zeros(nmax+2,complex); c[0]=1; c[2:nmax+2]=n[:nmax]*a[:nmax]
        return np.roots(c)
    nmax=min(M//2,30)
    def biggest(a):
        z=zeros(a,nmax); z=z[z.real*0==0]
        # physical part: om = -i Z, Z=rho+iz, rho>0: om = r e^{-i th}, th in (0,pi) -> Im om<0; zeros come in pairs om -> conj
        i=np.abs(z).argmax(); return z[i]
    def obj(x):
        cho,g,C,k=solve(x); a=coeffs(g); om=biggest(a)
        nn=n[:nmax].astype(float)
        D1=-(nn*(nn+1)*a[:nmax]*om**(-(nn+2))).sum()
        dl=-(nn*om**(-(nn+1)))/D1/om     # d log om / d a_n
        ell=np.zeros(M); ell[:nmax]=dl.real
        return -np.log(abs(om)),-gradJ(cho,g,C,k,ell@Sinv)
    def report(x):
        cho,g,C,k=solve(x); a=coeffs(g); om=biggest(a); return abs(om), (-np.angle(om))/np.pi, g.max()
elif what.startswith('b22'):
    rr=float(what.split('_')[1]); tg=np.linspace(0,np.pi,181); om=rr*np.exp(-1j*tg)
    Q=n*om[:,None]**(-(n+1.0))            # D-1 = Q a
    fac=(rr*rr-1)/4; beta=60.
    def obj(x):
        cho,g,C,k=solve(x); a=coeffs(g); d=Q@a*fac; m0=np.abs(d); m=m0.max(); p=np.exp(beta*(m0-m)); J=m+np.log(p.sum())/beta; p/=p.sum()
        ell=((p*np.conj(d)/np.maximum(m0,1e-300))@Q).real*fac@Sinv
        return -J,-gradJ(cho,g,C,k,ell)
    def report(x):
        cho,g,C,k=solve(x); a=coeffs(g); d=np.abs(Q@a)*fac; i=d.argmax(); return d.max(), tg[i]/np.pi, g.max()
t0=time.time(); best=None; it=0
while time.time()-t0<tmax:
    it+=1
    dens=10**rng.uniform(-3,-0.3)
    x=np.full(nc+M,lo+0.5); mask=rng.random(nc+M)<dens; x[mask]=rng.uniform(-6,3,mask.sum())
    x[~mask]=rng.uniform(-11,-7)
    res=minimize(obj,x,jac=True,method='L-BFGS-B',bounds=[(lo,hi)]*(nc+M),options=dict(maxiter=400,maxfun=500))
    rep=report(res.x)
    if best is None or rep[0]>best[0][0]:
        best=(rep,res.x.copy()); print(f"start {it:3d} t={time.time()-t0:5.1f}s value {rep[0]:.4f}  theta/pi {rep[1]:.3f}  aux {rep[2]:.3f}",flush=True)
print("starts",it,"best",best[0])
np.save(f"/tmp/refJ_round5/best_{what}_{M}_{seed}.npy",best[1])
