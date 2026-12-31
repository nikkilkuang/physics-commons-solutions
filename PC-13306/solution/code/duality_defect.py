"""Test of the dual identity used for explicit error control (S13). Version after review D (first version: drafts/duality_defect_v0_reviewed_by_D.py).
Fixed explicit graphs f1<f2 on [-1/2,1/2] with gap delta at 0 and bumps b_i delta^(3/2) phi_i(x/delta) on BOTH graphs; velocity = contour integral over the graphs only (kappa0=1, u^ext=0).
psi is used without the cut-off chi_R of Section 8.
P = sum_i int W_i psi_i dX,  psi = band-limited solution of the adjoint linear system d/dtau psi^ = -i xi A(xi)^T psi^.
dP/dtau is computed from the UNDIFFERENTIATED velocity v_i (first formula in the proof of Lemma 3.6), in rescaled variables with H_i = delta^(-1/2) f_i'(delta X):
   dP/dtau = sum_i int W_i d_tau psi_i dX + sum_i int psi_i'' [ V_i + c~ H_i ] dX,  V_i = sum_k s_k th_k int K(X-X',D_ik)(H_k(X')-H_i(X)) dX',  c~ = sum_k s_k th_k int K(X',D_1k(0,X')) dX'.
Expected: dP/dtau -> 0 as delta -> 0, although the two velocity parts do not. Three groups of runs:
 1. slope 0 at the centre: rate delta^(2 alpha);
 2. common slope .3 delta^(1/4) at the centre, the largest size admitted by (Q1), alpha=1/6: it enters D_12, D_21 at first order, so there is an additional term of order delta^(1/4), possibly of opposite sign (found by reviewer D);
 3. controls, which must NOT tend to 0: wrong sign of lambda_2, A instead of A^T (both only for th1+th2 != 0; for theta=(1,-1), A is symmetric and lambda_2=0, so they would change nothing), and a fixed slope at the centre.
delta stops at 1e-8: at 1e-9 the values are rounding noise for alpha=.05 and .1 (reviewer D)."""
import numpy as np, sys
from numba import njit, prange
from scipy.special import gamma, kv
from scipy.optimize import brentq
gl,gw=np.polynomial.legendre.leggauss(14); r=0.5
def nodes(e,g=gl,w=gw):
    a=e[:-1,None]; b=e[1:,None]; return ((a+b)/2+(b-a)/2*g).ravel(), ((b-a)/2*w).ravel()
P1=np.polynomial.Polynomial; base=P1([1,0,-1])**7
bump=[.5*base*P1([1,.7,-.4]), .4*base*P1([.6,-1,.9])]
C=np.array([[np.pad(bp.deriv(m).coef if m else bp.coef,(0,20))[:20] for m in (0,1,2)] for bp in bump])   # C[i,m,:] coefficients
@njit
def bmp(i,m,X,C):
    if abs(X)>=1: return 0.
    s=0.
    for c in C[i,m][::-1]: s=s*X+c
    return s
@njit
def FH(i,X,d,C,s1):         # F_i, H_i ; graphs f1=-s1 x+.3x^2-.3x^3, f2=f1+delta+.9 delta^(1/2) x+.8x^2 (plus bumps); s1 = common slope at the centre
    x=d*X; f=(-s1*x+.3*x*x*(1-x))/d; h=(-s1+.6*x-.9*x*x)/np.sqrt(d)
    if i==1: f+=1+.9*np.sqrt(d)*X+.8*x*x/d; h+=.9+1.6*x/np.sqrt(d)
    return f+np.sqrt(d)*bmp(i,0,X,C), h+bmp(i,1,X,C)
@njit(parallel=True)
def velocity(X,d,al,th,C,gl,gw,s1):
    """V_i(X) + c~ H_i(X), i=1,2"""
    sg=np.array([-1.,1.]); L=r/d; out=np.zeros((2,len(X)))
    def_edges=np.array([-1.,-.75,-.5,-.25,0.,.25,.5,.75,1.])
    ng=int(np.ceil(np.log(2*L/1e-10)/np.log(3.)))+1
    XX=np.concatenate((X,np.zeros(1))); res=np.zeros((3,len(XX)))
    for j in prange(len(XX)):
        x=XX[j]; ed=np.empty(2*ng+12); n=0
        for s in range(ng):
            g=2*L*3.**(-s)
            for y in (x-g,x+g):
                if -L<y<L: ed[n]=y; n+=1
        for y in def_edges: ed[n]=y; n+=1
        ed[n]=x; ed[n+1]=-L; ed[n+2]=L; n+=3
        e=np.sort(ed[:n]); F0,H0=FH(0,x,d,C,s1); F1,H1=FH(1,x,d,C,s1)
        for m in range(n-1):
            h=(e[m+1]-e[m])/2
            if h<1e-13*(1+abs(x)): continue
            for u in range(len(gl)):
                y=(e[m]+e[m+1])/2+h*gl[u]; w=h*gw[u]
                for k in (0,1):
                    Fk,Hk=FH(k,y,d,C,s1); w1=sg[k]*th[k]*w
                    if j==len(XX)-1: res[2,j]+=w1*(y*y+(F0-Fk)**2)**(-al)
                    else:
                        res[0,j]+=w1*((x-y)**2+(F0-Fk)**2)**(-al)*(Hk-H0); res[1,j]+=w1*((x-y)**2+(F1-Fk)**2)**(-al)*(Hk-H1)
    ct=res[2,-1]
    for j in range(len(X)):
        for i in (0,1): out[i,j]=res[i,j]+ct*FH(i,X[j],d,C,s1)[1]
    return out
