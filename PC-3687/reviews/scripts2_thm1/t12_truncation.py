import numpy as np, scipy.linalg as sl, time
t0=time.time()
def pencil(t,M):
    tau=t+0.5;k=np.arange(1,M+1);g=2.0**(1.0-k);b=np.sqrt(3)/2*tau**(-0.5)
    LL=np.zeros((M+1,M+1));LL[0,0]=-0.5-1/tau;LL[0,1:]=b*g;LL[1:,0]=b*g;LL[1:,1:]=np.diag(k-t)
    J,K=np.meshgrid(k,k,indexing='ij');CC=np.zeros((M+1,M+1));CC[0,0]=1
    CC[1:,1:]=2.0**(-abs(J-K).astype(float))-2.0**(-(J+K).astype(float));return LL,CC
def dL(t,N):
    tau=t+0.5;k=np.arange(1,N+1);g=2.0**(1.0-k);bp=-np.sqrt(3)/4*tau**(-1.5)
    D=np.zeros((N+1,N+1)); D[0,0]=tau**-2; D[0,1:]=bp*g; D[1:,0]=bp*g; D[1:,1:]=-np.eye(N); return D
def spec(t,N):
    L,C=pencil(t,N); w,V=sl.eigh(L,C); fp=np.einsum('ij,ij->j',V,dL(t,N)@V)/np.einsum('ij,ij->j',V,C@V); return w,fp
print("x    N    argmax n   s=f_n   f_n'  (all n< N-35)  |  converged part only (eigenvalue stable to 1e-8 between N and 2N): max |f_n'| , at n, s")
for x in (0.5,1.3,5.3,20.7,40.2,60.0):
    N=int(110+1.5*x); w,fp=spec(x,N); w2,fp2=spec(x,2*N)
    m=N-35; i=int(np.argmax(abs(fp[:m]))); conv=np.where(abs(w[:m]-w2[:m])<1e-8)[0]; K=len(conv) if len(conv)==m else int(np.argmax(abs(w[:m]-w2[:m])>=1e-8))
    j=int(np.argmax(abs(fp2[:K])))
    print("%5.1f %4d  %4d  %.4f  %.4f   |  K=%d  %.4f  n=%d s=%.4f"%(x,N,i,w[i],fp[i],K,fp2[j],j,w2[j]))
print("time",time.time()-t0)
