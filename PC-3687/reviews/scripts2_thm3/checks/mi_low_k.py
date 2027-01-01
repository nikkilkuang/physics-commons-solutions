"""Referee: is the statement 'two branch points for each k>=7, one for k=6, none for k<=5' complete?  Non-real zeros of N_I(.,t), t real, -1/2-1 <= t < -1/2 (eigenvalues of the pencil)."""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
def zeros(t,n=120):
    A=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); A[-1,-1]=1; g=0.5**np.arange(n); tau=t+0.5
    K=np.zeros((n+1,n+1)); K[0,0]=-0.5-1/tau; K[0,1:]=-1.5/tau*g; K[1:,0]=-0.5*g; K[1:,1:]=np.diag(np.arange(1,n+1)-t)
    Ci=np.eye(n+1); Ci[1:,1:]=A/0.75
    e=np.linalg.eigvals(Ci@K); return e[np.abs(e)<40]
prev=None; ev=[]
ts=np.concatenate([np.arange(-1.6,-0.61,0.0005),np.arange(-0.61,-0.545,0.00000523)])
for t in ts:
    e=zeros(t); c=e[e.imag>1e-7]; n=len(c)
    if prev is not None and n!=prev[0]: ev.append((round(prev[1],6),round(t,6),prev[0],n,(c if n>prev[0] else prev[2])[0].real))
    prev=(n,t,c)
print("changes of the number of complex pairs on [-1.6,-0.545] (between t, t', pairs before, after, Re s of the pair):")
for x in ev: print("   ",x)
for t in (-1.6,-1.2,-0.9,-0.7,-0.61): print("t=%.2f complex zeros with Im s>0:"%t,np.round([z for z in zeros(t) if z.imag>1e-7],4))
