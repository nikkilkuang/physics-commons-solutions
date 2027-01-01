"""M_III is not PIE as in the problem statement (definition of Section 1) either, on any D:
for n = 1 mod 4 and t=n+eps, 0<eps<=.1, there is a real zero s=1-X, n<X<2n, given up to exponentially small terms by
   Gamma(X-t/2)/Gamma(X-t) * rho = 2 sin(pi eps/2) Gamma(t)/Gamma(t/2),   rho=((s-3/2)(t-3/2)/((s+1/2)(t+1/2)))^2,
so |ds/dt| ~ 1/(eps [psi(X-t/2)-psi(X-t)]), down to eps ~ 2^{-n}, while the germ is holomorphic on |t'-t|<eps/2.  Hence |f'| r^kappa is unbounded for every kappa<1,
and the displacement of the zero between eps=2^{-n/2} and eps=.1 grows like n."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp
mp.mp.dps=60
h=mp.mpf(1)/2; dg=mp.digamma; lg=mp.loggamma
def G(X,t):     # M_III(1-X,t)/V(1-X,t/2)/((s+1/2)^2(t+1/2)^2) : = 1 + ratio1 + ratio3
    s=1-X
    r1=((s-3*h)*(t-3*h)/((s+h)*(t+h)))**2*mp.gamma(1-t)/mp.gamma(1-t/2)*mp.exp(lg(X-t/2)-lg(X-t))
    r3=mp.gamma(1-s/2)*mp.gamma(1-t)*mp.rgamma(1-s/2-t)/(mp.gamma(X)*mp.gamma(1-t/2)*mp.rgamma(X-t/2))
    return 1+r1+r3
def D(f,x,e): return (f(x+e)-f(x-e))/(2*e)
def newt(X,t):
    for _ in range(200):
        d=G(X,t)/D(lambda x:G(x,t),X,mp.mpf(10)**-25)
        if abs(d)>1: d=d/abs(d)
        X-=d
        if abs(d)<mp.mpf(10)**-30: return X
    raise RuntimeError("newton")
for n in (21,41,81,161):
    print("n=%d"%n); X=None; first=None
    ks=[1,2,4,6,8,10,12] if n<100 else [1,2,4,8,12,16,20,24]
    for k in ks:
        eps=mp.mpf(10)**-k; t=n+eps
        f=lambda x: lg(x-t/2)-lg(x-t)+2*mp.log(abs((1-x-3*h)*(t-3*h)/((1-x+h)*(t+h))))-mp.log(2*mp.sin(mp.pi*eps/2))-lg(t)+lg(t/2)
        a,b=t+mp.mpf(10)**-20,mp.mpf(3*n)
        for _ in range(90):
            m=(a+b)/2
            if f(m)>0: b=m
            else: a=m
        X=newt((a+b)/2,t); e=eps*mp.mpf(10)**-12
        ft=-D(lambda u:G(X,u),t,e)/D(lambda x:G(x,t),X,mp.mpf(10)**-25)
        w=X; r=eps/2
        for j in range(1,5): w=newt(w,t+r*mp.mpf(j)/4)
        w0=w; far=0; c0=0; c1=0; c2=0
        for j in range(1,33):
            u=mp.expjpi(mp.mpf(2*j)/32); w=newt(w,t+r*u); far=max(far,abs(w-X)); c0+=w/32; c1+=w/u/32; c2+=w*u/32   # Fourier coefficients 0, 1, -1 of X on the circle
        if first is None: first=X
        print("   eps=1e-%-2d: s=%s, |f'|eps=%s, predicted %s; closes up on the circle of radius eps/2: %s (max displacement there %s); total displacement from eps=.1: %s; holomorphic inside (Cauchy): |mean-X|=%s, |c_1/r-X'|/|X'|=%s, |c_-1|=%s"%(k,mp.nstr(1-X,8),mp.nstr(abs(ft)*eps,5),mp.nstr(1/(dg(X-t/2)-dg(X-t)),5),abs(w-w0)<1e-20,mp.nstr(far,3),mp.nstr(first-X,5),mp.nstr(abs(c0-X),2),mp.nstr(abs(c1/r-ft)/abs(ft),2),mp.nstr(abs(c2),2)))
