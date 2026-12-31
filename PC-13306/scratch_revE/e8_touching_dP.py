# Referee E. Geometry of Corollary 8.2(c): two TOUCHING unit circles, bump on the upper one at x_k, delta=g(x_k); base point (x_k,f1(x_k)), NOT the contact point.
# dP/dtau at tau=0 from the full contour velocity of both closed curves (kappa0=1):  dP/dtau = sum_i int W_i d_tau psi_i dX + d^(2al-3/2) sum_i int (v_i + c' f_i') psi_i'' dX,
# psi solves the adjoint system (8.2). (8.8) predicts that this tends to 0 although the individual terms do not. Own code (panels, Gauss-Legendre), no use of num/*.py.
import numpy as np, sys
from numba import njit, prange, set_num_threads
from scipy.special import gamma, kv
from scipy.optimize import brentq
set_num_threads(8)
g16,w16=np.polynomial.legendre.leggauss(16)
def panels(e):
    e=np.asarray(e); a,b=e[:-1,None],e[1:,None]; return ((a+b)/2+(b-a)/2*g16).ravel(),((b-a)/2*w16).ravel()
# bump phi(X)=N (1-X^2)^6 (1+X/2), |phi|<=1, and derivatives as polynomials
pb=np.polynomial.Polynomial([1,0,-1])**6*np.polynomial.Polynomial([1,.5]); gr=np.linspace(-1,1,4001); pb=pb/np.max(np.abs(pb(gr)))
C=np.zeros((3,16)); 
for m in range(3):
    c=(pb.deriv(m) if m else pb).coef; C[m,:len(c)]=c
@njit
def bump(m,X,C):
    if abs(X)>=1: return 0.
    s=0.
    for c in C[m][::-1]: s=s*X+c
    return s
@njit
def FH(i,X,xk,d,b,C):       # rescaled graph and slope: F_i=(f_i(x)-f_1(x_k))/d, H_i=f_i'(x)/sqrt(d), x=x_k+dX, circles written without cancellation
    x=xk+d*X; s=np.sqrt(1-x*x); q=X*(2*xk+d*X)/(np.sqrt(1-xk*xk)+s); h=x/s/np.sqrt(d)
    if i==0: return -q,-h
    return q+1.+np.sqrt(d)*b*bump(0,X,C), h+b*bump(1,X,C)
@njit(parallel=True)
def graphpart(X,xk,d,al,th,b,C,g,w,Lm,Lp):
    # sum_k sigma_k th_k int K(X-X',D_ik)(H_k(X')-H_i(X))dX' for i=0,1 and c~ = sum_k sigma_k th_k int K(X',D_1k(0,X'))dX'
    n=len(X); out=np.zeros((2,n+1)); sg=np.array([-1.,1.]); base=np.array([-1.,-.6,-.2,.2,.6,1.,0.,-1/np.sqrt(d)])
    for j in prange(n+1):
        x=X[j] if j<n else 0.; ng=70; ed=np.empty(2*ng+len(base)+3); m=0
        for s in range(ng):
            r=(Lp-Lm)*2.2**(-s)
            for y in (x-r,x+r):
                if Lm<y<Lp: ed[m]=y; m+=1
        for y in base: 
            if Lm<y<Lp: ed[m]=y; m+=1
        ed[m]=x; ed[m+1]=Lm; ed[m+2]=Lp; m+=3; e=np.sort(ed[:m]); F0,H0=FH(0,x,xk,d,b,C); F1,H1=FH(1,x,xk,d,b,C); a0=0.; a1=0.
        for p in range(m-1):
            h=(e[p+1]-e[p])/2
            if h<1e-14*(1+abs(x)): continue
            for u in range(len(g)):
                y=(e[p]+e[p+1])/2+h*g[u]; ww=h*w[u]
                for k in (0,1):
                    Fk,Hk=FH(k,y,xk,d,b,C)
                    if j==n: a0+=sg[k]*th[k]*ww*((x-y)**2+(F0-Fk)**2)**(-al)
                    else:
                        a0+=sg[k]*th[k]*ww*((x-y)**2+(F0-Fk)**2)**(-al)*(Hk-H0); a1+=sg[k]*th[k]*ww*((x-y)**2+(F1-Fk)**2)**(-al)*(Hk-H1)
        out[0,j]=a0; out[1,j]=a1
    return out
def symb(al):
    nu=.5-al; p=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); q=lambda x: p(x)*2**(1-nu)/gamma(nu)*x**nu*kv(nu,x); a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); return p,q,a,brentq(lambda x:p(x)-a,1e-8,1e3)
