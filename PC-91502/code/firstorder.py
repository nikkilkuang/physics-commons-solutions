# linearized static triple problem: coefficients per angular order, and the first-order solvability determinants
import numpy as np, sys, re, glob
from mpmath import mp, mpf, besselj, log, sqrt, pi, det, matrix
mp.dps=40
def b(d,n,s): return besselj(n,s) if d==2 else sqrt(pi/(2*s))*besselj(n+mpf(1)/2,s)
class Ball:
    def __init__(S,d,s,l): S.d,S.s,S.l,S.p=d,mpf(s),mpf(l),d-2; S.c={}
    def dn(S,n):
        if n not in S.c: S.c[n]=n-S.s*b(S.d,n+1,S.s)/b(S.d,n,S.s)
        return S.c[n]
    def mu(S,n): return n+S.p+S.l*S.dn(n)
    def F(S): return 1/S.mu(0)
    def X(S): return S.d*S.s/S.mu(1)
    def A(S): return log(S.s)-S.F() if S.d==2 else S.s*(S.F()-1)
    def C(S): return S.s**(S.d-1)*(S.X()-S.s)
    def D(S,n): return S.s**(2*n+S.p)*(n-S.l*S.dn(n))/S.mu(n)                       # driving -> Q_n
    def G(S,n): return S.l*S.F()*S.s**(n+S.p-1)*(S.s**2-(S.l-1)*S.dn(0)*S.dn(n))/S.mu(n)   # E0: h_n -> Q_n
    def Km(S,n): return S.X()*S.s**(n+S.p-1)*(S.l*S.s**2-(S.l-1)*(n+S.p)-S.l*(S.l-1)*S.dn(1)*S.dn(n))/S.mu(n)
    def Kp(S,n): return S.X()*S.s**(n+S.p-1)*(S.l*S.s**2+(S.l-1)*n-S.l*(S.l-1)*S.dn(1)*S.dn(n))/S.mu(n)
def cm(d,n): return mpf(1)/2 if d==2 else mpf(n)/(2*n-1)
def cp(d,n): return mpf(1)/2 if d==2 else mpf(n+1)/(2*n+3)
def polish(d,v):
    v=[mpf(x) for x in v]
    f=lambda a,b_,c,l:(Ball(d,a,l).A()-Ball(d,b_,l).A(),Ball(d,a,l).A()-Ball(d,c,l).A(),Ball(d,a,l).C()-Ball(d,b_,l).C(),Ball(d,a,l).C()-Ball(d,c,l).C())
    return mp.findroot(f,v,tol=mpf(10)**-50,maxsteps=30)
def UV(B,n): d=B.d; return cm(d,n)*B.Km(n)/B.G(n-1), cp(d,n)*B.Kp(n)/B.G(n+1)
def ndet(rows):
    # columns normalized by max norm
    M=matrix(3,3)
    for k in range(3):
        m=max(abs(rows[j][k]) for j in range(3)); 
        for j in range(3): M[j,k]=rows[j][k]/m
    return det(M)
if __name__=="__main__":
    for d in (2,3):
        L=sorted(set(open(f).read() for f in glob.glob(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/data/triples_d%d_*.txt'%d))); T=[]
        for t in ''.join(L).split('\n'):
            m=re.match(r'd=(\d) r=\(([\d.]+),([\d.]+),([\d.]+)\) lam=([\d.]+)',t)
            if m: T.append([float(m.group(i)) for i in range(2,6)])
        T.sort(key=lambda v:v[2])
        for v in T[:int(sys.argv[1])]:
            x=polish(d,v); B=[Ball(d,x[j],x[3]) for j in range(3)]
            uv={n:[UV(b_,n) for b_ in B] for n in range(3,12)}
            dets=[ndet([[1,*uv[n][j]] for j in range(3)]) for n in range(3,12)]
            # mode-2 driving of E0: P2 = -1/4*2?? normalised to 1 ; E1 driving P3 (d=3 only) relative weight handled in exact normalisation below
            W=[-uv[3][j][0]*B[j].D(2) for j in range(3)]     # P2^{(0)}=1, P3^{(1)}=0
            W3=[B[j].D(3) for j in range(3)]                 # P3^{(1)}=1
            d1=ndet([[1,uv[3][j][0],W[j]] for j in range(3)]); d2=ndet([[1,uv[3][j][0],W3[j]] for j in range(3)])
            print(d,[mp.nstr(t,8) for t in x],'det(1,Un,Vn) n=3..11:',[mp.nstr(t,3) for t in dets],'| det(1,U3,W[P2])',mp.nstr(d1,4),' det(1,U3,D3)',mp.nstr(d2,4),flush=True)
