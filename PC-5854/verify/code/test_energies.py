"""Direct numerical evaluation of the energies E^{J+1}[r^2 alpha], E^{J+1}[r alphabar] of Section 4.1 of arXiv:2512.08917 (as listed in
target.md) on time-domain solutions (evolve.py), from their definitions: frame (2.10)-(2.13), spin connection, tensorial derivatives,
weights and volume dr dOmega.  Nothing of Section 9 of solution.md is used.  The slices are those of evolve.py (also hyperboloidal).
usage: test_energies.py s m N Nl data Tmax Jmax        (s=+1: r^2 alpha ; s=-1: r alphabar)
(the column E^3 has a round-off error that grows with N and tau: for s = -1, m = 1, N = 128 about 8 percent at tau = 256, and it dominates at tau = 512)
Printed: E^1 .. E^{Jmax+1}, local rates, and the same divided by the majorant of Lemma 9.1 for J = 0."""
import sys,time
from evolve import *
from scipy.special import eval_jacobi
s,m,N,Nl=[int(v) for v in sys.argv[1:5]]; kind=sys.argv[5]; T=float(sys.argv[6]); Jmax=int(sys.argv[7])
P=build(s,m,N,Nl); X=P['X']; D=P['D']; n=P['n']; ell=P['ell']; Lop=P['L']
nth=Nl+6+2*Jmax; cx,wth=np.polynomial.legendre.leggauss(nth); th=np.arccos(cx); sn=np.sin(th); cs=cx
dp=np.zeros((nth,nth))                                               # polynomial differentiation in cos(theta)
bw=np.array([1/np.prod(cx[j]-np.delete(cx,j)) for j in range(nth)])
for i in range(nth):
    for j in range(nth):
        if i!=j: dp[i,j]=bw[j]/bw[i]/(cx[i]-cx[j])
    dp[i,i]=-dp[i].sum()
def dth(F,w):
    a,b=abs(m+w),abs(m-w); g=np.sin(th/2)**a*np.cos(th/2)**b; lg=a/2/np.tan(th/2)-b/2*np.tan(th/2)
    return lg*F+g*(-sn)*((F/g)@dp.T)
Y=[]
for l in ell:
    a,b=abs(m+s),abs(m-s); y=np.sin(th/2)**a*np.cos(th/2)**b*eval_jacobi(int(l-max(abs(m),1)),a,b,cx); Y.append(y/np.sqrt((wth*y*y).sum()))
Y=np.array(Y)
rho=(1-X)[:,None]; c=cs[None,:]; sth=sn[None,:]; q=1+rho**2*c**2     # rho = 1/r, 1/Sigma = rho^2/q
Xg=X[:,None]
om2=rho*(1-rho**2*c**2+2*rho**2)/q**2*c/sth
om1=-((2*sth**2-1)*rho**2+(-4*sth**4+7*sth**2-3)*rho**4+(2*sth**6-7*sth**4+8*sth**2-3)*rho**6+(-sth**8+4*sth**6-6*sth**4-sth**2*c**6+4*sth**2-1)*rho**8)/(q**4*sth)
kinv=rho/(1-1j*rho*c); kbinv=np.conj(kinv)                          # 1/kappa, 1/kappabar, kappa = r - i cos
class Ten(dict): pass                                               # {index tuple of +-1 : [F, dF/dtau, ...]}
def mapjet(T_,op):
    R=Ten()
    for idx,j in T_.items(): R[idx]=[op(idx,j,i) for i in range(len(j)-1)]
    return R
def n3(T_): return mapjet(T_,lambda idx,j,i: (6-4*Xg)*j[i+1]-rho**2*(D@j[i])+1j*sum(idx)*2*c*rho**2/q*j[i])
def n4(T_): return mapjet(T_,lambda idx,j,i: rho**2/q*(4*(1+Xg)*j[i+1]+Xg**2*(D@j[i])+2j*m*j[i]))
def nab(T_):
    R=Ten()
    for idx,j in T_.items():
        w=sum(idx)
        R[(1,)+idx]=[kbinv*(dth(j[i],w)-m/sth*j[i]+1j*sth*j[i+1])+1j*w*(om1+1j*om2)*j[i] for i in range(len(j)-1)]
        R[(-1,)+idx]=[kinv*(dth(j[i],w)+m/sth*j[i]-1j*sth*j[i+1])+1j*w*(om1-1j*om2)*j[i] for i in range(len(j)-1)]
    return R
def mul(f,T_):
    R=Ten()
    for idx,j in T_.items(): R[idx]=[f*a for a in j]
    return R
def sq(T_): return sum(np.abs(j[0])**2 for j in T_.values())/2.0**len(next(iter(T_)))
def Tbar(T_):
    """r Tbar(r^-1 .) = Sigma/2 (n4 - e4(r)/r + trchi/2 + (eps.chi)/2 * + omegahat); * acts on the last slot; written with regular coefficients"""
    a=n4(T_); R=Ten()
    for idx,j in T_.items():
        # Sigma/2*( trchi/2 - e4(r)/r ) = -Delta cos^2/(2 r Sigma) ; Sigma/2*(eps.chi)/2 = Delta cos/(2 Sigma) ; Sigma/2*omegahat = x (r+cos^2)/Sigma
        z0=-Xg**2*c**2*rho/(2*q)+1j*(-idx[-1])*Xg**2*c/(2*q)+Xg*(1+rho*c**2)/q
        # n4 carries rho^2/q = 1/Sigma: multiply back exactly
        R[idx]=[0.5*(4*(1+Xg)*j[i+1]+Xg**2*(D@j[i])+2j*m*j[i])+z0*j[i] for i in range(len(j)-1)]
    return R
