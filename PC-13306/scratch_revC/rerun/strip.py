"""Linear strip problem: lower half-plane {y<0} of strength th1, upper half-plane {y>1} of strength th2, gap 1.
Kernel K(x,y) = (x^2+y^2)^(-al)   (normalisation C = c_al/(2 al) = 1; other C only rescales time).
Fourier transforms in x (e^{-ikx}):
  M(k) = int K(x,0) e^{-ikx} dx = 2 Gamma(1-2al) sin(pi al) k^(2al-1)
  m(k) = int K(x,1) e^{-ikx} dx = 2 sqrt(pi)/Gamma(al) (k/2)^(al-1/2) K_{1/2-al}(k)
  a    = int (K(x,0)-K(x,1)) dx = -sqrt(pi) Gamma(al-1/2)/Gamma(al)
Linear system in the frame of the flat lower curve: d/dt What = -i k A(k) What,
  A = [[th1 M, -th2 m],[th1 m, -th2 M + (th1+th2) a]]."""
import numpy as np
from scipy.special import gamma, kv
from scipy.optimize import brentq, minimize_scalar
def M(k,al): return 2*gamma(1-2*al)*np.sin(np.pi*al)*k**(2*al-1)
def m(k,al): return 2*np.sqrt(np.pi)/gamma(al)*(k/2)**(al-.5)*kv(.5-al,k)
def a(al):   return -np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
def A(k,al,t1,t2):
    return np.array([[t1*M(k,al), -t2*m(k,al)],[t1*m(k,al), -t2*M(k,al)+(t1+t2)*a(al)]])
def disc(k,al,t1,t2): return (t1+t2)**2*(M(k,al)-a(al))**2-4*t1*t2*m(k,al)**2
def rate(k,al,t1,t2):
    d=disc(k,al,t1,t2); return .5*k*np.sqrt(np.maximum(-d,0))
def kstar(al): return brentq(lambda k:M(k,al)-a(al),1e-6,50)
if __name__=="__main__":
    from scipy.integrate import quad
    print("check of closed forms by quadrature (relative error)")
    for al in (0.05,0.1,1/6):
        q=2*(quad(lambda x:x**(-2*al)-(x*x+1)**(-al),0,1)[0]+quad(lambda x:x**(-2*al)-(x*x+1)**(-al),1,np.inf,limit=400)[0])
        # M-m = int (K0-K1) cos(kx) dx
        k=1.3
        q2=2*(quad(lambda x:(x**(-2*al)-(x*x+1)**(-al))*np.cos(k*x),0,1)[0]+quad(lambda x:x**(-2*al)-(x*x+1)**(-al),1,np.inf,weight='cos',wvar=k)[0])
        print(f" al={al:.4f}: a={a(al):.10f} rel.err={q/a(al)-1:.1e};  M(1.3)-m(1.3)={M(k,al)-m(k,al):.10f} rel.err={q2/(M(k,al)-m(k,al))-1:.1e}")
    print("\nunstable band, k*, and maximal growth rate (gap 1)")
    print("  alpha  th1 th2 |   k*     rate(k*)  k*m(k*)sqrt(th1th2) |  band [k_lo,k_hi]     k_max   rate_max")
    ks=np.linspace(1e-3,8,400001)
    for al in (0.02,0.05,0.1,1/6):
        for t1,t2 in ((1,1),(1,2),(1,10),(1,-1),(1,-2)):
            r=rate(ks,al,t1,t2); kst=kstar(al)
            if r.max()>0:
                b=ks[r>0]; j=r.argmax()
                print(f"  {al:.4f} {t1:3d} {t2:3d} | {kst:.4f}  {rate(kst,al,t1,t2):.5f}  {kst*m(kst,al)*np.sqrt(t1*t2):.5f}            | [{b[0]:.4f},{b[-1]:.4f}]   {ks[j]:.4f}  {r[j]:.5f}")
            else:
                print(f"  {al:.4f} {t1:3d} {t2:3d} | {kst:.4f}  stable for all k in grid; min disc = {disc(ks,al,t1,t2).min():.4f}")
    print("\nauthors' regime k=n, gap n^-2, i.e. scaled wavenumber 1/n: sup_t ||exp(-ikAt)|| (2-norm)")
    for al in (0.1,1/6):
        for t1,t2 in ((1,1),(1,2),(1,3)):
            out=[]
            for n in (10,100,1000,10000):
                B=A(1/n,al,t1,t2); d=disc(1/n,al,t1,t2)
                if d<=0: out.append("unstable(rate %.2e*n^(4al))"%rate(1/n,al,t1,t2)); continue
                ev=np.linalg.eigvals(B); T=np.linspace(0,2*np.pi/abs(ev[0]-ev[1]),400)
                w,V=np.linalg.eig(B); Vi=np.linalg.inv(V)
                out.append("%.4f"%max(np.linalg.norm(V @ np.diag(np.exp(-1j*w*t))@Vi,2) for t in T))
            print(f"  al={al:.4f} th=({t1},{t2}) n=10,1e2,1e3,1e4:",out, " (th1+th2)/|th1-th2| =", (t1+t2)/abs(t1-t2) if t1!=t2 else 'inf')