def symb(al):
    nu=.5-al; p=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); q=lambda x: p(x)*2**(1-nu)/gamma(nu)*x**nu*kv(nu,x)
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); return p,q,a,brentq(lambda x:p(x)-a,1e-8,1e3)
def run(al,th,deltas,variant='ok',XM=None,slope=lambda d:0.):
    p,q,a,ks=symb(al); w=.6; xi,xw=nodes(np.linspace(ks*(1-w),ks*(1+w),33)); s=(xi-ks)/(w*ks); chi=np.exp(1-1/(1-s**2))
    psi0=np.array([(1.0+.3j)*chi*np.exp(.4j*xi),(.7-.5j)*chi*np.exp(-.3j*xi)])
    A=np.array([[th[0]*p(xi),-th[1]*q(xi)],[th[0]*q(xi),-th[1]*p(xi)+(th[0]+th[1])*a*(-1 if variant=='wrong lambda' else 1)]])
    M=A if variant=='A instead of A^T' else A.transpose(1,0,2)
    dpsi=-1j*xi*np.einsum('ikx,kx->ix',M,psi0)
    ev=lambda X,h,m: (np.exp(1j*np.outer(X,xi))@(xw*h*(1j*xi)**m)).real/np.pi
    XM=XM or 260/(w*ks); st=2.5/ks; wide=np.arange(1,XM+st,st); X,wX=nodes(np.concatenate((-wide[::-1],[-.75,-.5,-.25,0,.25,.5,.75],wide))); out=[]
    P=[ev(X,psi0[i],2) for i in (0,1)]; T=[ev(X,dpsi[i],0) for i in (0,1)]
    for d in deltas:
        x=d*X; W=[np.sqrt(d)*(.6-1.8*x)+np.array([bmp(0,2,t,C) for t in X]), np.sqrt(d)*(2.2-1.8*x)+np.array([bmp(1,2,t,C) for t in X])]
        s1=slope(d)          # common slope at the centre; (Q1) admits O(delta^(1/4))
        V=velocity(X,d,al,np.array(th),C,gl,gw,s1); R=velocity(np.array([0.,-60.,60.]),d,al,np.array(th),C,gl,gw,s1)
        V=V-R[:,:1]-(R[:,2]-R[:,1])[:,None]/120.*X      # int psi''=int X psi''=0: remove the large affine part analytically (it is ~delta^(-3/2+2 alpha) and would spoil the quadrature)
        t1=sum(np.sum(wX*W[i]*T[i]) for i in (0,1)); t2=[np.sum(wX*P[i]*V[i]) for i in (0,1)]; out.append((d,t1,t2[0],t2[1],t1+sum(t2)))
    return ks,XM,len(X),out
def show(al,th,D,**k):
    ks,XM,nX,o=run(al,th,D,**k); print(f'alpha={al:.4f} theta={th} k*={ks:.3f}  |X|<{XM:.0f}, {nX} nodes',flush=True)
    for i,(d,t1,a1,a2,s) in enumerate(o): print(f'  delta={d:.0e}  int W d_tau psi={t1:+.5f}  velocity part={a1:+.5f},{a2:+.5f}  defect={s:+.2e}'+('' if i==0 else f'  local exponent={np.log(abs(o[i-1][4]/s))/np.log(o[i-1][0]/d):+.2f}'),flush=True)
if __name__=='__main__':
    D=[1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]; TH=((1.,1.),(1.,2.),(1.,-1.))
    print('1. slope 0 at the centre')
    for al in (.05,.1,1/6):
        for th in TH: show(al,th,D)
    print('2. slope .3 delta^(1/4) at the centre')
    for th in TH: show(1/6,th,D,slope=lambda d:.3*d**.25)
    print('3. controls (alpha=1/6; delta=1e-4, 1e-6, 1e-8): must not tend to 0')
    for th in TH[:2]:
        for v in ('wrong lambda','A instead of A^T'): print(f'  theta={th} {v}: defect',[f'{x[4]:+.4f}' for x in run(1/6,th,[1e-4,1e-6,1e-8],v)[-1]],flush=True)
        print(f'  theta={th} fixed slope .02: defect',[f'{x[4]:+.5f}' for x in run(1/6,th,[1e-4,1e-6,1e-8],slope=lambda d:.02)[-1]],flush=True)
