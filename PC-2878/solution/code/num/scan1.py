"""For (mu,k): retrograde orbit B, its action T_B, rotation r_B in page framing, and mean rotation rates of random orbits."""
import numpy as np, sys, time
from rtbp import *
from rtbp import _A,_B
from numba import njit, prange
import numba as nb
nb.set_num_threads(min(16,nb.config.NUMBA_NUM_THREADS))

@njit(cache=True)
def Khat(s,c,kap,Gam):
    R=s[0]**2+s[1]**2; x=s[0]**2-s[1]**2; y=2*s[0]*s[1]
    T,_,_=tide(x,y,kap)
    return 0.5*(s[2]**2+s[3]**2)+2*Gam*R-4-2*R*(s[0]*s[3]-s[1]*s[2])-4*c*R*T

@njit(cache=True)
def v_axis(x, sgn, c, kap, Gam):
    # Z=x real, w=i v : v^2/2 - 2 x^3 v + 2 Gam x^2 -4 -4 c x^2 T(x^2)=0
    T,_,_=tide(x*x,0.0,kap)
    q=2*Gam*x*x-4-4*c*x*x*T
    d=4*x**6-2*q
    if d<0: return np.nan
    return 2*x**3+sgn*np.sqrt(d)

@njit(cache=True)
def to_Z1zero(s, h, c, kap, Gam, A, B, n):
    """integrate from s until Z1 changes sign; refine by secant/Newton; returns time"""
    K=np.zeros((12,5)); tmp=np.zeros(5); t=0.0
    for it in range(n):
        old=s.copy()
        rk8(s,h,c,kap,Gam,A,B,K,tmp); t+=h
        if old[0]*s[0]<=0 and it>0:
            for m in range(12):
                f=np.zeros(5); field(s,c,kap,Gam,f)
                dt=-s[0]/f[0]
                rk8(s,dt,c,kap,Gam,A,B,K,tmp); t+=dt
                if abs(dt)<1e-15: break
            return t
    return np.nan

def find_B(mu,k,h=0.02):
    c,kap,Gam=params(mu,k)
    def F(x):
        s=np.array([x,0,0,v_axis(x,-1.0,c,kap,Gam),0.0])
        t=to_Z1zero(s,h,c,kap,Gam,_A,_B,2000)
        return s[3],t,s[4],s
    x0=2/k; x1=x0*1.001
    f0=F(x0)[0]; f1=F(x1)[0]
    for i in range(50):
        x2=x1-f1*(x1-x0)/(f1-f0) if f1!=f0 else x1
        x0,f0=x1,f1; x1=x2; r=F(x1); f1=r[0]
        if abs(x1-x0)<1e-14: break
    return x1, 4*r[1], 4*r[2], abs(f1)   # Z(0), period in X-time on L, action on L

@njit(cache=True)
def orbitB_samples(x,v,c,kap,Gam,A,B,T,n,m):
    K=np.zeros((12,5)); tmp=np.zeros(5); s=np.array([x,0.0,0.0,v,0.0]); out=np.zeros((n,5)); h=T/(n*m)
    for i in range(n):
        out[i]=s
        for j in range(m): rk8(s,h,c,kap,Gam,A,B,K,tmp)
    return out

def uB_fourier(mu,k,x,T,n=128):
    """coefficients of u_B as a function of theta: u_B=sum_j a_j e^{2 i j s}, s=-theta"""
    c,kap,Gam=params(mu,k)
    # sample in time, then interpolate to uniform theta by Newton on the trigonometric interpolant
    S=orbitB_samples(x,v_axis(x,-1.0,c,kap,Gam),c,kap,Gam,_A,_B,T,512,2)
    Z=S[:,0]+1j*S[:,1]; w=S[:,2]+1j*S[:,3]
    u=w/Z+1j*k; th=-np.unwrap(np.angle(Z))   # increasing s from 0 to 2 pi
    from scipy.interpolate import CubicSpline
    tt=np.arange(513)/512; th2=np.append(th,2*np.pi)
    # periodic part th - 2 pi t
    p=np.fft.fft(th-2*np.pi*tt[:-1])/512; uu=np.fft.fft(u)/512
    fr=np.fft.fftfreq(512,1/512)
    keep=np.abs(fr)<100
    ev=lambda co,t: (co[keep][None,:]*np.exp(2j*np.pi*fr[keep][None,:]*t[:,None])).sum(1)
    sg=2*np.pi*np.arange(n)/n; t=sg/(2*np.pi)
    for i in range(30):
        g=(ev(p,t)).real+2*np.pi*t-sg
        dg=(ev(p*2j*np.pi*fr,t)).real+2*np.pi
        t=t-g/dg
    ug=ev(uu,t); a=np.fft.fft(ug)/n
    return a, ug, np.abs(ug).max()

