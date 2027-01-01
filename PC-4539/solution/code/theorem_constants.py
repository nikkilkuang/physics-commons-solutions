"""Constants of Theorem 1 (solution.md, Section 3), scalar model.  Usage: theorem_constants.py L [L ...]   (about 10 s per L)
gamma(psi)=(G^psi_m)_{m in B}, alpha_psi=-G^psi_0, B = 7 vectors; exponent a=1.4.
 C_J = B_a sup_tau E_psi[|sin(tau,gamma)|^{1-a}/|gamma|],  B_a = sqrt(pi) Gamma((a-1)/2)/Gamma(a/2)
 C_1 = E_psi|1-alpha|^{-(a-1)} * int_0^inf e^{-z}(1+alpha_max|1-z|)^{a-1} dz          (upper bound of sup_y E[phi(sigma'_j)|sigma_j=y]/phi(y))
 C_2 = sup_y' E_psi int d delta p(delta|y'+alpha delta) phi(y'+alpha delta)/phi(y')
 C   = sqrt[(C_1+2^{a-1}C_J)(C_2+2^{a-1}C_J)],   s_0(T)=1/T+ln T+ln(|B|C).
All psi integrals use Gauss-Legendre nodes clustered at the integrable singularities (zeros of 1-alpha, located by root finding; the direction tau||gamma(psi0))."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, kernel
from scipy.special import gamma as Gam
from scipy.optimize import brentq, minimize
B=[(0,0),(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)]; a=1.4; H=np.pi/2; x,w=np.polynomial.legendre.leggauss(40); t=.5*(x+1)
def run(L):
    P=np.linspace(0,H,129)[:-1]; g=np.array([[k[m[0]%L,m[1]%L] for m in B] for k in (kernel.ob_kernel(L,p) for p in P)]); f=np.fft.fft(g,axis=0)/128; n=np.fft.fftfreq(128,1/128); keep=np.abs(n)<50; f=f[keep]; n=n[keep]
    cur=lambda psi,d=0:((np.exp(4j*np.multiply.outer(psi,n))*(4j*n)**d)@f).real
    grid=(np.arange(20000)+.5)*H/20000; G=cur(grid); G1=cur(grid,1); G2=cur(grid,2); al=-G[:,0]; beta=lambda p:1+cur(np.array([p]))[0,0]
    kap=np.sqrt(np.maximum((G**2).sum(1)*(G1**2).sum(1)-(G*G1).sum(1)**2,0)).min(); i=np.where((1-al)*(1-np.roll(al,-1))<0)[0]; z=np.array([brentq(beta,grid[k],grid[k]+H/20000,xtol=1e-15) for k in i]); sl=np.array([cur(np.array([q]),1)[0,0] for q in z])
    def mesh(pts,slopes=None):                                          # nodes clustered (power 7) at both ends of every interval between consecutive pts (periodic); returns psi, weight, beta computed without cancellation
        e=np.append(pts,pts[0]+H); out=[]
        for k in range(len(pts)):
            h=(e[k+1]-e[k])/2; d=h*t**7; ww=h*7*t**6*.5*w
            for p0,sg,s in ((e[k],1,0 if slopes is None else slopes[k]),(e[k+1],-1,0 if slopes is None else slopes[(k+1)%len(pts)])):
                psi=p0+sg*d; b=1+cur(psi)[:,0]; b=np.where(d<1e-6,s*sg*d,b) if slopes is not None else b; out.append((psi,ww/H,b,sg*d))
        return [np.concatenate(v) for v in zip(*out)]
    ps,wt,be,_=mesh(z,sl); alq=1-be
    # C_J: maximum on the curve tau=gamma(psi0); off-curve directions are smaller (random search below)
    def onc(p0):
        q,wq,_,d=mesh(np.array([p0])); g0=cur(np.array([p0]))[0]; g1=cur(np.array([p0]),1)[0]; u=g0/np.linalg.norm(g0); Gq=cur(q); ng=np.linalg.norm(Gq,axis=1); per=Gq-np.outer(Gq@u,u); per=np.where((np.abs(d)<1e-6)[:,None],np.outer(d,g1-(g1@u)*u),per); return (wq*(np.linalg.norm(per,axis=1)/ng)**(1-a)/ng).sum()
    Ba=np.sqrt(np.pi)*Gam((a-1)/2)/Gam(a/2); jc=max(onc(p) for p in np.linspace(0,H,121)[:-1]); ng=np.linalg.norm(G,axis=1); gh=G/ng[:,None]; rng=np.random.default_rng(1)
    I=lambda v:(np.maximum(1-(gh@(v/np.linalg.norm(v)))**2,1e-14)**((1-a)/2)/ng).mean(); jo=max(-minimize(lambda v:-I(v),gh[rng.integers(20000)]+.3*rng.normal(size=7),method='Nelder-Mead',options=dict(maxiter=200)).fun for _ in range(8))
    CJ=Ba*jc; zz=np.linspace(0,60,600001); C1=(wt*np.abs(be)**(1-a)).sum()*np.trapezoid(np.exp(-zz)*(1+al.max()*np.abs(1-zz))**(a-1),zz)
    v=np.concatenate([[0],np.geomspace(1e-9,60,1500)]); mid=.5*(v[1:]+v[:-1]); dw=np.diff(v)
    def C2(yp):                                                          # E_psi (1/alpha) sum_{sgn y} int d|y| phi(y) e^{-z}1{z>0}, z=z0+b|y|, z0=1-+y'/alpha, b=1/alpha-1
        tot=0
        for sg in (1,-1):
            z0=1-sg*yp/alq; b=be/alq; ab=np.abs(b); p=b>0; c=np.maximum(0,-z0[p]); tot+=(wt[p]/alq[p]/ab[p]*(np.exp(-np.maximum(0,z0[p])[:,None]-mid)*(1+(mid+c[:,None])/ab[p][:,None])**(1-a)*dw).sum(1)).sum()
            q=(b<0)&(z0>0)
            if q.any(): h=z0[q][:,None]; s=np.minimum(h,60)*mid/60; ds=np.minimum(h,60)*dw/60; y=np.where(h>60,s,h-s); tot+=(wt[q]/alq[q]/ab[q]*(np.exp(-y)*(1+(h-y)/ab[q][:,None])**(1-a)*ds).sum(1)).sum()
        return tot*(1+abs(yp))**(a-1)
    ys=np.concatenate([np.linspace(-6,6,49),np.linspace(.7,1.1,41),np.geomspace(7,1e6,14),-np.geomspace(7,1e6,14)]); c2=[C2(y) for y in ys]; C2m=max(c2); C=np.sqrt((C1+2**(a-1)*CJ)*(C2m+2**(a-1)*CJ))
    print("L=%2d kappa=%.4f max|gamma|=%.2f |gamma'|=%.2f |gamma''|=%.2f | zeros of 1-alpha %d, slopes %s, E|1-alpha|^-.4=%.3f, ^-.6=%.3f | C_J=%.2f (off-curve search %.2f) C_1=%.2f C_2=%.2f (y'=%.2f) C=%.1f |B|C=%.0f ln=%.3f"%(L,kap,ng.max(),np.linalg.norm(G1,axis=1).max(),np.linalg.norm(G2,axis=1).max(),len(z),np.round(np.abs(sl),3),(wt*np.abs(be)**-.4).sum(),(wt*np.abs(be)**-.6).sum(),CJ,Ba*jo,C1,C2m,ys[int(np.argmax(c2))],C,7*C,np.log(7*C)),flush=True)
if __name__=='__main__':
    for L in map(int,sys.argv[1:]): run(L)
