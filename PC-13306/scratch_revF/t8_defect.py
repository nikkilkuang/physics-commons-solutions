# Own evaluation of dP/dtau for the two arcs of num/duality_defect.py, by the DIFFERENTIATED formula (3.12)/(8.7)
#   dP/dtau = sum int W_i d_tau psi_i - sum int psi_i' { sum s th [int K W_k - (int K(X-X',D_ik)-K(X',D_1k(0,.))) W_i - Q_ik] + d^(2al-1/2) sum s th B_ik }
# (u^ext=0, graphs end at +-r). Gauss-Jacobi next to X'=X. Independent of the authors' routine: only the data (arcs, bumps, psi) are the same.
import numpy as np, sys
from numba import njit, prange, set_num_threads
from scipy.special import gamma, kv, roots_jacobi
from scipy.optimize import brentq
set_num_threads(8)
r=0.5; NG=20
gl,gw=np.polynomial.legendre.leggauss(NG)
Pn=np.polynomial.Polynomial; base=Pn([1,0,-1])**7
bump=[.5*base*Pn([1,.7,-.4]), .4*base*Pn([.6,-1,.9])]
C=np.array([[np.pad((bp.deriv(m) if m else bp).coef,(0,20))[:20] for m in (0,1,2)] for bp in bump])
@njit
def bm(i,m,X):
    if abs(X)>=1: return 0.
    s=0.
    for j in range(19,-1,-1): s=s*X+CC[i,m,j]
    return s
CC=C.copy()
@njit
def geo(i,X,d,s1):
    x=d*X; sd=np.sqrt(d)
    F=(-s1*X+.3*x*X*(1-x)); G=(-s1+.6*x-.9*x*x); W=sd*(.6-1.8*x)      # F_i, F_i', W_i
    if i==1: F+=1+.9*sd*X+.8*x*X; G+=.9*sd+1.6*x; W+=sd*1.6
    return F+sd*bm(i,0,X), G+sd*bm(i,1,X), W+bm(i,2,X)
@njit
def dF(i,X,Y,d,s1):          # (F_i(X)-F_i(Y))/(X-Y) without cancellation in the polynomial part
    x=d*X; y=d*Y; sd=np.sqrt(d)
    q=-s1+.3*(x+y)-.3*(x*x+x*y+y*y)
    if i==1: q+=.9*sd+.8*(x+y)
    if abs(X)<1 or abs(Y)<1:
        h=X-Y
        if abs(h)>1e-4: q+=sd*(bm(i,0,X)-bm(i,0,Y))/h
        else: q+=sd*bm(i,1,.5*(X+Y))
    return q
@njit(parallel=True)
def inner(XX,d,al,th,s1,gl,gw,jx,jw):
    L=r/d; n=len(XX); out=np.zeros((2,n)); sg=np.array([-1.,1.])
    for j in prange(n):
        X=XX[j]
        # panels: |X'-X| graded by factor 1.7 from 0.5, plus edges at bump panels, 0 and +-L
        ed=[-L,L]
        for t in (-1.,-.75,-.5,-.25,0.,.25,.5,.75,1.): ed.append(t)
        g=.25
        while g<2*L:
            for y in (X-g,X+g):
                if -L<y<L: ed.append(y)
            for y in (-g,g):
                if -L<y<L: ed.append(y)
            g*=1.8
        e=np.sort(np.array(ed+[X])); 
        for i in (0,1):
            Fi,Gi,Wi=geo(i,X,d,s1); tot=0.
            F10=geo(0,0.,d,s1)[0]
            for k in (0,1):
                S=0.
                for m in range(len(e)-1):
                    a=e[m]; b=e[m+1]; h=b-a
                    if h<=0: continue
                    if i==k and (abs(a-X)<1e-300 or abs(b-X)<1e-300):      # singular end: weight |X-X'|^(-2al)
                        left=abs(a-X)<1e-300
                        for u in range(len(jx)):
                            z=h*(jx[u]+1)/2; Y=X+z if left else X-z; w=jw[u]*(h/2)**(1-2*al)
                            Fk,Gk,Wk=geo(k,Y,d,s1); sl=dF(i,X,Y,d,s1); A=(1+sl*sl)
                            # K W_k - K W_i - Q ;  dK/dY=-2al D (.)^(-1-al); D=sl*(X-Y)
                            Dm=sl*(X-Y); q=-2*al*Dm*A**(-1-al)*((Gk-Gi)/z)**2/np.sqrt(d)
                            S+=w*(A**(-al)*(Wk-Wi)-q)
                    else:
                        for u in range(len(gl)):
                            Y=(a+b)/2+h/2*gl[u]; w=h/2*gw[u]
                            Fk,Gk,Wk=geo(k,Y,d,s1); D=(X-Y)*dF(i,X,Y,d,s1) if i==k else Fi-Fk
                            R2=(X-Y)**2+D*D; K=R2**(-al)
                            S+=w*(K*(Wk-Wi)+2*al*D*K/R2*(Gk-Gi)**2/np.sqrt(d))
                # + W_i int K(X',D_1k(0,X')) dX'  : common to all X (done once below)
                # boundary term
                for sgn in (1.,-1.):
                    Y=sgn*L; Fk,Gk,Wk=geo(k,Y,d,s1); D=(X-Y)*dF(i,X,Y,d,s1) if i==k else Fi-Fk
                    S+=-sgn*((X-Y)**2+D*D)**(-al)*(Gk-Gi)/np.sqrt(d)
                tot+=sg[k]*th[k]*S
            out[i,j]=tot
    return out