def dP(al,th,xk,b=1.,variant=''):
    d=2*xk*xk/(1+np.sqrt(1-xk*xk)); p,q,a,ks=symb(al); xi,xw=panels(np.linspace(.45*ks,1.55*ks,25)); chi=np.exp(1-1/(1-((xi-ks)/(.55*ks))**2))
    psih=np.array([(.8-.4j)*chi*np.exp(.3j*xi),(.6+.7j)*chi*np.exp(-.5j*xi)]); lam=(th[0]+th[1])*a*(-1 if variant=='lam' else 1)
    A=np.array([[th[0]*p(xi),-th[1]*q(xi)],[th[0]*q(xi),-th[1]*p(xi)+lam]]); M=A if variant=='A' else A.transpose(1,0,2); dps=-1j*xi*np.einsum('ikx,kx->ix',M,psih)
    ev=lambda X,h,m: (np.exp(1j*np.outer(X,xi))@(xw*h*(1j*xi)**m)).real/np.pi
    XM=300/ks*1.0; st=2./ks; e=np.concatenate((-np.arange(1,XM,st)[::-1],[-.7,-.4,-.1,.2,.5,.8],np.arange(1,XM,st))); X,wX=panels(e)
    th=np.array(th,float); xe=.5; Lm,Lp=(-xe-xk)/d,(xe-xk)/d; gp=graphpart(X,xk,d,al,th,b,C,g16,w16,Lm,Lp); ct=gp[0,-1]
    F=np.array([[FH(i,t,xk,d,b,C)[0] for t in X] for i in (0,1)]); Hh=np.array([[FH(i,t,xk,d,b,C)[1] for t in X] for i in (0,1)])
    G=gp[:,:-1]+ct*Hh
    # rest of the two circles, |x'|>1/2: velocity u^ext (smooth near the base point); positions relative to the base point (x_k,f1(x_k))
    f0=xk*xk/(1+np.sqrt(1-xk*xk)); s0=np.arcsin(xe); ph,wp=panels(np.linspace(s0,2*np.pi-s0,41))
    def uext(dx,dy):    # at base + (dx,dy)
        u=np.zeros((2,len(dx)))
        for k,cy,sgn in ((0,-1.,1.),(1,1.,-1.)):  # lower circle: top at angle 0: (sin s... ) counterclockwise param
            if k==0: zx,zy=-np.sin(ph),-1+np.cos(ph); tx,ty=-np.cos(ph),-np.sin(ph)      # starts at top (0,0), goes left: counterclockwise
            else:    zx,zy=np.sin(ph),1-np.cos(ph); tx,ty=np.cos(ph),np.sin(ph)           # starts at bottom (0,0), goes right: counterclockwise
            r2=(xk+dx[:,None]-zx)**2+(-f0+dy[:,None]-zy)**2; K=r2**(-al); u[0]+=th[k]*(K*tx)@wp; u[1]+=th[k]*(K*ty)@wp
        return u
    u0=uext(np.zeros(1),np.zeros(1))
    for i in (0,1):
        u=uext(d*X,d*F[i])-u0; G[i]+=d**(2*al-1.5)*(u[1]-np.sqrt(d)*Hh[i]*u[0])
    # remove affine part (int psi''=int X psi''=0)
    for i in (0,1):
        j1,j2=np.argmin(abs(X+50)),np.argmin(abs(X-50)); sl=(G[i,j2]-G[i,j1])/(X[j2]-X[j1]); G[i]-=G[i,j1]+sl*(X-X[j1])
    W=np.array([-np.sqrt(d)*(1-(xk+d*X)**2)**-1.5, np.sqrt(d)*(1-(xk+d*X)**2)**-1.5+b*np.array([bump(2,t,C) for t in X])])
    t1=sum(np.sum(wX*W[i]*ev(X,dps[i],0)) for i in (0,1)); t2=[np.sum(wX*G[i]*ev(X,psih[i],2)) for i in (0,1)]
    return d,t1,t2[0],t2[1],t1+t2[0]+t2[1]
if __name__=='__main__':
    for al in (1/6,.1):
        for th in ((1.,1.),(1.,2.),(2.,1.),(-1.,-3.)):
            print(f'alpha={al:.4f} theta={th}'); pr=None
            for xk in (1e-2,10**-2.5,1e-3,10**-3.5):
                r=dP(al,th,xk); print(f'   x_k={xk:.2e} delta={r[0]:.2e}: int W d_tau psi={r[1]:+.5f}, velocity terms {r[2]:+.5f} {r[3]:+.5f}, sum={r[4]:+.2e}'+('' if pr is None else f'  exponent {np.log(abs(pr[4]/r[4]))/np.log(pr[0]/r[0]):+.2f}'),flush=True); pr=r
    print('controls alpha=1/6 theta=(1,2), x_k=1e-3: wrong lambda %.4f, A instead of transpose %.4f'%(dP(1/6,(1.,2.),1e-3,variant='lam')[4],dP(1/6,(1.,2.),1e-3,variant='A')[4]))
