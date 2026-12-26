"""High-precision approximate DSS solution (x,phi,mu) of the Einstein-scalar system in null gauge.
   x_S  + mu(eta-1)x_eta   = beta(x-gbar/2),             beta = 2 mu x_eta(S,0)
   phi_S+ mu(eta-1)phi_eta = beta/(2x) int_0^eta gbar phi_eta
   g = exp int_0^eta x phi_eta^2/x_eta,  gbar = (1/x) int_0^eta g x_eta;    x 2pi-periodic, phi antiperiodic in S.
Collocation: M (even) equispaced S-nodes on [0,2pi), N Gauss-Chebyshev nodes on [0,b].  Newton with a float64 LU of the
Jacobian and residuals in ARB arithmetic (iterative refinement).  NOT rigorous: only produces the approximate solution."""
import sys, time, numpy as np, scipy.linalg.lapack as lap
from numpy.polynomial import chebyshev as C
import flint
from flint import arb, arb_mat, acb
def np_ops(N,b):
    w=-np.cos(np.pi*(np.arange(N)+.5)/N); V=C.chebvander(w,N-1); Vi=np.linalg.inv(V); D=np.zeros((N,N)); P=np.zeros((N,N)); d0=np.zeros(N)
    for n in range(N):
        c=np.zeros(n+1); c[n]=1; P[:,n]=C.chebval(w,C.chebint(c,lbnd=-1))*b/2
        if n: dc=C.chebder(c); D[:,n]=C.chebval(w,dc)*2/b; d0[n]=C.chebval(-1.,dc)*2/b
    return dict(e=.5*b*(w+1),w=w,V=V,Vi=Vi,D=D@Vi,P=P@Vi,d0=d0@Vi,c0=C.chebvander(np.array([-1.]),N-1)[0]@Vi)
