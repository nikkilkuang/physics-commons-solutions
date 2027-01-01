"""Theorem 2 at r=1/4 exactly, in the regime where the disc contains branch points (n=1e10..1e15).
   Uses the exact identity (5.1) [verified to 1e-29 in t02], rho_+(t,s) by its convergent-asymptotic 2F1 series in 1/s,
   log-Gamma at 60 digits.  Unknown: varpi=w-n-1/2, so no precision loss in sin(pi w)."""
import mpmath as mp, math, cmath, time
from multiprocessing import Pool
mp.mp.dps=190
eps=mp.mpf(1)/4
def rho_plus(a,b):
    # (1/3)[ 2F1(1,1-a;1+b;2)/b + (1/2) 2F1(1,1-a;1+b;1/2)/b ], b large
    def F(lam):
        tot=mp.mpc(1); term=mp.mpc(1)
        for k in range(1,12):
            term=term*(1-a+k-1)*lam/(1+b+k-1); tot+=term
        return tot
    return (F(2)+F(mp.mpf(1)/2)/2)/(3*b)
def G(vp,t,n):
    """(-1)^n * RHS of (5.1) : cos(pi vp)(1+eps rho)-(-1)^n A(t) Gamma(s)/Gamma(w) (exponentially small term dropped)"""
    w=n+mp.mpf(1)/2+vp; s=w-t
    A=mp.pi*eps/3*mp.power(2,-t)*mp.rgamma(1-t)
    return mp.cos(mp.pi*vp)*(1+eps*rho_plus(t,s))-(-1)**(n%2)*A*mp.exp(mp.loggamma(s)-mp.loggamma(w))
h=mp.mpf(10)**-40
def newton(vp,t,n):
    for _ in range(40):
        g=G(vp,t,n); d=(G(vp+h,t,n)-G(vp-h,t,n))/(2*h); st=g/d; vp-=st
        if abs(st)<1e-30: return vp
    return None
def crit(vp,t,n):
    for _ in range(40):
        g=G(vp,t,n); gp=G(vp+h,t,n); gm=G(vp-h,t,n)
        gv=(gp-gm)/(2*h); gvv=(gp-2*g+gm)/h**2
        tp=G(vp,t+h,n); tm=G(vp,t-h,n); gt=(tp-tm)/(2*h)
        gvt=(G(vp+h,t+h,n)-G(vp+h,t-h,n)-G(vp-h,t+h,n)+G(vp-h,t-h,n))/(4*h*h)
        D=gv*gvt-gt*gvv; dv=(-g*gvt+gt*gv)/D; dt=(-gv*gv+gvv*g)/D
        vp+=dv; t+=dt
        if abs(dv)+abs(dt)<1e-30: return vp,t
    return None
def run(a):
    ts,r,n=a; L=float(mp.log(n)); ts=mp.mpc(ts)
    lA=lambda t: mp.log(mp.pi/12)-t*mp.log(2)-mp.loggamma(1-t)
    ks=range(int(round(-float(ts.imag)*L/2/math.pi))-6,int(round(-float(ts.imag)*L/2/math.pi))+7)
    res=[]
    for k in ks:
        t0=(lA(ts)-1j*mp.pi*(n%2+2*k))/L
        for _ in range(30): t0=(lA(t0)-1j*mp.pi*(n%2+2*k))/L
        if abs(t0-ts)<r/2:
            x=crit(mp.mpc(0),t0,n); res.append((k,t0,x[1],x[0]))
    if not res: return ts,n,[],None
    best=min(res,key=lambda q:abs(q[2]-ts)); tb=complex(best[2]); ts_=complex(ts)
    X0=r/3; rad=0.3/L
    path=[tb+X0+(rad-X0)*j/80 for j in range(81)]+[tb+rad*cmath.exp(2j*math.pi*j/60) for j in range(1,61)]+[tb+rad+(X0-rad)*j/80 for j in range(1,81)]
    inside=max(abs(p-ts_) for p in path)
    ends=[]
    for v0 in (-0.5,0.5):
        v=newton(mp.mpc(v0),mp.mpc(path[0]),n); st=v; mx=0
        for a_,b_ in zip(path[:-1],path[1:]):
            v2=newton(v,mp.mpc(b_),n); mx=max(mx,float(abs(v2-v))); v=v2
        ends.append((complex(st),complex(v),mx))
    return ts,n,res,(tb,inside,path[0].real,ends)
if __name__=="__main__":
    T=time.time()
    jobs=[(ts,0.25,n) for ts in (0,0.7j,2j,-5j) for n in (10**40,10**60+1)]
    with Pool(6) as p: R=p.map(run,jobs)
    for ts,n,res,d in R:
        L=float(mp.log(n))
        print(f"t*={complex(ts)} n={n:.3g}: {len(res)} branch pts with |t0-t*|<r/2 (r L/2pi={0.25*L/2/math.pi:.2f})",end="")
        if d is None: print("  -- none"); continue
        tb,ins,re0,ends=d
        print(f"; nearest t_n={tb:.5f}, |t_n-t*|={abs(tb-complex(ts)):.4f}; |t_n-t_n^0|={max(float(abs(x[2]-x[1])) for x in res):.1e}; |varpi_n|={max(float(abs(x[3])) for x in res):.1e}")
        print(f"      loop stays in |t-t*|<={ins:.4f}<r=0.25, starts at Re t={re0:.4f} (r/4=0.0625): varpi {ends[0][0]:.4f} -> {ends[0][1]:.4f};  {ends[1][0]:.4f} -> {ends[1][1]:.4f}; max step {max(e[2] for e in ends):.3f}")
    print("time",time.time()-T)
