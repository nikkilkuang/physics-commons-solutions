"""Numerical test of Proposition 3.6 (uniform matching bound), both parities: for n=k*n0 integrate the homogeneous linear system from the axis,
impose the equator data  odd: (kap1',psi1',n h)=m , d2=dist(n,2 alpha N)   or   even: (n kap1,n psi1,h')=m , d2=dist(n,alpha(2N-1)),
and tabulate  sup{ ||U||_n : |m|=1 (Euclidean) } * d1(n) d2(n) ; no power of n should appear.
The supremum over m is computed exactly at each grid point: ||U||_n is a sum of absolute values of linear functionals of m, so the supremum
over |m|=1 is the largest Euclidean length of their signed sums.   usage: check_matching.py z n0 kmin-kmax   (or a list k1,k2,...)   [workers, default 4]"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import sys, numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import ellipk
from scipy.optimize import brentq
def setup(z):
    lam=3*(1-z)/(3+z); dl=z*(1-z)/(3+z); E=z-lam; th0=np.sqrt(E)*ellipk(-dl); return lam,dl,E,th0,np.pi/2/th0
def rhs(d,Y,n,z,lam,dl,E):
    x=Y[0]; xd=-np.sqrt(max((1-x*x)*(1+dl*x*x),0)/E); u=Y[1:].reshape(8,-1); w=np.sqrt(z); B=1+z*x*x; mu=2*lam/E
    p0=(1-x*x)*(1+dl*x*x); p1=-2*x*(1+dl*x*x)+2*dl*x*(1-x*x); Pd=p1/(2*p0)*xd; bd=2*z*x/B*xd; ps=2*Pd-bd; Th=2*w/B*np.sqrt(p0/E)
    # W=psi0''-psi0'^2+P'psi0' ; psi0''=-Theta^2-mu B-P'psi0'  => W=-Theta^2-mu B-psi0'^2
    W=-Th*Th-mu*B-ps*ps
    a,ad,b,bd_,c,cd,h,hd=u; V=-Th*(hd+ps*h)-Th*Th*(b+2*a)
    add=-(n*n+2*n)*a-2*Pd*ad-mu*B*(b+c); bdd=-(n*n+n)*b-Pd*bd_+2*n*a+bd*ad-2*V+mu*B*(b+c)
    cdd=-n*n*c+2*n*b+bd*bd_+3*V-mu*B*(b+c); hdd=-(n*n+n+W)*h-Pd*hd-Th*(2*bd_+3*ad)
    return np.concatenate([[xd],np.concatenate([ad,add,bd_,bdd,cd,cdd,hd,hdd])])
def basis(z,n):
    lam,dl,E,th0,al=setup(z); mu=2*lam/E; M1=mu*(1+z); u2=(1+dl)/(2*E); e=0.004/n; t1=2*np.sqrt(z)*(1+dl)/(E*(1+z))
    cols=[]
    for a0,b0,h2 in ((1,0,0),(0,1,0),(0,0,1)):
        c0=2*a0; a2=(-(n*n+2*n)*a0-M1*(b0+c0))/6; b2=(-(n*n+n)*b0+2*n*a0+M1*(b0+c0))/4; c2=(-n*n*c0+2*n*b0-M1*(b0+c0))/2
        cols.append([a0+a2*e*e,2*a2*e,b0+b2*e*e,2*b2*e,c0+c2*e*e,2*c2*e,h2*e*e,2*h2*e])
    y0=np.concatenate([[1-u2*e*e],np.array(cols).T.ravel()]); ds=np.concatenate([np.geomspace(e,min(3/n,th0/2),40),np.linspace(min(3/n,th0/2),th0,max(400,int(12*n)))[1:]])
    s=solve_ivp(rhs,(e,th0),y0,args=(n,z,lam,dl,E),method='DOP853',rtol=1e-10,atol=1e-14*n**0,t_eval=ds); return ds,s.y[1:].reshape(8,3,-1),s.y[0]
def norm(d,U,n):
    a,ad,b,bd,c,cd,h,hd=np.abs(U); w=np.sqrt(d+1/n); m=np.minimum(1,n*d)
    return np.max(w*(ad/m+n*a+bd/m+n*b+hd/m+n*h/m**2)+cd/m+n*c)
def supnorm(d,V,n):
    """sup over |m|=1 of the norm of U=V.m ; V has shape (8,3,len(d)), order a,a',b,b',c,c',h,h'"""
    w=np.sqrt(d+1/n); m=np.minimum(1,n*d); q=[w*n,w/m,w*n,w/m,n+0*w,1/m,w*n/m**2,w/m]
    L=np.array([q[i]*V[i] for i in range(8)]); best=0
    for bits in range(128):
        e=np.array([1]+[1-2*((bits>>i)&1) for i in range(7)],float); best=max(best,np.max(np.sum(np.tensordot(e,L,axes=(0,0))**2,axis=0)))
    return np.sqrt(best)
def gammas(z,lmax):
    from numpy.polynomial import legendre as L
    import scipy.linalg as sl; from scipy.special import eval_jacobi
    lam,d,E,_,_=setup(z); N=lmax+30; x,wq=L.leggauss(2*N+60); Phi=[];dP=[]
    for k in range(N):
        P=eval_jacobi(k,2,2,x); Q=(k+5)/2*eval_jacobi(k-1,3,3,x) if k else 0*x; f=(1-x*x)*P; nr=np.sqrt(np.sum(wq*f*f)); Phi.append(f/nr); dP.append((-2*x*P+(1-x*x)*Q)/nr)
    Phi=np.array(Phi);dP=np.array(dP); p0=(1-x*x)*(1+d*x*x); V=4-4*d-2*lam+2*d*x*x+4*(1+d)**2*x*x/p0
    e=sl.eigh((dP*(wq*p0))@dP.T+(Phi*(wq*V))@Phi.T,(Phi*wq)@Phi.T,eigvals_only=True)[:lmax-1]; return np.sqrt(.25+e/E)-.5
def one(a):
    k,z,n0,al,G=a; n=k*n0; d,U,x=basis(z,n); d1=min(1,np.min(np.abs(n-G))); r=[]                                       # theta-derivative=-d/dd
    for O,d2 in ((np.array([-(U[3,:,-1]+U[5,:,-1]),-(U[3,:,-1]+2*U[1,:,-1]),n*U[6,:,-1]]),abs(n-2*al*round(n/(2*al)))),
                 (np.array([n*(U[2,:,-1]+U[4,:,-1]),n*(U[2,:,-1]+2*U[0,:,-1]),-U[7,:,-1]]),abs(n-al*(2*round((n/al-1)/2)+1)))):
        d2=min(1,d2); best=supnorm(d,np.einsum('ijk,jl->ilk',U,np.linalg.inv(O)),n); r.append((best*d1*d2,d2,best))
    return r[0][0],r[1][0],k,'k=%4d n=%7.2f d1=%.4f | odd: d2=%.4f sup||U||=%.3e *d1*d2=%.3f | even: d2=%.4f sup||U||=%.3e *d1*d2=%.3f'%((k,n,d1)+r[0][1:]+r[0][:1]+r[1][1:]+r[1][:1])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    z,n0=float(sys.argv[1]),float(sys.argv[2]); a=sys.argv[3]
    ks=[int(k) for k in a.split(',')] if '-' not in a else list(range(int(a.split('-')[0]),int(a.split('-')[1])+1))
    lam,dl,E,th0,al=setup(z); G=gammas(z,int(max(ks)*n0/al)+20)
    print('z=%.10f alpha=%.8f theta0=%.6f'%(z,al,th0))
    with ProcessPoolExecutor(int(sys.argv[4]) if len(sys.argv)>4 else 4) as P: res=list(P.map(one,[(k,z,n0,al,G) for k in ks],chunksize=1))
    print('\n'.join(r[3] for r in res))
    for i,s in enumerate(('odd','even')): r=[(q[i],q[2]) for q in res]; print('%s data: range of sup||U||*d1*d2 over the listed k: min %.3f (k=%d), max %.3f (k=%d)'%((s,)+min(r)+max(r)))