@njit
def ctilde(d,al,th,s1,gl,gw,jx,jw):
    L=r/d; sg=np.array([-1.,1.]); ed=[-L,L,0.]
    for t in (-1.,-.75,-.5,-.25,.25,.5,.75,1.): ed.append(t)
    g=1.8
    while g<L: ed.append(g); ed.append(-g); g*=1.8
    e=np.sort(np.array(ed)); F0=geo(0,0.,d,s1)[0]; s=0.
    for k in (0,1):
        for m in range(len(e)-1):
            a=e[m]; b=e[m+1]; h=b-a
            if k==0 and (a==0. or b==0.):
                for u in range(len(jx)):
                    z=h*(jx[u]+1)/2; Y=z if a==0. else -z; sl=dF(0,0.,Y,d,s1); s+=sg[k]*th[k]*jw[u]*(h/2)**(1-2*al)*(1+sl*sl)**(-al)
            else:
                for u in range(len(gl)):
                    Y=(a+b)/2+h/2*gl[u]; D=F0-geo(k,Y,d,s1)[0]; s+=sg[k]*th[k]*h/2*gw[u]*(Y*Y+D*D)**(-al)
    return s
def symb(al):
    p=lambda x:2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); q=lambda x:2*np.sqrt(np.pi)/gamma(al)*(x/2)**(al-.5)*kv(.5-al,x)
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); return p,q,a,brentq(lambda x:p(x)-a,1e-8,1e3)
def run(al,th,ds,slope=lambda d:0.,fac=1.):
    p,q,a,ks=symb(al); w=.6
    ee=np.linspace(ks*(1-w),ks*(1+w),41); xi=((ee[:-1]+ee[1:])[:,None]/2+(ee[1]-ee[0])/2*gl).ravel(); xw=np.tile((ee[1]-ee[0])/2*gw,40)
    s=(xi-ks)/(w*ks); chi=np.exp(1-1/(1-s**2)); ps=np.array([(1+.3j)*chi*np.exp(.4j*xi),(.7-.5j)*chi*np.exp(-.3j*xi)])
    A=np.array([[th[0]*p(xi),-th[1]*q(xi)],[th[0]*q(xi),-th[1]*p(xi)+(th[0]+th[1])*a]]); dps=-1j*xi*np.einsum('kix,kx->ix',A,ps)
    ev=lambda X,h,m:(np.exp(1j*np.outer(X,xi))@(xw*h*(1j*xi)**m)).real/np.pi
    XM=260/(w*ks); st=2.0/ks/fac; wide=np.arange(1,XM+st,st); e=np.concatenate((-wide[::-1],[-.75,-.5,-.25,0,.25,.5,.75],wide))
    X=((e[:-1]+e[1:])[:,None]/2+(e[1:]-e[:-1])[:,None]/2*gl).ravel(); wX=((e[1:]-e[:-1])[:,None]/2*gw).ravel()
    jx,jw=roots_jacobi(NG,0,-2*al)       # weight (1+t)^(-2al): singular at t=-1, i.e. z=0
    P1=[ev(X,ps[i],1) for i in (0,1)]; T=[ev(X,dps[i],0) for i in (0,1)]; res=[]
    for d in ds:
        s1=slope(d); th_=np.array(th,float)
        I=inner(np.append(X,0.),d,al,th_,s1,gl,gw,jx,jw); ct=ctilde(d,al,th_,s1,gl,gw,jx,jw)
        W=[np.array([geo(i,t,d,s1)[2] for t in X]) for i in (0,1)]
        tot=0.
        for i in (0,1):          # subtract the TOTAL at X=0 (int psi'=0 on the line; the truncated tail would multiply a constant ~ delta^(2al-1))
            B=I[i,:-1]+ct*W[i]; B0=I[i,-1]+ct*geo(i,0.,d,s1)[2]; tot+=np.sum(wX*W[i]*T[i])-np.sum(wX*P1[i]*(B-B0))
        res.append(tot)
    return res,len(X)
if __name__=='__main__':
    ds=[1e-3,1e-6,1e-7,1e-8]; print('delta:',ds)
    for al in (.05,.1,1/6):
        for th in ((1.,1.),(1.,2.),(1.,-1.)):
            o,n=run(al,th,ds); print(f'al={al:.4f} th={th} n={n}',' '.join(f'{v:+.3e}' for v in o),' exponent 1e-7..1e-8: %.3f'%(np.log10(o[-2]/o[-1])),flush=True)
    for th in ((1.,1.),(1.,2.),(1.,-1.)):
        o,n=run(1/6,th,ds,slope=lambda d:.3*d**.25); print('slope .3 d^.25, al=1/6',th,' '.join(f'{v:+.3e}' for v in o),flush=True)
    for th in ((1.,1.),(1.,2.)):
        o,n=run(1/6,th,ds,slope=lambda d:.02); print('fixed slope .02, al=1/6',th,' '.join(f'{v:+.3e}' for v in o),flush=True)
