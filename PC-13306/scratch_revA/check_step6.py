"""Referee check of (3.13a) and Step 6, kappa0=1.
 (1) p,q,a closed forms against quadrature with mpmath (q via its own oscillatory integral of the decaying difference p-q)
 (2) limit operator in PHYSICAL space applied to localized h_k:  L_i[h] = sum_k sg_k th_k K_ik * h_k' - lam_i h_i'   vs  inverse FT of -i xi A hhat
 (3) second component of exp(-i xi A tau) e_2 by scipy expm vs cosh + i n0/s sinh, k_*, positivity of s^2, growth
 (4) (3.13a): L^2 distance of k_ik^j and k_ik for the rough data of check_313"""
import numpy as np, mpmath as mp
from scipy.special import gamma, kv
from scipy.linalg import expm
from scipy.optimize import brentq
p=lambda x,al: 2*gamma(1-2*al)*np.sin(np.pi*al)*np.abs(x)**(2*al-1)
def q(x,al):
    nu=.5-al; s=np.abs(x); return p(x,al)*2**(1-nu)/gamma(nu)*s**nu*kv(nu,s)
a_=lambda al: -np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
print("(1) closed forms")
for al in (0.02,0.1,1/6):
    A=mp.mpf(al); g=lambda x: x**(-2*A)-(x*x+1)**(-A)
    a=2*(mp.quad(g,[0,1e-6,1e-3,0.1,1,10,1e3,1e6,mp.inf]))
    k=mp.mpf('0.9'); diff=2*(mp.quad(lambda x:g(x)*mp.cos(k*x),[0,1e-6,1e-3,0.1,1])+mp.quadosc(lambda x:g(x)*mp.cos(k*x),[1,mp.inf],omega=k))
    P=2*mp.quadosc(lambda x:x**(-2*A)*mp.cos(k*x),[mp.mpf(1),mp.inf],omega=k)+2*mp.quad(lambda x:x**(-2*A)*mp.cos(k*x),[0,1e-6,1e-3,.1,1])
    print(f"  al={al:.3f}: a err {float(a)-a_(al):+.1e};  p(0.9) err {float(P)-p(0.9,al):+.1e};  (p-q)(0.9) err {float(diff)-(p(0.9,al)-q(0.9,al)):+.1e}")
print("(2) physical-space operator vs Fourier matrix")
gl,gw=np.polynomial.legendre.leggauss(20)
def graded_int(fun,L,qf=0.4,smin=1e-16):
    n=int(np.ceil(np.log(smin/L)/np.log(qf))); e=np.concatenate(([0.],L*qf**np.arange(n,-1,-1))); 
    # refine outer panels to resolve the Gaussian
    e=np.unique(np.concatenate((e,np.linspace(0,L,81)))); a=e[:-1,None];b=e[1:,None]; x=((a+b)/2+(b-a)/2*gl).ravel(); w=((b-a)/2*gw).ravel(); return np.sum(w*(fun(x)))
h=[lambda x: np.exp(-(x-.3)**2)*np.cos(1.1*x), lambda x: np.exp(-0.8*(x+.2)**2)*(1+x)]
hp=[lambda x: np.exp(-(x-.3)**2)*(-2*(x-.3)*np.cos(1.1*x)-1.1*np.sin(1.1*x)), lambda x: np.exp(-0.8*(x+.2)**2)*(1-1.6*(x+.2)*(1+x))]
xs=np.linspace(-14,14,4097)[:-1]; dx=xs[1]-xs[0]
xi_n,xi_w=np.polynomial.legendre.leggauss(60)
def ft(f,xi): return np.sum(f(xs)[None,:]*np.exp(-1j*np.outer(xi,xs)),1)*dx
for al in (0.02,0.1,1/6):
    for th in ((1.3,0.6),(-1,-2.)):
        lam=(0,(th[0]+th[1])*a_(al)); sg=(-1,1); mx=0
        for x in (-0.7,0.4,1.9):
            for i in (0,1):
                phys=-lam[i]*hp[i](x)
                for k in (0,1):
                    Y=0. if i==k else 1.
                    phys+=sg[k]*th[k]*graded_int(lambda s:(s*s+Y*Y)**(-al)*(hp[k](x+s)+hp[k](x-s)),16.)
                # Fourier: (1/2pi) int -i xi A hhat e^{i xi x} dxi ; graded at xi=0
                e=np.concatenate(([0.],12*0.4**np.arange(36,-1,-1.))); e=np.unique(np.concatenate((e,np.linspace(0,12,49)))); aa=e[:-1,None];bb=e[1:,None]
                X=((aa+bb)/2+(bb-aa)/2*gl).ravel(); Wt=((bb-aa)/2*gw).ravel()
                H=[ft(h[0],X),ft(h[1],X)]; Am=[[th[0]*p(X,al),-th[1]*q(X,al)],[th[0]*q(X,al),-th[1]*p(X,al)+(th[0]+th[1])*a_(al)]]
                four=(np.sum(Wt*(-1j*X)*(Am[i][0]*H[0]+Am[i][1]*H[1])*np.exp(1j*X*x))/np.pi).real
                mx=max(mx,abs(phys-four))
        print(f"  al={al:.3f} th={th}: max |physical - Fourier| = {mx:.1e}")
print("(3) k_*, band, growth")
for al in (1e-3,0.02,0.1,1/6):
    for th in ((1,1),(1.3,0.6),(1,10),(1,-1.),(1,-0.5)):
        ks=brentq(lambda k:p(k,al)-a_(al),1e-9,1e3); s2=lambda x: th[0]*th[1]*q(x,al)**2-.25*(th[0]+th[1])**2*(p(x,al)-a_(al))**2
        g=np.linspace(1e-4,40,400001); pos=g[s2(g)>0]
        if len(pos)==0: print(f"  al={al:.3f} th={th}: k*={ks:.4f} s^2(k*)={s2(ks):+.4f}; s^2<=0 on the grid, max={s2(g).max():.2e}"); continue
        x=ks*1.02; A=np.array([[th[0]*p(x,al),-th[1]*q(x,al)],[th[0]*q(x,al),-th[1]*p(x,al)+(th[0]+th[1])*a_(al)]]); s=np.sqrt(s2(x)); n0=.5*(th[0]+th[1])*(p(x,al)-a_(al)); t=7.
        E=expm(-1j*x*t*A)[1,1]; th_=np.cosh(x*s*t)+1j*n0/s*np.sinh(x*s*t)
        print(f"  al={al:.3f} th={th}: k*={ks:.4f} s^2(k*)={s2(ks):+.4f} th1th2q^2={th[0]*th[1]*q(ks,al)**2:+.4f}; band=[{pos[0]:.3f},{pos[-1]:.3f}]; |exp_22|={abs(E):.6f} formula {abs(th_):.6f} cosh {np.cosh(x*s*t):.6f}")
