"""S1/M1: instantaneous growth of int f_i''^2 dx for the family of pp.10-11 of arXiv:2509.01687, periodised in x (period 2pi):
 lower f1=cos(nx)/n^2; upper f2=(3+sin(nx))/n^2 (quarter offset), (3-cos nx)/n^2 (half offset), (3+cos nx)/n^2 (in phase).
 d/dt int f_i''^2 = 2 int f_i'' v_i'' dx, v_i = full nonlinear normal velocity u_2 - f_i' u_1, split in self and mutual parts.
 Kernel (x^2+y^2)^(-al) (c_al/(2al)=1). Slopes are O(1/n), so int f''^2 dx and int kappa^2 ds agree up to a factor 1+O(n^-2).
 Quadrature: for each target x, Gauss-Legendre on geometric panels in |x-x'| from 1e-13*L to L/2 (resolves the peak of width ~n^-2).
 Periodisation as in strip_cd.py."""
import numpy as np, sys
from scipy.special import zeta, eval_gegenbauer, gamma
gl,gw=np.polynomial.legendre.leggauss(12)
def nodes(L,npan=46):
    e=np.concatenate([[0],L/2*2.0**(-np.arange(npan-1,-1,-1.0))]); c,h=(e[1:]+e[:-1])/2,(e[1:]-e[:-1])/2
    y=(c[:,None]+h[:,None]*gl).ravel(); w=(h[:,None]*gw).ravel(); return np.concatenate([-y[::-1],y]),np.concatenate([w[::-1],w])
def Kper(x,y,al,L,nim=4):
    r2=x*x+y*y; out=r2**(-al); r=np.sqrt(r2); c=x/r
    for j in range(1,nim+1): out+=((x+j*L)**2+y*y)**(-al)+((x-j*L)**2+y*y)**(-al)-2*(j*L)**(-2*al)
    for q in (2,4,6,8,10): out+=2*zeta(2*al+q,nim+1)*r**q*eval_gegenbauer(q,al,c)*L**(-2*al-q)
    return out
def growth(n,al,t1,t2,off,NT=32):
    L=2*np.pi/n; x=L*np.arange(NT)/NT; y,w=nodes(L); X=(x[:,None]-y[None,:])
    f1=(lambda x:np.cos(n*x)/n**2, lambda x:-np.sin(n*x)/n)
    f2={'quarter':(lambda x:(3+np.sin(n*x))/n**2, lambda x:np.cos(n*x)/n),
        'half':(lambda x:(3-np.cos(n*x))/n**2, lambda x:np.sin(n*x)/n),
        'inphase':(lambda x:(3+np.cos(n*x))/n**2, lambda x:-np.sin(n*x)/n)}[off]
    f=(f1,f2); k=n*np.fft.fftfreq(NT,1/NT); d2=lambda g:np.fft.ifft(-k**2*np.fft.fft(g)).real
    out=[]
    for i in (0,1):
        for kk,sg,th in ((0,-1,t1),(1,1,t2)):
            D=f[i][0](x)[:,None]-f[kk][0](X); dfp=f[kk][1](X)-f[i][1](x)[:,None]
            v=sg*th*(Kper(y[None,:]+0*D,D,al,L)*dfp*w).sum(1)
            out.append(2*2*np.pi*np.mean(d2(f[i][0](x))*d2(v)))
    s1,m1,m2,s2=out                       # lower self, lower<-upper, upper<-lower, upper self
    return np.array([s1+m1,s1,m1,s2+m2,s2,m2])
if __name__=="__main__":
    ns=[2**j for j in range(3,13)]
    print("n^(-2al) * d/dt int f_i''^2 dx;  columns: lower total, self, mutual | upper total, self, mutual")
    for al in (0.05,0.1,1/6):
        R=np.array([growth(n,al,1,1,'quarter') for n in ns])
        print(f"\nalpha={al:.4f}, th=(1,1), quarter offset")
        for n,r in zip(ns,R): print(f" n={n:5d} "+" ".join(f"{q*n**(-2*al):+11.6f}" for q in r))
        chk=np.abs(growth(256,al,1,1,'quarter',NT=64)-R[5]).max()/np.abs(R[5]).max()
        sl=np.polyfit(np.log(ns[5:]),np.log(np.abs(R[5:][:,[2,5]])),1)[0]
        print(f"  fitted exponents of mutual parts: {sl[0]:.5f}, {sl[1]:.5f} (2al={2*al:.5f});  limit predicted by linear theory 2 pi Mhat(1)={2*np.pi*2*gamma(1-2*al)*np.sin(np.pi*al):.6f};  NT-doubling rel.diff {chk:.1e}")
        for off in ('half','inphase'):
            r=growth(1024,al,1,1,off)*1024**(-2*al); print(f"  offset {off:8s} n=1024: mutual parts {r[2]:+.2e}, {r[5]:+.2e}")
        r=growth(1024,al,1,-1,'quarter')*1024**(-2*al); print(f"  th=(1,-1) quarter n=1024: lower total {r[0]:+.6f}, upper total {r[3]:+.6f}")
        r=growth(1024,al,1,2,'quarter')*1024**(-2*al); print(f"  th=(1, 2) quarter n=1024: lower total {r[0]:+.6f}, upper total {r[3]:+.6f}")
