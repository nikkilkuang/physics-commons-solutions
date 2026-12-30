"""Frequency-side test of Props. 5.2, 6.4, 10.3, 12.1 for one angular level (numerical support only).
The transformed Teukolsky equation of evolve.py (textbook form, independent of solution.md) at frequency w has coefficients that are
polynomials in X; it is solved on [0,1] by the ultraspherical spectral method (sparse, no boundary conditions: the solution that is smooth
at both ends is selected automatically).  The source f(X) is smooth and does NOT vanish at H+ or scri+.  h = distance to the threshold.
Printed: sup over an end region of  |psi|/size, q|dz psi|/size, |h d_h psi|/size  with size = q^eps (critical end, after subtraction of the
constant if sigma = +1) or 1 (non-critical end).  Claim: all columns stay bounded up to powers of log(1/h).
Last columns: psi(H+) and |d psi/d w| at H+.  h d_h: difference quotient of order 4 with step h/20.
Error control: everything is computed a second time with 1.4 times the resolution and with other rounding (equation times 1/3).  A value that differs by more
than 5 percent is marked with * (round-off: for s = -1, m != 0 the solution grows like h^(-3/2) at H+, so that O(1) quantities far from H+ lose their digits first).
usage: test_conormal.py case,  case in sp1H sm1H sp1I sm1I sp2H sm2H sp0 sm0"""
import sys, numpy as np, sympy as sp, scipy.sparse as ss, scipy.sparse.linalg as sla
from numpy.polynomial import chebyshev as Ch
from evolve import coefficients, cosmatrix
case=sys.argv[1]; s=1 if case[1]=='p' else -1; m=int(case[2]); ws=0.5*m if case.endswith('H') else 0.0
_,sy=coefficients(s,m); Xs=sp.symbols('X',positive=True); t_=sp.symbols('t')
pol=[[complex(c) for c in sp.Poly(sp.expand(F.subs(Xs,(1+t_)/2)),t_).all_coeffs()[::-1]] for F in sy]   # in t = 2X-1
def level(w):
    L,C=cosmatrix(s,m,14); S2=np.eye(14)-C@C; return np.linalg.eigvalsh(np.diag(L*(L+1.)-s*(s+1))+w*w*S2+2*s*w*C)[0]
def Mt(lam,n):
    k=np.arange(n)
    if lam==0: lo=np.full(n,.5); lo[0]=1.0; up=np.full(n,.5)
    else: lo=(k+1)/(2.*(k+lam)); up=(k+2*lam-1)/(2.*(k+lam))
    return ss.diags([lo[:-1],up[1:]],[-1,1],format='csr')
def polyM(p,M):
    n=M.shape[0]; R=ss.csr_matrix((n,n),dtype=complex)
    for c in p[::-1]: R=R@M+c*ss.identity(n,format='csr')
    return R
def operator(w,n0,c):                                                         # c: factor of the whole equation
    n=n0+12; k=np.arange(n); tt,tX,XX,t1,X1,one=[[a*c for a in p] for p in pol]; lam=c*level(w)
    add=lambda *a: [sum(q[1]*(q[0][i] if i<len(q[0]) else 0) for q in a) for i in range(max(len(q[0]) for q in a))]
    p1=add((X1,1),(tX,-1j*w)); p0=add((one,1),(t1,-1j*w),(tt,-w*w),([1.0],-lam))
    D1=ss.diags([k[1:].astype(float)],[1],format='csr'); D2=ss.diags([2.*k[2:]],[2],format='csr')
    d0=np.full(n,.5); d0[0]=1; S0=ss.diags([d0,np.full(n-2,-.5)],[0,2],format='csr')
    S1=ss.diags([1./(k+1),-1./(k[:-2]+3.)],[0,2],format='csr')
    A=4*polyM(XX,Mt(2,n))@D2+S1@(2*polyM(p1,Mt(1,n))@D1+S0@polyM(p0,Mt(0,n)))
    return A.tocsr()[:n0,:n0].tocsc(),(S1@S0).tocsr()[:n0,:n0],p0
fX=lambda X,w: np.exp(X)*(1+0.3*w)+0.5*np.cos(3*X)
def solve(w,n0,c=1.):
    A,S,p0=operator(w,n0,c); g=np.zeros(n0,complex); t=np.cos(np.pi*(np.arange(40)+.5)/40); g[:40]=Ch.chebfit(t,fX((1+t)/2,w).astype(complex),39)
    a=sla.spsolve(A,S@(c*g)); return a,[x/c for x in p0]
xs=np.concatenate([[0.0],np.logspace(-12,np.log10(0.5),160)])
def ev(a,end):
    t=2*xs-1 if end=='H' else 1-2*xs; return Ch.chebval(t,a),2*Ch.chebval(t,Ch.chebder(a))
print('case %s: s=%+d m=%d threshold w=%.1f, lowest level'%(case,s,m,ws))
print('%9s %6s | %-35s | %-35s | %s'%('h','n','H+:  |psi|    q|dz psi|   |h dh psi|','scri+: |psi|  q|dz psi|   |h dh psi|','psi(H+), |d_w psi|(H+)'))
hs=[1e-1,1e-2,1e-3,1e-4,1e-5,1e-6]; e=.05; dq=lambda v: (8*(v[1]-v[2])-(v[3]-v[4]))/(12*e)
def columns(sol,W,end):
    """psi, q dz psi, h d_h psi on xs, divided by size, restricted to the end region"""
    crit=m==0 or end==case[-1]; sig=s if end=='H' else -s; w=W[0]; kap=min(1,abs(2*w-m) if end=='H' else abs(w)); z=xs/(1-xs); q=kap+z
    V=[ev(a,end) for a,_ in sol]
    if crit and sig==1:
        for i in range(5):
            g=np.polyval(sol[i][1][::-1],-1. if end=='H' else 1.); V[i]=(V[i][0]-fX(0. if end=='H' else 1.,W[i])/g,V[i][1])
    size=q**((.5 if sig==1 else -1.5) if crit else 0.)
    if case=='sm0' and end=='H': size=q**0
    near=z<=0.1 if (crit and sig==1) else z<=1
    return [(V[0][0]/size)[near],(V[0][1]*q/size)[near],(dq([v[0] for v in V])/size)[near]]
for sign in (1,-1):
  for h in hs:
    n0=int(200+30*h**-0.5); W=[ws+sign*h*(1+j*e) for j in (0,1,-1,2,-2)]; so1=[solve(w,n0) for w in W]; so2=[solve(w,int(1.4*n0),1/3) for w in W]; out=[]
    for end in 'HI':
        for f,g in zip(columns(so1,W,end),columns(so2,W,end)): v=abs(f).max(); out.append('%10.3e%s'%(v,' ' if abs(f-g).max()<.05*v else '*'))
    pH,pK=[np.array([Ch.chebval(-1.,a) for a,_ in so]) for so in (so1,so2)]; dw,dv=dq(pH)/h,dq(pK)/h
    print('%+9.0e %6d | %s %s %s | %s %s %s | %+.6e%+.6ei%s  %.3e%s'%(sign*h,n0,*out,pH[0].real,pH[0].imag,' ' if abs(pH[0]-pK[0])<.05*abs(pH[0]) else '*',abs(dw),' ' if abs(dw-dv)<.05*abs(dw) else '*'),flush=True)
