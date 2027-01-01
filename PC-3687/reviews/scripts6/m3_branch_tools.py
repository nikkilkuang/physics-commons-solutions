"""helpers: Newton for zeros of M_III (and of the two-contact variant), branch points by 2x2 Newton with analytic s-derivative."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp
h=mp.mpf(1)/2; pi=mp.pi; lg=mp.loggamma; dg=mp.digamma
def make(a_list,e):
    """M = prod_a (s-a)^2(t-a)^2 V(s,t) + (s+1/2)^e (t+1/2)^e [V(s,t/2)+V(s/2,t)], e=2 len(a_list); returns Z_dZ(n,x,t), n odd"""
    def f(n,x,t):
        s=n+x; L=mp.log(s)
        S1,C1=-mp.sinpi(x+t),-mp.cospi(x+t); S2,C2=-mp.sinpi(x+t/2),-mp.cospi(x+t/2); st=mp.sinpi(t)
        pt=mp.fprod((t-a)**2 for a in a_list); ps=mp.fprod((s-a)**2 for a in a_list); dl=mp.fsum(2/(s-a) for a in a_list)
        A=pt*ps*mp.exp(lg(s+t)-lg(s)-(t+e)*L); dA=A*(dl+dg(s+t)-dg(s)-(t+e)/s)
        B=(t+h)**e*(s+h)**e*mp.exp(lg(s/2+t)-lg(s/2)-(t+e)*L); dB=B*(e/(s+h)+dg(s/2+t)/2-dg(s/2)/2-(t+e)/s)
        C=(t+h)**e*mp.sqrt(pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*(s+h)**e*mp.exp(lg(s+t/2)-lg(s)-(t+e)*L); dC=C*(e/(s+h)+dg(s+t/2)-dg(s)-(t+e)/s)
        return A*S1+B*(S1+st)+C*S2, dA*S1+A*pi*C1+dB*(S1+st)+B*pi*C1+dC*S2+C*pi*C2
    return f
def newton(f,n,x,t,tol=mp.mpf(10)**-18):
    for _ in range(60):
        z,dz=f(n,x,t); d=z/dz; x-=d
        if abs(d)<tol: return x
    raise RuntimeError("no convergence")
def power(f,n,t,rad,K=64,c=0):
    p=[mp.mpc(0)]*3
    for k in range(K):
        x=c+rad*mp.expjpi(2*mp.mpf(k)/K); z,dz=f(n,x,t); g=dz/z*(x-c)/K
        p=[p[0]+g,p[1]+g*x,p[2]+g*x*x]
    return p
def disc(f,n,t,rad,K=64,c=0):
    p=power(f,n,t,rad,K,c); return p[0],2*p[2]-p[1]**2,p[1]
def bp(f,n,t0,rad,K=64,c=0):
    t1=t0*(1+mp.mpc(0,'0.003')); f0,f1=disc(f,n,t0,rad,K,c)[1],disc(f,n,t1,rad,K,c)[1]
    for _ in range(60):
        t2=t1-f1*(t1-t0)/(f1-f0); t0,f0=t1,f1; t1=t2; f1=disc(f,n,t1,rad,K,c)[1]
        if abs(t1-t0)<mp.mpf(10)**-14: break
    return t1,disc(f,n,t1,rad,K,c)[2]/2
