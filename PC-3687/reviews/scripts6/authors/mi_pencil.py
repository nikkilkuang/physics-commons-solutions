"""M_I for real t>1/2: zeros = eigenvalues of the self-adjoint pencil (2.8) (truncated; the last diagonal entry of L is set to 1, which is exact for vectors ~2^{-k}).
(1) comparison with the zeros of N_I evaluated from hypergeometric series; (2) speeds against the bound (2.9); (3) the gap function gamma(t) of (2.11), minimised on every unit interval.
An eigenvector for the zero s reaches up to k~3s+t; only zeros s<25 of the truncated pencil (size 100+t) are used; they are compared with the size 160+t."""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, mpmath as mp, scipy.linalg as sl
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
def pencil(t,n):
    L=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); L[-1,-1]=1; g=0.5**np.arange(n); tau=t+0.5; b=np.sqrt(0.75/tau)*g
    X=np.zeros((n+1,n+1)); X[0,0]=-0.5-1/tau; X[0,1:]=b; X[1:,0]=b; X[1:,1:]=np.diag(np.arange(1,n+1)-t); C=np.eye(n+1); C[1:,1:]=0.75*np.linalg.inv(L); return X,C
def zeros(t,n):
    X,C=pencil(t,n); s,y=sl.eigh(X,C); tau=t+0.5; d=np.zeros_like(X); d[0,0]=1/tau**2; d[0,1:]=d[1:,0]=-0.5/tau*X[0,1:]; d[1:,1:]=-np.eye(n); return s,np.einsum('ij,ik,kj->j',y,d,y)
def NI(s,t):
    q=mp.mpf(1)/4; return ((s+0.5)*(t+0.5)+1)*mp.hyp2f1(-s,-t,1-s-t,q)*mp.rgamma(1-s-t)+3*q*mp.hyp2f1(1-s,1-t,2-s-t,q)*mp.rgamma(2-s-t)
size=lambda t:int(100+t); SM=25
def one(t):
    s,v=zeros(t,size(t)); m=int((s<SM).sum()); tau=t+0.5; z=zeros(t,int(160+t)); return np.abs(v[:m]).max(),np.abs(v[:m]).max()/(3*(max(1,tau**-2)+0.5*tau**-1.5)),m,max(np.abs(s[:m]-z[0][:m]).max(),np.abs(v[:m]-z[1][:m]).max())
def gap(t): s,v=zeros(t,size(t)); return np.diff(s[s<SM]).min()
def window(k):
    x=np.linspace(k,k+1,81); y=np.array([gap(t) for t in x]); i=y.argmin(); r=minimize_scalar(gap,bounds=(x[max(i-1,0)],x[min(i+1,80)]),method='bounded',options={'xatol':1e-10}); return k,min(y[i],r.fun),r.x
def compare(t):
    mp.mp.dps=30; s,v=zeros(t,160); e=0; c=0
    for z in s[s<12]:
        a,b=mp.mpf(z)-mp.mpf('1.3e-8'),mp.mpf(z)+mp.mpf('0.9e-8'); fa=NI(a,t); assert fa*NI(b,t)<0          # a sign change brackets a zero of the series
        for _ in range(45):
            m=(a+b)/2; fm=NI(m,t)
            if fa*fm<=0: b=m
            else: a,fa=m,fm
        e=max(e,abs(a-z)); c+=1
    return c,float(e)
if __name__=="__main__":
    with Pool(14) as p:
        c=p.map(compare,(0.7,2.3,5.2,7.41,9.83,12.6)); print("zeros with s<12 at t=0.7,2.3,5.2,7.41,9.83,12.6:",[a for a,b in c],"; max difference between pencil and series:",max(b for a,b in c))
        ts=np.linspace(0.5,60,4001); R=np.array(p.map(one,ts,chunksize=20))
        print("4001 values of t in [1/2,60], all %d zeros with s<25: max speed %.4f, max speed/bound(2.9) %.4f; largest change of a zero or of its speed when the truncation 100+t is replaced by 160+t: %.1e"%(R[:,2].sum(),R[:,0].max(),R[:,1].max(),R[:,3].max()))
        W=p.map(window,range(1,25),chunksize=1); print("smallest gap on [k,k+1]:"); print("  "+", ".join("%d: %.3g"%(k,g) for k,g,x in W))
