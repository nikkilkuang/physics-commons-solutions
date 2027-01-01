"""Referee's check.  Does the factorization (6.7) of [GJ], in the form in which it is printed (f_n = value on one sheet, cuts allowed,
A_n(t)=(t-t_i)^alpha, B~_n without zeros or singularities), really fail for M_I at t=-1/2 ?
Claim tested: near t=-1/2
   N_I(s,t) = tau (s-f_0(t)) Phi(s,t) * prod_{k>=1} (s-f_k(t)) * (-1/k) e^{(s+t)/k},     tau=t+1/2,
with cuts of f_0,f_k only on the short real intervals J_k between the two branch points with the same k, and with Phi holomorphic and zero-free
near t=-1/2 (no cut, no singularity).  prod_k (k-w)(-1/k)... is resummed with 1/Gamma(1-w), so
   Phi = N_I(s,t) Gamma(1-w) e^{-gamma w} / [ tau (s-f_0) prod_k (s-f_k)/(s-k+t) ].
Zeros: eigenvalues of the pencil (2.8) of the text (valid for all complex t != -1/2)."""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, mpmath as mp
mp.mp.dps=25
G=float(mp.euler)
def zeros(t,n=360):
    A=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); A[-1,-1]=1; g=0.5**np.arange(n); tau=t+0.5
    K=np.zeros((n+1,n+1),complex); K[0,0]=-0.5-1/tau; K[0,1:]=-1.5/tau*g; K[1:,0]=-0.5*g; K[1:,1:]=np.diag(np.arange(1,n+1)-t)
    Ci=np.eye(n+1); Ci[1:,1:]=A/0.75
    return np.linalg.eigvals(Ci@K)
def NIG(s,t):       # N_I(s,t) Gamma(1-w)
    q=mp.mpf(1)/4; w=s+t
    return ((s+.5)*(t+.5)+1)*mp.hyp2f1(-s,-t,1-w,q)+3*q*mp.hyp2f1(1-s,1-t,2-w,q)/(1-w)
def Phi(s,t,KK=(60,120)):
    e=zeros(t); tau=t+0.5
    # assign: the zero nearest to -1/tau is f_0 ; the others are matched with k-t
    i0=np.argmin(np.abs(e+1/tau+0.5)); f0=e[i0]; r=np.delete(e,i0); r=r[np.argsort(r.real)]
    v=[]
    for K in KK:
        k=np.arange(1,K+1); f=r[:K]; assert np.abs(f[30:]-(k[30:]-t)).max()<0.2
        v.append(np.prod((s-f)/(s-k+t)))
    p=2*v[1]-v[0]                                   # tail of the product is c/K + O(1/K^2): Richardson
    w=s+t; return complex(NIG(mp.mpc(s),mp.mpc(t)))*np.exp(-G*w)/(tau*(s-f0)*p),f0
S=[-0.7+0j,0.35+0.2j,2.2+1.1j,-3.1-0.4j]
print("limits as tau -> 0 along 8 directions (should be independent of the direction, finite, non-zero):")
for s in S:
    print("  s=%s:"%s, ["%.6f%+.6fj"%(z.real,z.imag) for z in [Phi(s,-0.5+0.004*np.exp(1j*a))[0] for a in np.pi*(np.arange(8)+0.5)/4]])
# circle |tau|=r crossing the interval J_7=[-0.60169,-0.59737], where f_0 and f_7 are complex conjugates
r=0.0995; M=32
th=2*np.pi*(np.arange(M)+0.5)/M
for s in S:
    v=np.array([Phi(s,-0.5+r*np.exp(1j*a))[0] for a in th])
    c=np.array([np.mean(v*np.exp(-1j*m*th)) for m in range(-6,7)])        # Laurent coefficients times r^m
    t1=-0.5+0.021*np.exp(0.7j); z=t1+0.5; dirv=Phi(s,t1)[0]; cau=np.mean(v*r*np.exp(1j*th)/(r*np.exp(1j*th)-z))
    print("s=%s  |Laurent coeff.| m=-6..-1: %s ; m=0..3: %s ; Cauchy value %.7f%+.7fj  direct %.7f%+.7fj"%(s," ".join("%.1e"%abs(x) for x in c[:6])," ".join("%.2e"%abs(x) for x in c[6:10]),cau.real,cau.imag,dirv.real,dirv.imag))
for eps in (1e-9,-1e-9):
    p,f0=Phi(-0.7+0j,complex(-0.5995,eps)); print("t=-0.5995%+.0ej (on J_7): f_0=%s  Phi=%s"%(eps,np.round(f0,6),np.round(p,8)))
