"""Linearised flow in the regime of [JZ, pp. 10-11] (frequency n, mean gap 3/n^2, i.e. scaled wavenumber xi = 3/n), for equal and for unequal strengths.
In original time t the propagator at frequency n is exp(-i n A_n t), A_n = n^(2al-1) * A(xi)/xi^(2al-1) (homogeneity of the kernel). kappa_0 = 1.
(1) th1 != th2: lower edge xi_- of the unstable band, n0 = 3/xi_-, and sup_t of the 2-norm as n -> infinity against the closed form (sqrt(2(th1^2+th2^2))+|th1+th2|)/|th1-th2|.
(2) th1 = th2: norm at t = 1 divided by n^(2 al) against 2 p(1)."""
import numpy as np, mpmath as mp
mp.mp.dps=60
def pq(xi,al):
    nu=mp.mpf(1)/2-al; p=2*mp.gamma(1-2*al)*mp.sin(mp.pi*al)*xi**(2*al-1); G=2**(1-nu)/mp.gamma(nu)*xi**nu*mp.besselk(nu,xi); return p,p*G
def a_(al): return -mp.sqrt(mp.pi)*mp.gamma(al-mp.mpf(1)/2)/mp.gamma(al)     # int (|X|^(-2al)-(1+X^2)^(-al)) dX (continuation of the Beta integral)
def Amat(xi,al,t1,t2):
    p,q=pq(xi,al); a=a_(al); return mp.matrix([[t1*p,-t2*q],[t1*q,-t2*p+(t1+t2)*a]])
def s2(xi,al,t1,t2): p,q=pq(xi,al); return t1*t2*q**2-(t1+t2)**2*(p-a_(al))**2/4
def norm2(M): 
    H=M.H*M; tr=mp.re(H[0,0]+H[1,1]); d=mp.re(H[0,0]*H[1,1]-H[0,1]*H[1,0]); return mp.sqrt((tr+mp.sqrt(max(tr**2-4*d,0)))/2)
def prop(z,M):                                                            # exp(z M) for 2x2 M
    m=(M[0,0]+M[1,1])/2; N=M-m*mp.eye(2); w=mp.sqrt(N[0,0]**2+N[0,1]*N[1,0]); return mp.exp(z*m)*(mp.cosh(z*w)*mp.eye(2)+(mp.sinh(z*w)/w)*N)
print("check of a: ",[mp.nstr(a_(mp.mpf(x)),8) for x in ('0.05','0.1')], " (quadrature:",[mp.nstr(2*mp.quad(lambda X:X**(-2*mp.mpf(x))-(1+X*X)**(-mp.mpf(x)),[0,1,10,mp.inf]),8) for x in ('0.05','0.1')],")")
print("(1) unequal strengths\n  al     th          n0=3/xi_-   sup_t norm at n=1e3*n0   closed form (n -> inf)")
for al in (mp.mpf('0.1'),mp.mpf(1)/6):
    for t2 in ('2','3','1.1','1.01'):
        t1,T2=mp.mpf(1),mp.mpf(t2); lo,hi=mp.mpf('1e-6'),mp.findroot(lambda x:pq(x,al)[0]-a_(al),1.05)
        for _ in range(80): mid=mp.sqrt(lo*hi); lo,hi=(lo,mid) if s2(mid,al,t1,T2)>0 else (mid,hi)
        n0=3/hi; xi=3/(1000*n0); A=Amat(xi,al,t1,T2); w=mp.sqrt(-s2(xi,al,t1,T2)); P=prop(-1j*mp.pi/(2*w),A)   # the norm of cos Id - i sin N/w is maximal at phase pi/2
        cf=(mp.sqrt(2*(t1**2+T2**2))+abs(t1+T2))/abs(t1-T2); print(f"  {float(al):.4f} (1,{t2:4s})  {float(n0):10.3f}   {float(norm2(P)):12.4f}              {float(cf):12.4f}")
print("(2) equal strengths (1,1): ||exp(-i n A_n t)||_2 / n^(2 al) at t=1, and 2p(1)")
for al in (mp.mpf('0.1'),mp.mpf(1)/6):
    r=[]
    for e in (2,4,6,8,10):
        n=mp.mpf(10)**e; xi=3/n; A=Amat(xi,al,mp.mpf(1),mp.mpf(1)); r.append(norm2(prop(-1j*n**(2*al)*xi**(1-2*al),A))/n**(2*al))
    print(f"  al={float(al):.4f}  n=1e2,1e4,...,1e10: "+' '.join(f'{float(x):.5f}' for x in r)+f"   2p(1)={float(2*pq(mp.mpf(1),al)[0]):.5f}")
