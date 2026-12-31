"""Referee D: P' from the right side of (8.7), with difference kernels (no cancellation), for explicit graphs and Gaussian-type psi (no cut-off needed, R=infinity),
d_tau psi defined by (8.2).  Independent of num/duality_defect.py (that one uses the undifferentiated velocity).
P' = -sum_ik s_k th_k int int psi_i'(X)[K(X-X',D_ik)-K_ik(X-X')]W_k(X') + sum_k int (Lam_k-lam_k)psi_k'W_k + sum_ik s_k th_k int psi_i' Q_ik + sum e_i  (u^ext=0)."""
import numpy as np
from numba import njit, prange
from scipy.special import gamma
gl,gw=np.polynomial.legendre.leggauss(12)
def comp(e):
    e=np.unique(np.asarray(e)); a=e[:-1,None]; b=e[1:,None]; return ((a+b)/2+(b-a)/2*gl).ravel(), ((b-a)/2*gw).ravel()
r=.5
# f1=-s1 x+a1 x^2+a2 x^3 , f2 = d + (-s1+t1 d^.5) x + b1 x^2+b2 x^3 ; bumps amp*gauss in curvature-size 1 at scale d
par=np.array([[.3,-.3],[1.1,-.2]]); bp=np.array([[.5,1.1,.4],[.6,.9,-.5]])
@njit
def G(i,X,m,bp):
    A,s,m0=bp[i]; Z=X-m0; z=A*np.exp(-(s*Z)**2)
    if m==0: return z
    if m==1: return -2*s*s*Z*z
    return ((2*s*s*Z)**2-2*s*s)*z
@njit
def FF(i,X,d,s1,par,bp):
    x=d*X; sl=-s1+(.9*np.sqrt(d) if i==1 else 0.)
    F=(1. if i==1 else 0.)+sl*X+par[i,0]*x*X+par[i,1]*x*x*X+np.sqrt(d)*(G(i,X,0,bp)-G(0,0.,0,bp))
    Fp=sl+2*par[i,0]*x+3*par[i,1]*x*x+np.sqrt(d)*G(i,X,1,bp)
    W=np.sqrt(d)*(2*par[i,0]+6*par[i,1]*x)+G(i,X,2,bp)
    return F,Fp,W
@njit
def dK(X,D,same,al):          # K(X,D)-K_ik(X)
    if same: return np.abs(X)**(-2*al)*np.expm1(-al*np.log1p(D*D/(X*X)))
    return (X*X+1)**(-al)*np.expm1(-al*np.log1p((D*D-1)/(X*X+1)))
@njit
def Kc(X,same,al): return np.abs(X)**(-2*al) if same else (X*X+1)**(-al)
@njit
def dYK(X,D,al): return -2*al*D*(X*X+D*D)**(-al-1)
@njit
def cells(x,L):
    """cell edges on [-L,L], graded at x (from both sides) and at 0, uniform 0.5 on [-15,15]"""
    e=np.empty(700); n=0; e[0]=-L; e[1]=L; e[2]=x; n=3
    h=2*L
    while h>1e-12:
        for c in (x,0.):
            for t in (c-h,c+h):
                if -L<t<L: e[n]=t; n+=1
        h/=1.8
    t=-15.
    while t<=15.:
        if -L<t<L: e[n]=t; n+=1
        t+=.5
    return np.sort(e[:n])
