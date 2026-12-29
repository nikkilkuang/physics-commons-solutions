# direct example: K = segment [0,L] seen from outside, L=2 (R=1); the part [L-2a',L] is a slit on which rho_bar=0
# (a very flat circle of the axis), the rest of the segment is not there (both sides glued, C=infinity).
import numpy as np
def run(M,ap,big=1e6):
    h=np.pi/(M+1); th=h*np.arange(1,M+1); n=np.arange(1,M+1)
    S=np.sin(np.outer(th,n)); Sinv=2.0/(M+1)*S.T
    lam=2*np.arcsinh(np.sin(n*h/2)); A=S@np.diag(np.sinh(lam))@Sinv; b=2*np.sinh(lam[0])*np.sin(th)
    rho=2*np.sin(th); L=2.0; r0=L/(1+ap); cut=r0*(1-ap)
    B=A.copy()
    for i in range(M):
        j=M-1-i
        if rho[i]>=cut: B[i,i]+=big
        elif i<j:
            B[i,i]+=big; B[j,j]+=big; B[i,j]-=big; B[j,i]-=big
    g=np.linalg.solve(B,b); a=Sinv@g; a[0]-=1
    nm=min(M//2,60); c=np.zeros(nm+2,complex); c[0]=1; c[2:]=n[:nm]*a[:nm]
    # Newton from outside along om=-i r (theta=pi/2)
    om=-1j*2.2
    f=lambda w:1+(n*a*w**(-(n+1.0))).sum(); fp=lambda w:-(n*(n+1)*a*w**(-(n+2.0))).sum()
    # bisection on the axis of symmetry (real function there)
    rr=np.linspace(1.02,2.4,2000); v=np.array([f(-1j*r).real for r in rr]); s=np.where(np.sign(v[1:])!=np.sign(v[:-1]))[0]
    return g.max(), a[0], [rr[k] for k in s]
for ap in (0.01,0.02,0.03,0.05,0.1,0.2):
    print(ap,[run(M,ap) for M in (100,400)], "predicted (small slit)", (lambda t: t+np.sqrt(t*t-1))(np.sqrt((1+2/np.log(4/ap)))/(1+ap)))
