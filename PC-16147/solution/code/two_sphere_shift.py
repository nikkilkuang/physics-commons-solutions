"""Exact against semiclassical resonances for one trapped ray up to large k: the two-sphere system (same d), waves with m=0.
Exact: eigenvalue of the one-bounce matrix  T = s (-1)^l A^0(k)  (translation along the axis, reversal of the axis) equal to 1, s=-1 or +1 for the two parities;
A^0 as in exact.py (Gauss-Legendre projection). Semiclassical: e^{i k l0} = -+ L0^(1+2n), n=0: k = (pi j - i ln L0)/l0, l0=d-2, L0=d-1+sqrt((d-1)^2-1).
Printed for the lowest transverse state: k*(k_exact-k_semiclassical) and what remains after the first correction -1/(2 l0 k), times k^2 (from k of about 500 on limited by rounding errors).   usage: two_sphere_shift.py d k1,k2,.."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import sys, numpy as np
from exact import legendre, sph_h_all
def setup(d,L):
    x,w=np.polynomial.legendre.leggauss(L+16); r=np.sqrt(1+d*d+2*d*x); c=(x+d)/r; return r,legendre(0,L,x,np.sqrt(1-x*x))*w,legendre(0,L,c,np.sqrt(1-x*x)/r).T
def T(k,L,G):
    r,PA,PB=G; hl=sph_h_all(L,k); z=k*r; H=np.empty((len(z),L+1),complex); H[:,0]=-1j*np.exp(1j*z)/z; H[:,1]=-np.exp(1j*z)*(z+1j)/z**2
    for l in range(1,L): H[:,l+1]=(2*l+1)/z*H[:,l]-H[:,l-1]
    return PA@(PB*H/hl[None])*((-1.0)**np.arange(L+1))[:,None]             # (-1)^l: reversal of the axis after the bounce
def lead(k,L,G,v,it=40):
    M=T(k,L,G)
    for _ in range(it):
        w=M@v; mu=np.vdot(v,w)/np.vdot(v,v); 
        if np.linalg.norm(w-mu*v)<1e-13*np.linalg.norm(w): break
        v=w/np.linalg.norm(w)
    return mu,v
if __name__=='__main__':
    d=float(sys.argv[1]); l0=d-2; L0=d-1+np.sqrt((d-1)**2-1); print(f"d/R={d:g}: l0={l0:g}, L0={L0:.6f}, depth ln(L0)/l0={np.log(L0)/l0:.6f}")
    for k0 in [float(x) for x in sys.argv[2].split(',')]:
        j=round(k0*l0/np.pi); ks=(np.pi*j-1j*np.log(L0))/l0; o=[]
        for xl in (0,12):
            L=int(np.ceil(k0+4.5*k0**(1/3)+4))+xl; G=setup(d,L); v=np.exp(-0.5*(np.arange(L+1)/(0.8*np.sqrt(k0)+1))**2)+0j; k=ks
            for it in range(12):
                mu,v=lead(k,L,G,v); e=1e-4; mp,_=lead(k+e,L,G,v); mm,_=lead(k-e,L,G,v); mu2=mu**2; dl=(np.log(mp/mu)-np.log(mm/mu))/(2*e); f=np.log(mu2)/2; f=1j*np.angle(mu2)/2+np.log(abs(mu)); st=-f/dl; k+=st        # mu=+1 or -1: both parities
                if abs(st)<1e-12: break
            o.append(k)
        k=o[-1]; print(f"   k={k.real:12.6f} {k.imag:+.9f}i  semiclassical {ks.real:12.6f} {ks.imag:+.9f}i   k*diff = {k.real*(k-ks).real:+.5f} {k.real*(k-ks).imag:+.5f}i    k^2*Im diff {k.real**2*(k-ks).imag:+.4f}   k^2*|diff+1/(2 l0 k)| {k.real**2*abs(k-ks+1/(2*l0*ks)):.4f}   (change with 12 more partial waves {abs(o[1]-o[0]):.0e}, mu={mu:.3f})",flush=True)
