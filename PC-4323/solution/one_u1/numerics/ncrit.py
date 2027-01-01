"""[N] critical real value n_c of the cone parameter: on the electric member with |K| = const (r = 0) the linearisation of (10.3) in r has a solution with angular number j iff 6 is an eigenvalue of
    -(w f')' + (j^2/4) nu^4/(D^4 w) f = lambda f ,   w = X(1-X) ,  D = 1+(nu-1)X ,  nu = sqrt n ,   0 < X < 1 .
Galerkin method: f = X^a0 (1-X)^a1 g with the exact exponents a0 = j nu^2/2, a1 = j/2 and polynomials g.  With the weight X^(2a0-1)(1-X)^(2a1-1) of the Gauss rule all integrands are smooth, so the convergence is exponential.
(An earlier version used the weight X^(2a0)(1-X)^(2a1), for which the integrands contain 1/w; it converged slowly and gave 16.8738.)
Second method (independent): Frobenius series at both ends and integration of the differential equation with mpmath; the Wronskian at X = 1/2 vanishes at n_c.
usage: ncrit.py [second]     the second method only with the argument (about 2 minutes); recorded output of "ncrit.py second": ncrit.txt"""
import sys,numpy as np
from scipy.special import roots_jacobi,eval_jacobi
from scipy.linalg import eigh
from scipy.optimize import brentq
def lam(n,j=1,k=0,M=40,Q=160):
    nu=np.sqrt(n); a0=j*nu**2/2; a1=j/2; t,W=roots_jacobi(Q,2*a1-1,2*a0-1); X=(1+t)/2; w=X*(1-X); D=1+(nu-1)*X
    P=np.array([eval_jacobi(i,2*a1,2*a0,t) for i in range(M)]); dP=np.array([0*t if i==0 else (i+2*a1+2*a0+1)*eval_jacobi(i-1,2*a1+1,2*a0+1,t) for i in range(M)])      # d/dX
    h=np.sqrt((P*P*W*w).sum(1)); P/=h[:,None]; dP/=h[:,None]; q=w*dP+(a0*(1-X)-a1*X)*P
    A=(q*W)@q.T+(P*W*(j*j/4*(nu/D)**4))@P.T; B=(P*W*w)@P.T; return eigh((A+A.T)/2,(B+B.T)/2,eigvals_only=True)[k]
def wronskian(n,j=1,dps=30):
    import mpmath as mp
    mp.mp.dps=dps; n=mp.mpf(n); nu=mp.sqrt(n); w=lambda X:X*(1-X); D=lambda X:1+(nu-1)*X
    F=lambda X,Y:[Y[1],(-(1-2*X)*Y[1]+(mp.mpf(j*j)/4*nu**4/(D(X)**4*w(X))-6)*Y[0])/w(X)]
    def side(left):
        # f = s^a g(s), s = distance to the end; the power series of g is determined by its recursion, computed numerically from the Taylor coefficients
        N=40; a=(j*n/2) if left else mp.mpf(j)/2
        W=[mp.mpf(0),mp.mpf(1),mp.mpf(-1)]                                                      # w(s) = s-s^2 for both ends
        D0,D1=(mp.mpf(1),nu-1) if left else (nu,-(nu-1)); V=mp.taylor(lambda s:mp.mpf(j*j)/4*nu**4/(D0+D1*s)**4,0,N)     # potential times w
        # w(w f')' - (V - 6 w) f = 0;  w d/ds acts on s^(a+i) as (a+i)(s^(a+i)-s^(a+i+1)); so with u=w f': u_i=(a+i)g_i-(a+i-1)g_(i-1), and w u' - V f + 6 w f = 0
        g=[mp.mpf(1)]; u=[a*g[0]]
        for i in range(1,N):
            # unknown g_i: (a+i)u_i-(a+i-1)u_(i-1) = sum_k V_k g_(i-k) - 6(g_(i-1)-g_(i-2)); u_i=(a+i)g_i-(a+i-1)g_(i-1)
            r=sum(V[k]*g[i-k] for k in range(1,i+1))-6*(g[i-1]-(g[i-2] if i>1 else 0))+(a+i-1)*u[i-1]+(a+i)*(a+i-1)*g[i-1]
            gi=r/((a+i)**2-V[0]); g.append(gi); u.append((a+i)*gi-(a+i-1)*g[i-1])
        s=mp.mpf(1)/50; f=s**a*sum(c*s**i for i,c in enumerate(g)); up=s**a*sum(c*s**i for i,c in enumerate(u)); return s,f,up/w(s)
    out=[]
    for left in (True,False):
        s,f,fp=side(left); X0=s if left else 1-s; y=[f,fp if left else -fp]; c=1/mp.sqrt(y[0]**2+y[1]**2); y=[c*v for v in y]
        sol=mp.odefun(F,X0,y,tol=mp.mpf(10)**(-20)) if left else mp.odefun(lambda Z,Y:[-v for v in F(1-Z,Y)],s,y,tol=mp.mpf(10)**(-20)); Y=sol(mp.mpf(1)/2); out.append(Y)
    return out[0][0]*out[1][1]-out[0][1]*out[1][0]
if __name__=='__main__':
    for j in (1,2,3):
        for k in range(3):
            v1=lam(1.0,j,k); g=np.linspace(1,60,60); v=[lam(x,j,k)-6 for x in g]; r=[brentq(lambda x:lam(x,j,k)-6,g[i],g[i+1],xtol=1e-12) for i in range(len(g)-1) if v[i]*v[i+1]<0]
            print('j',j,'k',k,'eigenvalue at n=1: %.10f'%v1,'roots n_c:',['%.8f'%x for x in r])
    for M,Q in ((20,80),(30,120),(40,160),(60,240)): print('convergence: M=%d Q=%d  n_c = %.10f'%(M,Q,brentq(lambda x:lam(x,1,0,M,Q)-6,16,18,xtol=1e-13)))
    if 'second' in sys.argv[1:]:
        import mpmath as mp
        a,b=mp.mpf('16.8'),mp.mpf('16.9'); print('second method: n_c =',mp.nstr(mp.findroot(wronskian,(a,b),solver='anderson',tol=1e-24,verify=False),14))
