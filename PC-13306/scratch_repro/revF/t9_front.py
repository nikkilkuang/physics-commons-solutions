# Own nonlinear evolution: two g-SQG fronts in graph form, rescaled variables (gap 1), period P:
#   d_tau F_i = sum_k s_k th_k int K_per(X-X', F_i(X)-F_k(X')) (F_k'(X')-F_i'(X)) dX',    W_i = delta^(-1/2) F_i''.
# K_per = sum_n [K(X+nP,Y)-K(nP,0)]: the subtracted constant only gives a common drift. Self term: trapezoid + zeta correction.
# Datum: F_1=0, F_2=1+b delta^(1/2) phi(X) (one bump), i.e. the situation of Prop. 2.1. Prediction: linear strip, exp(-i xi A tau) mode by mode.
import numpy as np, sys, time
from numba import njit, prange, set_num_threads
from scipy.special import gamma, kv, zeta
from mpmath import zeta as mz
set_num_threads(4)
P=48.; N=384; h=P/N; X=(np.arange(N)-N//2)*h; k=2*np.pi*np.fft.fftfreq(N,h)
sg=np.array([-1.,1.])
def tables(al):
    m=np.arange(N); x=np.where(m<=N//2,m,m-N)*h; C=np.zeros((5,N)); bn=1.
    for j in range(5):
        s=2*al+2*j; n=np.arange(1,4001)[:,None]
        t=np.abs(x+n*P)**(-s)+np.abs(x-n*P)**(-s)-(2*(n*P)**(-s) if j==0 else 0)
        S=t.sum(0)
        if j==0: S+=s*(s+1)*x*x*P**(-s-2)*zeta(s+2,4001)       # tail of the second difference
        else: S+=2*P**(-s)*zeta(s,4001)
        C[j]=bn*S; bn*=(-al-j)/(j+1)
    return x,C
@njit(parallel=True)
def rhs(F,G,G2,G3,x,C,al,th,h,zc):
    n=F.shape[1]; out=np.zeros_like(F); sg=(-1.,1.)
    for p in prange(n):
        for i in range(2):
            tot=0.
            for kk in range(2):
                s=0.
                for r in range(n):
                    if kk==i and r==p: continue
                    m=(p-r)%n; y=F[i,p]-F[kk,r]; y2=y*y
                    K=(x[m]*x[m]+y2)**(-al)+C[0,m]+y2*(C[1,m]+y2*(C[2,m]+y2*(C[3,m]+y2*C[4,m])))
                    s+=K*(G[kk,r]-G[i,p])
                s*=h
                if kk==i:
                    q=1+G[i,p]**2; s-=zc*q**(-al)*(.5*G3[i,p]-al*G[i,p]*G2[i,p]**2/q)
                tot+=sg[kk]*th[kk]*s
            out[i,p]=tot
    return out
def D(F,m): 
    fh=np.fft.fft(F,axis=1); fh[:,N//2]=0; return np.fft.ifft((1j*k)**m*fh,axis=1).real
def run(al,th,delta,b,taumax,dt,outs):
    x,C=tables(al); s=2-2*al; zc=2*float(mz(-s))*h**(s+1)          # trapezoid(|u|^s phi) = int + 2 zeta(-s) h^(s+1) phi(0)+...
    th=np.array(th,float); ph=np.where(np.abs(X)<3,np.exp(-1/np.maximum(1-(X/3)**2,1e-300)+1),0.)*np.cos(1.0*X)
    ph=ph/np.sqrt(h*np.sum(D(ph[None],2)[0]**2)); e=b*np.sqrt(delta)
    F=np.vstack((np.zeros(N),1+e*ph)); I0=h*(np.sum(np.abs(x[1:])**(-2*al))+np.sum(C[0])); I1=h*np.sum((x*x+1)**(-al)+C.sum(0)); c0=.5*(th[0]-th[1])*(I0+I1)   # common drift, removed (Galilean)
    f=lambda F:rhs(F,D(F,1),D(F,2),D(F,3),x,C,al,th,h,zc)-c0*D(F,1)
    p=lambda z:2*gamma(1-2*al)*np.sin(np.pi*al)*z**(2*al-1); q=lambda z:2*np.sqrt(np.pi)/gamma(al)*(z/2)**(al-.5)*kv(.5-al,z); a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    kk=np.abs(k); kk[0]=1; A=np.array([[th[0]*p(kk),-th[1]*q(kk)],[th[0]*q(kk),-th[1]*p(kk)+th.sum()*a]]); m0=(A[0,0]+A[1,1])/2; n0=A[0,0]-m0; s2=(th[0]*th[1]*q(kk)**2-n0**2).astype(complex); ss=np.sqrt(s2)
    W0=np.fft.fft(b*D(ph[None],2)[0]); nt=int(round(taumax/dt)); res=[]
    nrm=lambda W:np.sqrt(h*np.sum(np.abs(W)**2,axis=-1))
    for it in range(nt+1):
        tau=it*dt
        if any(abs(tau-o)<dt/2 for o in outs):
            W=D(F,2)/np.sqrt(delta); c=np.cosh(kk*ss*tau); sh=np.sinh(kk*ss*tau)/ss
            L2=(c+1j*np.sign(k)*sh*n0)*W0; L1=1j*np.sign(k)*sh*th[1]*q(kk)*W0; lin=[np.sqrt(np.sum(np.abs(v)**2)/N*h) for v in (L1,L2)]
            res.append((tau,nrm(W[0]),nrm(W[1]),lin[0],lin[1],np.min(F[1]-F[0]),np.max(np.abs(D(F,1)))))
        k1=f(F); k2=f(F+dt/2*k1); k3=f(F+dt/2*k2); k4=f(F+dt*k3); F=F+dt/6*(k1+2*k2+2*k3+k4)
        if not np.all(np.isfinite(F)): print('blow up at tau',tau); break
    return res
if __name__=='__main__':
    al=float(eval(sys.argv[1])); th=(float(sys.argv[2]),float(sys.argv[3])); tm=float(sys.argv[4]); b=float(sys.argv[5]); outs=[tm*j/4 for j in range(5)]; DT=float(sys.argv[7]) if len(sys.argv)>7 else .04
    for d in [float(v) for v in sys.argv[6].split(',')]:
        t0=time.time(); r=run(al,th,d,b,tm,DT,outs); print(f'al={al:.4f} th={th} delta={d:.0e} b={b} ({time.time()-t0:.0f} s)')
        for v in r: print('   tau=%5.1f t=%.3g ||W1||/b=%9.4f ||W2||/b=%9.4f | linear %9.4f %9.4f | min gap %.3f max slope %.3f'%(v[0],v[0]*d**(2*al),v[1]/b,v[2]/b,v[3]/b,v[4]/b,v[5],v[6]),flush=True)
