"""Rigorous-form upper bounds (floating point) on the growth rate per event of localised trajectories (solution.md, Section 5.5, Proposition 4):
 (1) rho~_loc <= Theta = (2/3) e^{-1} C_J(w,a) Sum_b w_b,   C_J(w,a) = B_a sup_t E_psi[ |sin(t,gamma_w(psi))|^{1-a} / |gamma_w(psi)| ],  gamma_w = (w_b G^psi_b)_b, B_a = sqrt(pi) Gamma((a-1)/2)/Gamma(a/2)
     (Schur test of Section 3.2, Step 1 with h=|tau|_w^{-a}, |tau|_w^2=Sum_b w_b^2 sigma_{j+b}^2; w_b and a are free and were optimised at L=16).
     With w=0 on the axis neighbours gamma_w is even in psi about 0 and pi/4 (mirror symmetry), so its direction turns back there: E|sin|^{1-a} is finite for a<3/2 only, and the supremum over t is attained at the turning point.
     The integral over psi in [0,pi/4] is done with a power-law substitution at the singular point.
 (2) pointwise, for |sigma|_2^{-a1}, 1<a1<2: growth factor <= Theta1 = N e^{-1} (2/3) C'(a1), C'(a1) = B_{a1} sup_t E_psi[|sin(t,g^psi)|^{1-a1}/|g^psi|] with the full kernel vector g^psi (N components); uses |sigma|_2 <= |sigma|_1.
 (3) Hoelder interpolation between nu=a1 and nu=N/2 gives Lambda(nu)<1/T on [N/2-1,N/2] for T<T1 (gap of the scale exponents >1).
usage: localised_bound.py L [L ...]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, kernel
from scipy.special import gamma as Gm
SH=[[(0,0)],[(1,0),(0,1),(-1,0),(0,-1)],[(1,1),(1,-1),(-1,1),(-1,-1)]]; NP=256
W=(1.0,0.0,0.047); A=1.161; A1=1.5                                     # W,A: optimum of a Nelder-Mead search at L=16 (Theta varies by < 1 % for w_2=.04-.055, a=1.14-1.18)
Ba=lambda a: np.sqrt(np.pi)*Gm((a-1)/2)/Gm(a/2)
xg,wg=np.polynomial.legendre.leggauss(300); xg=.5*(xg+1); wg=.5*wg       # nodes on [0,1]
class Curve:
    """trigonometric interpolation (period pi/2) of psi -> vector of kernel elements"""
    def __init__(s,G): c=np.fft.fft(G,axis=0)/NP; k=np.fft.fftfreq(NP,1/NP); c=c*np.exp(-1j*np.pi*k/NP)[:,None]; keep=np.abs(c).max(1)>1e-13; s.c=c[keep]; s.k=k[keep]
    def __call__(s,psi): return (np.exp(4j*np.outer(psi,s.k))@s.c).real
def sin2(t,g): t=t/np.linalg.norm(t); r=1/np.linalg.norm(g,axis=1); u=g*r[:,None]; d=t[None]-(u@t)[:,None]*u; return (d*d).sum(1),r
def I(cv,t,psit,a,half=True,p=8):
    """E_psi |sin(t,gamma)|^{1-a}/|gamma|, singular (at most) at psit; half: use evenness, psi in [0,pi/4]"""
    lo,hi=(0.,np.pi/4) if half else (psit-np.pi/4,psit+np.pi/4); tot=0
    for e in (lo,hi):
        l=e-psit
        if abs(l)<1e-15: continue
        s,r=sin2(t,cv(psit+l*xg**p)); tot+=(np.maximum(s,1e-30)**((1-a)/2)*r*abs(l)*p*xg**(p-1)*wg).sum()
    return Ba(a)*tot/(hi-lo)
if __name__=='__main__':
    for L in [int(x) for x in sys.argv[1:]]:
        N=L*L; psi=(np.arange(NP)+.5)*(np.pi/2)/NP; G=np.stack([kernel.ob_kernel(L,p) for p in psi]).reshape(NP,-1)
        idx=[(b[0]%L)*L+b[1]%L for i,s in enumerate(SH) for b in s if W[i]>0]; w=np.array([W[i] for i,s in enumerate(SH) for b in s if W[i]>0]); cv=Curve(G[:,idx]*w)
        pt=np.concatenate([[0,np.pi/4],np.linspace(0,np.pi/4,66)[1:-1]]); v=[I(cv,cv(np.array([p]))[0],p,A) for p in pt]; on=max(v); at=pt[int(np.argmax(v))]
        rng=np.random.default_rng(0); ps=(np.arange(8192)+.5)*(np.pi/2)/8192; g=cv(ps); off=0                                                    # random directions and directions near the curve (plain quadrature)
        for i in range(3000):
            t=rng.normal(size=len(idx)) if i%3==0 else cv(np.array([rng.random()*np.pi/2]))[0]+10**rng.uniform(-3,0)*rng.normal(size=len(idx))*(.05 if i%3==1 else 1)*w
            s,r=sin2(t,g); off=max(off,Ba(A)*(np.maximum(s,1e-12)**((1-A)/2)*r).mean())
        th=2/3*np.exp(-1)*max(on,off)*sum(W[i]*len(SH[i]) for i in range(3))
        cf=Curve(G); c1=max(I(cf,cf(np.array([p]))[0],p,A1,half=False) for p in np.linspace(0,np.pi/2,33)[:-1]); th1=N*np.exp(-1)*2/3*c1; t=1/(N/2-A1); lt=(1-t)*np.log(th)+t*np.log(th1)
        print('L=%d C_J=%.3f (at psi=%.3f; other directions %.3f)  Theta=%.3f  ln Theta=%.3f  1/Theta=%.4f | C1(a=1.5)=%.3f Theta1=%.0f  T1=%.4f'%(L,on,at,off,th,np.log(th),1/th,c1,th1,np.exp(-lt)),flush=True)