@njit(parallel=True)
def parts(X,wX,P1,d,al,th,s1,par,bp,gl,gw,L):
    sg=np.array([-1.,1.]); n=len(X); kern=np.zeros(n); lamt=np.zeros(n); qt=np.zeros(n); et=np.zeros(n)
    for j in prange(n):
        x=X[j]; ed=cells(x,L)
        for i in range(2):
            Fi,Fpi,Wi=FF(i,x,d,s1,par,bp); F10,_,_=FF(0,0.,d,s1,par,bp); sk=0.; sl=0.; sq=0.; se=0.
            for m in range(len(ed)-1):
                a=ed[m]; hh=(ed[m+1]-a)/2
                if hh<1e-14*(1+abs(a)): continue
                for g in range(len(gl)):
                    y=a+hh*(1+gl[g]); w=hh*gw[g]
                    if y==x or y==0.: continue
                    acc=0.
                    for k in range(2):
                        c=sg[k]*th[k]; same=(i==k); Fk,Fpk,Wk=FF(k,y,d,s1,par,bp); dk=dK(x-y,Fi-Fk,same,al)
                        sk-=c*w*dk*Wk; acc+=c*(dk-dK(y,F10-Fk,k==0,al)); sq+=c*w*dYK(x-y,Fi-Fk,al)*(Fpk-Fpi)**2/np.sqrt(d)
                    sl+=w*acc
            for k in range(2):
                c=sg[k]*th[k]
                for y,o in ((L,1.),(-L,-1.)):
                    Fk,Fpk,Wk=FF(k,y,d,s1,par,bp); se+=o*c*((x-y)**2+(Fi-Fk)**2)**(-al)*(Fpk-Fpi)/np.sqrt(d)
            kern[j]+=P1[i,j]*sk; lamt[j]+=P1[i,j]*Wi*sl; qt[j]+=P1[i,j]*sq; et[j]+=P1[i,j]*se
    return kern,lamt,qt,et
def run(al,th,d,s1,flip=1.):
    L=r/d; q=[(1.,.8,.3,.9),(.7,.6,-.4,1.2)]
    def psi1(i,X):
        A,s,m0,k=q[i]; return (A*np.exp(-(s*(X-m0))**2+1j*k*X)*(-2*s*s*(X-m0)+1j*k)).real
    X,wX=comp(np.linspace(-12,12,97)); P1=np.array([psi1(i,X) for i in (0,1)])
    kern,lamt,qt,et=parts(X,wX,P1,d,al,np.array(th),s1,par,bp,gl,gw,L)
    sg=(-1.,1.)
    W=np.array([[FF(i,x,d,s1,par,bp)[2] for x in X] for i in (0,1)])
    tail=0.   # -int_{|X'|>L}[K_ik(X-X')-K_1k(X')]dX' = O(L^{-1-2al}); leading term in closed form (the quadrature of the difference is pure rounding error)
    for i in (0,1):
        for k in (0,1):
            v=2*al*X**2*L**(-2*al-1)+(0. if i==0 else (1. if k==1 else -1.)*2*al/(2*al+1)*L**(-2*al-1))       # K_ik - K_1k at infinity: k=1: K1-K0 ~ -al V^(-2al-2); k=2: K0-K1 ~ +al V^(-2al-2)
            tail-=sg[k]*th[k]*np.sum(wX*P1[i]*W[i]*v)
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    lam=np.sum(wX*lamt)+tail
    if flip<0: lam+=2*(th[0]+th[1])*a*np.sum(wX*P1[1]*W[1])       # control: lambda_2 with the wrong sign
    return np.sum(wX*kern),lam,np.sum(wX*qt),np.sum(wX*et)
if __name__=='__main__':
    D=[1e-3,1e-5,1e-7,1e-9,1e-11]
    for al in (.05,.1,1/6):
        for th in ((1.,1.),(1.,2.),(1.,-1.)):
            for nm,sl in (('slope 0       ',lambda d:0.),('slope .3d^1/4 ',lambda d:.3*d**.25)):
                o=[run(al,th,d,sl(d)) for d in D]; t=[sum(x) for x in o]
                ex=' '.join(f'{np.log(abs(t[j-1]/t[j]))/np.log(D[j-1]/D[j]):+.3f}' for j in range(1,len(D)))
                print(f"al={al:.3f} th={th} {nm} P'={' '.join(f'{x:+.2e}' for x in t)} | exponents {ex} | parts at 1e-7: kernel {o[2][0]:+.1e} Lambda {o[2][1]:+.1e} Q {o[2][2]:+.1e} e {o[2][3]:+.1e}",flush=True)
    print("control (lambda_2 sign flipped), al=1/6 th=(1,2):",[f'{sum(run(1/6,(1.,2.),d,0.,-1.)):+.4f}' for d in (1e-5,1e-9)])