def tder(M):
    k=np.fft.fftfreq(M,1/M); k[M//2]=0; F=np.fft.fft(np.eye(M),axis=0); Dp=np.fft.ifft((1j*k)[:,None]*F,axis=0).real
    n=2*M; k=np.fft.fftfreq(n,1/n)/2; k[M]=0; F=np.fft.fft(np.eye(n),axis=0); Df=np.fft.ifft((1j*k)[:,None]*F,axis=0).real; return Dp,Df[:M,:M]-Df[:M,M:]
def amat(A): return arb_mat([[arb(float(v)) for v in r] for r in A])
class HP:
    """high-precision collocation operators"""
    def __init__(s,M,N,b):
        s.M,s.N=M,N; pi=arb.pi(); s.b=arb(b[0])/b[1]; th=[pi*(2*i+1)/(2*N) for i in range(N)]; s.w=[-(t.cos()) for t in th]; s.e=[s.b*(w+1)/2 for w in s.w]
        V=[[None]*N for _ in range(N)]                      # T_n(w_i) = (-1)^n cos(n th_i)
        cs=[ (pi*j/(2*N)).cos() for j in range(4*N)]
        V=arb_mat([[(cs[(n*(2*i+1))%(4*N)]*(-1)**n) for n in range(N)] for i in range(N)]); s.V=V
        s.Vi=arb_mat([[V[i,n]*(1 if n==0 else 2)/N for i in range(N)] for n in range(N)])
        dT=[[arb(0)]*N for _ in range(N)]                   # coefficient matrix of d/deta
        for n in range(1,N):
            for m in range(n-1,-1,-2): dT[m][n]=arb(2*n if m else n)*2/s.b
        dC=arb_mat(dT); IC=[[arb(0)]*N for _ in range(N+1)]
        for n in range(N):
            if n==0: IC[1][0]=arb(1)
            elif n==1: IC[2][1]=arb(1)/4; IC[0][1]=arb(1)/4 if False else arb(0)
            else: IC[n+1][n]=arb(1)/(2*(n+1)); IC[n-1][n]=-arb(1)/(2*(n-1))
        for n in range(N): IC[0][n]=-sum((IC[m][n]*(-1)**m for m in range(1,N+1)),arb(0))
        V1=arb_mat([[(cs[(n*(2*i+1))%(4*N)]*(-1)**n) for n in range(N+1)] for i in range(N)])
        s.D=V*dC*s.Vi; s.P=V1*arb_mat(IC)*(s.b/2)*s.Vi
        s.d0=arb_mat([[sum((dC[m,n]*(-1)**m for m in range(n%2^1,n,2)) if False else (dC[m,n]*(-1)**m for m in range(n)),arb(0)) for n in range(N)]])*s.Vi
        Dp=[[arb(0)]*M for _ in range(M)]; Da=[[arb(0)]*M for _ in range(M)]; h=2*pi/M
        for i in range(M):
            for j in range(M):
                if i!=j:
                    d=i-j; t=h*d/2; Dp[i][j]=arb((-1)**d)*t.cos()/t.sin()/2; Da[i][j]=arb((-1)**d)/t.sin()/2
        s.Dp,s.Da=arb_mat(Dp),arb_mat(Da); s.S=[h*i for i in range(M)]
        s.e1=[e-1 for e in s.e]
    def mul(s,A,B): return arb_mat([[A[i,j]*B[i,j] for j in range(A.ncols())] for i in range(A.nrows())])
    def resid(s,x,p,mu):
        """x,p: N x M arb matrices (space x time)"""
        N,M=s.N,s.M; xe=s.D*x; pe=s.D*p; be=s.d0*x; be=[2*mu*be[0,k] for k in range(M)]
        L=s.P*arb_mat([[x[i,k]*pe[i,k]**2/xe[i,k] for k in range(M)] for i in range(N)]); g=[[L[i,k].exp() for k in range(M)] for i in range(N)]
        G=s.P*arb_mat([[g[i][k]*xe[i,k] for k in range(M)] for i in range(N)]); gb=[[G[i,k]/x[i,k] for k in range(M)] for i in range(N)]
        J=s.P*arb_mat([[gb[i][k]*pe[i,k] for k in range(M)] for i in range(N)])
        xS=(s.Dp*x.transpose()).transpose(); pS=(s.Da*p.transpose()).transpose()
        R1=[[xS[i,k]+mu*s.e1[i]*xe[i,k]-be[k]*(x[i,k]-gb[i][k]/2) for k in range(M)] for i in range(N)]
        R2=[[pS[i,k]+mu*s.e1[i]*pe[i,k]-be[k]*J[i,k]/(2*x[i,k]) for k in range(M)] for i in range(N)]
        return np.array([[float(v.mid()) for v in r] for r in R1]).T,np.array([[float(v.mid()) for v in r] for r in R2]).T
def jac_lu(x,p,mu,o,Dp,Da):
    M,N=x.shape; n=M*N; D,P,d0,e=o['D'],o['P'],o['d0'],o['e']; J=np.zeros((2*n+1,2*n+1),dtype=np.float64,order='F'); I=np.eye(N)
    for k in range(M):
        for l in range(M):
            ii=np.arange(N); J[k*N+ii,l*N+ii]+=Dp[k,l]; J[n+k*N+ii,n+l*N+ii]+=Da[k,l]
    d=lambda v:v[:,None]
    for k in range(M):
        X,F=x[k],p[k]; xe,pe=D@X,D@F; g=np.exp(P@(X*pe**2/xe)); gb=(P@(g*xe))/X; Jt=P@(gb*pe); be=2*mu*(d0@X)
        lx=P*(pe**2/xe)-(P*(X*pe**2/xe**2))@D; lp=(P*(2*X*pe/xe))@D; bx=(P@(d(xe*g)*lx)+(P*g)@D)/d(X)-np.diag(gb/X); bp=(P@(d(xe*g)*lp))/d(X)
        a=slice(k*N,(k+1)*N); c=slice(n+k*N,n+(k+1)*N)
        J[a,a]+=mu*d(e-1)*D-2*mu*np.outer(X-.5*gb,d0)-be*(I-.5*bx); J[a,c]+=.5*be*bp
        J[c,a]+=-2*mu*np.outer(Jt/(2*X),d0)-be/(2*d(X))*((P*pe)@bx)+np.diag(be*Jt/(2*X**2)); J[c,c]+=mu*d(e-1)*D-be/(2*d(X))*((P*pe)@bp+(P*gb)@D)
        J[a,2*n]=(e-1)*xe-be/mu*(X-.5*gb); J[c,2*n]=(e-1)*pe-be/mu*Jt/(2*X)
    S=2*np.pi*np.arange(M)/M; J[2*n,n:2*n]=np.kron(np.sin(S/2),o['c0'])/M
    lu,piv,info=lap.dgetrf(J,overwrite_a=1); assert info==0; return lu,piv
def main(M,N,b,start,out,prec=170,tol=1e-29,maxit=9):
    flint.ctx.prec=prec; t0=time.time(); bf=b[0]/b[1]; d=np.load(start); x,H,mu,b0=d['x'],d['H'],float(d['mu']),float(d['b']); M0,N0=x.shape
    o0=np_ops(N0,b0); xe=x@o0['D'].T; p=((H*xe)@o0['P'].T)/x; o=np_ops(N,bf); W=C.chebvander(2*o['e']/b0-1,N0-1)@o0['Vi']; x,p=x@W.T,p@W.T
    def rt(f,anti):
        g=np.vstack([f,-f]) if anti else f; m=len(g); G=np.fft.fft(g,axis=0)/m; k=np.fft.fftfreq(m,1/m)*(.5 if anti else 1); return np.real(np.exp(1j*np.outer(2*np.pi*np.arange(M)/M,k))@G)
    x,p=rt(x,False),rt(p,True); Dp,Da=tder(M); lu,piv=jac_lu(x,p,mu,o,Dp,Da); print('LU done %.0fs'%(time.time()-t0),flush=True)
    hp=HP(M,N,b); print('HP ops %.0fs'%(time.time()-t0),flush=True); xa=amat(x.T); pa=amat(p.T); mua=arb(mu); n=M*N; S=2*np.pi*np.arange(M)/M; c0=o['c0']
    w0=arb_mat([[ (-1)**nn for nn in range(N)]])*hp.Vi; sn=[(s/2).sin() for s in hp.S]
    for it in range(maxit):
        R1,R2=hp.resid(xa,pa,mua); q=w0*pa; ph=float((sum((sn[k]*q[0,k] for k in range(M)),arb(0))/M).mid()); r=np.concatenate([R1.ravel(),R2.ravel(),[ph]]); sc=np.abs(r).max()
        z,info=lap.dgetrs(lu,piv,(-r/sc)); z=z.astype(float)*sc; dx=z[:n].reshape(M,N); dp=z[n:2*n].reshape(M,N)
        xa=arb_mat([[ (xa[i,k]+arb(dx[k,i])).mid() for k in range(M)] for i in range(N)]); pa=arb_mat([[ (pa[i,k]+arb(dp[k,i])).mid() for k in range(M)] for i in range(N)]); mua=(mua+arb(z[2*n])).mid()
        print(it,'|R| %.2e |d| %.2e  mu %s  %.0fs'%(sc,np.abs(z).max(),mua.str(32,radius=False),time.time()-t0),flush=True)
        if np.abs(z).max()<tol: break
    cx,cp=hp.Vi*xa,hp.Vi*pa; digs=int(prec*.30103)
    with open(out,'w') as f:
        f.write('%d %d %d %d\n%s\n'%(M,N,b[0],b[1],mua.str(digs,radius=False)))
        for c in (cx,cp):
            for nn in range(N): f.write(' '.join(c[nn,k].mid().str(digs,radius=False) for k in range(M))+'\n')
    print('saved',out,'%.0fs'%(time.time()-t0))
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]),(int(sys.argv[3]),int(sys.argv[4])),sys.argv[5],sys.argv[6])