@njit(cache=True)
def Wstar(s,k,uc,nu):
    """uc: complex coefficients for modes e^{2ij s}, j=-nu..nu"""
    Z=complex(s[0],s[1]); w=complex(s[2],s[3])
    W=w+1j*k*Z
    R=abs(Z)
    if R<1e-12: return W
    au=abs(W)/R
    t=au/k
    if t>=0.3: return W
    psi=1.0 if t<=0.1 else 1-(3*((t-0.1)/0.2)**2-2*((t-0.1)/0.2)**3)
    e=(Z/R); e2=(e.conjugate())**2   # e^{2 i s}, s=-theta
    ub=0j; p=1.0+0j
    ub+=uc[nu]
    for j in range(1,nu+1):
        p*=e2
        ub+=uc[nu+j]*p+uc[nu-j]*p.conjugate()
    return W-psi*ub*Z

@njit(cache=True,parallel=True)
def rates(S0,c,kap,Gam,k,uc,nu,A,B,h,nstep):
    N=S0.shape[0]; out=np.zeros((N,3))
    for i in prange(N):
        K=np.zeros((12,5)); tmp=np.zeros(5); s=S0[i].copy(); s[4]=0
        W=Wstar(s,k,uc,nu); tot=0.0
        for it in range(nstep):
            rk8(s,h,c,kap,Gam,A,B,K,tmp)
            W2=Wstar(s,k,uc,nu); q=W2*W.conjugate(); tot+=np.arctan2(q.imag,q.real); W=W2
        out[i,0]=tot; out[i,1]=s[4]; out[i,2]=Khat(s,c,kap,Gam)
    return out

def random_points(mu,k,N,rng,RL):
    c,kap,Gam=params(mu,k)
    pts=[]
    while len(pts)<N:
        r=RL*rng.random(4*N); ph=2*np.pi*rng.random(4*N); ps=2*np.pi*rng.random(4*N)
        x=r*np.cos(ph); y=r*np.sin(ph)
        T=np.array([tide(a,b,kap)[0] for a,b in zip(x,y)])
        U=r*(Gam/2-1/r-r*r/2-c*T)
        ok=U<=0
        for a,b,p,rr,UU in zip(ph[ok],r[ok],ps[ok],r[ok],U[ok]):
            Z=np.sqrt(b)*np.exp(0.5j*a); V=np.sqrt(-8*UU)*np.exp(1j*p)   # V=w-2iRZ, |V|^2=-8U
            w=V+2j*b*Z
            pts.append([Z.real,Z.imag,w.real,w.imag,0.0])
    return np.array(pts[:N])

def rot_B(mu,k,x,T,eps=1e-5):
    """rotation of the linearised flow about B in the page framing, over one L-period / (2 pi), from the half-period monodromy"""
    c,kap,Gam=params(mu,k)
    s0=np.array([x,0,0,v_axis(x,-1.0,c,kap,Gam),0.0])
    # half period map: s -> sigma(flow_{T/2}(s)), linearised by central differences on R^4
    def fl(s):
        s=s.copy(); K=np.zeros((12,5)); tmp=np.zeros(5); n=200; h=T/2/n
        for i in range(n): rk8(s,h,c,kap,Gam,_A,_B,K,tmp)
        return -s[:4]
    M=np.zeros((4,4))
    for j in range(4):
        e=np.zeros(5); e[j]=eps
        M[:,j]=(8*(fl(s0+e)-fl(s0-e))-(fl(s0+2*e)-fl(s0-2*e)))/(12*eps)
    tr=np.trace(M)-2
    return tr, np.arccos(np.clip(tr/2,-1,1))/np.pi

if __name__=="__main__":
    rng=np.random.default_rng(1)
    print("mu  k/kc   k      T_B*k/(8pi)  |uB|/k   r_B      maxrate  med    minrate  dK")
    for mu in [0,1e-3,0.01,0.05,0.1,0.3,0.5,0.7,0.9,0.97,0.99,0.999,0.9999]:
        RL,Gc,kc=crit(mu)
        for fac in [1.00001,1.01,1.1,1.5,2.5]:
            k=kc*fac
            c,kap,Gam=params(mu,k)
            x,T,Ac,err=find_B(mu,k)
            a,ug,mu_=uB_fourier(mu,k,x,T)
            n=len(a); nu=20; uc=np.array([a[(2*j)%n] for j in range(-nu,nu+1)])
            tr,rB=rot_B(mu,k,x,T)
            P=random_points(mu,k,1500,rng,RL)
            o=rates(P,c,kap,Gam,k,uc,nu,_A,_B,0.03*4/k,8000)
            ra=o[:,0]/o[:,1]*Ac/(2*np.pi)
            print(f"{mu:<7g} {fac:<8g} {k:.4f} {Ac*k/(8*np.pi):.6f} {mu_/k:.5f} {rB:.6f} {ra.max():.6f} {np.median(ra):.6f} {ra.min():.6f} {np.abs(o[:,2]).max():.1e}",flush=True)
