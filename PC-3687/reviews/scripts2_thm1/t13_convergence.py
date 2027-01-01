"""How many of the lowest eigenvalues of the truncated pencil are converged?  Truncation as described in the text's script header:
   L_N with last diagonal entry 1 (boundary condition alpha_{N+1}=alpha_N/2).  WKB: eigenvector of eigenvalue s oscillates for s/3<k-t<3s, so need 3s+t<N."""
import numpy as np, scipy.linalg as sl
def pen(t,n):
    L=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); L[-1,-1]=1.0
    g=0.5**np.arange(n); tau=t+0.5; X=np.zeros((n+1,n+1)); b=np.sqrt(0.75/tau)*g
    X[0,0]=-0.5-1/tau; X[0,1:]=b; X[1:,0]=b; X[1:,1:]=np.diag(np.arange(1,n+1)-t); C=np.eye(n+1); C[1:,1:]=0.75*np.linalg.inv(L); return X,C
for t in (0.5,5.0,20.0,40.0,60.0):
    n=int(100+t); w=sl.eigh(*pen(t,n),eigvals_only=True); W=sl.eigh(*pen(t,4*n),eigvals_only=True)
    m=int(60+t/2); d=abs(w[:m]-W[:m]); K=int(np.argmax(d>1e-6)) if (d>1e-6).any() else m
    print("t=%4.1f: size %d, used %d zeros, converged (1e-6): %d (up to s=%.1f; (n-t)/3=%.1f); error of the last used one %.2f; min gap over the used ones %.3e, over converged ones %.3e"%(t,n,m,K,W[K-1],(n-t)/3,d[-1],np.diff(w[:m]).min(),np.diff(W[:K]).min()))