# quadrature on [0,1] in X for integrand/rho^2 (dr = dX/rho^2), nodes without X=1
bary=np.array([(0.5 if k in(0,N) else 1.0)*(-1)**k for k in range(n)])*(X-1.0); bary=bary[:-1]; gx,gw=np.polynomial.legendre.leggauss(2*N); gx=(gx+1)/2; gw=gw/2
B=bary[None,:]/(gx[:,None]-X[None,:-1]); B/=B.sum(axis=1,keepdims=True); WX=gw@B
def integrate(e): return WX@((e[:-1]/rho[:-1]**2)@wth)
def E1(sig):
    r2w=1.0
    n3s=n3(sig); n4s=n4(sig); ns=nab(sig)
    r2=rho**2; x2=Xg**2                                              # (r-1)^2/r^2 = X^2, Delta/r^2 = X^2
    if s==1:
        e=sq(nab(ns))+sq(nab(n4s))+sq(n4(n4s))
        rn=lambda T_: mul(1/np.maximum(rho,1e-300),T_)
        e=e+[0,0][0]
        a=sq(n4(n3s)); b=sq(nab(n3s)); 
        e=e+np.where(rho>0,(a+b)/np.maximum(r2,1e-300),0)+x2*sq(n3(n3s))+sq(n3s)
        e=e+sq(n4s)+sq(ns)+r2*sq(sig)
    else:
        tb=Tbar(sig)
        e=x2*(sq(nab(ns))+x2*sq(n3(ns))+x2**2*r2*sq(n3(n3s)))
        e=e+sq(n4(tb))+x2*r2*sq(n3(tb))+sq(nab(tb))+r2*sq(tb)
        e=e+x2**2*r2*sq(n3s)+x2*(sq(ns)+r2*sq(sig))
    return integrate(e)
def jets(U,k):
    out=[]
    for _ in range(k+1): out.append(U.reshape(2,n,Nl)[0]@Y); U=Lop@U
    return out
def tensorU(U,k):
    j=jets(U,k)
    if s==1: return Ten({(1,):[-np.sqrt(2)*rho/q*a for a in j]})     # (r^2 alpha)(e1+i e2)
    return Ten({(-1,):[np.sqrt(2)*(1+1j*rho*c)/(1-1j*rho*c)*a for a in j]})   # (r alphabar)(e1-i e2)
def energies(U):
    res=[]; tot=0.0
    base=tensorU(U,Jmax+2); lev=[]
    for J in range(Jmax+1):
        for J1 in range(J+1):
            for J2 in range(J-J1+1):
                J3=J-J1-J2; S=base
                for _ in range(J3): S=nab(S)
                for _ in range(J2): S=n4(S)
                for _ in range(J1): S=mul(Xg,n3(S))
                tot+=E1(S)
        res.append(tot)
    return res
def majorant(U):
    psi,pt=U.reshape(2,n,Nl); ptt=(Lop@U).reshape(2,n,Nl)[1]; lam=np.sqrt(ell*(ell+1.)); XD=(X*(1-X))[:,None]; L2=lambda a:(np.abs(a)**2).sum(axis=-1)
    f1=[psi,pt,XD*(D@psi),lam*psi]; f2=[ptt,XD*(D@pt),lam*pt,XD*(D@(XD*(D@psi))),lam*(XD*(D@psi)),lam*lam*psi]
    A2=sum(L2(a) for a in f1+f2); dA=sum(L2(D@a) for a in f1); kp=pt+.5j*m*psi
    KH=sum(L2(b) for b in (kp,ptt+.5j*m*pt,XD*(D@kp),lam*kp)); KI=sum(L2(b) for b in (pt,ptt,XD*(D@pt),lam*pt)); z=np.minimum(X,1-X); left=X<=.5
    e=np.where(left,A2+dA,z**2*A2+KI) if s==1 else np.where(left,z**2*A2+KH,A2+dA); return (P['w']*e).sum()
kmax=int(round(np.log2(T))); U0=data(P,kind); prev=None; E=powers(Lop,1.0,0)[0]
print('s=%+d m=%d N=%d Nl=%d data=%s'%(s,m,N,Nl,kind)); print('    tau '+''.join('          E^%d (rate)   '%(j+1) for j in range(Jmax+1))+'  E^1/majorant')
for k in range(1,kmax+1):
    E=E@E; U=E@U0; tau=2.0**k                                         # exact propagator exp(L 2^k) by repeated squaring
    e=energies(U); mj=majorant(U); r=[np.log(a/b)/np.log(2) for a,b in zip(e,prev)] if prev else [np.nan]*len(e); prev=e
    print('%7.0f '%tau+''.join('   %11.4e (%+5.2f)'%(a,b) for a,b in zip(e,r))+'   %.3e'%(e[0]/mj),flush=True)
