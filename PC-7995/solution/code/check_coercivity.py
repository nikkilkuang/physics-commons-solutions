"""Worst case, over all perturbations, of (gravitational part)/(kinetic part) of the second variation of the energy-Casimir functional.

Second variation (arXiv:2305.02098 (5.3), and quadratic part of (6.4)+(6.6c)), for delta f at fixed (r,w,L), dz=4 pi^2 e^{lam0} dr dw dL:
   (1/2) int int (delta f)^2/|phi'| dz - (1/2) int_0^infty e^{mu0-lam0}(2 r mu0'+1) (delta lam)^2 dr ,   delta lam = e^{2 lam0} delta m/r .
For given y=delta m, y' = 4 pi^2 int int <v> delta f dw dL, the first term is smallest for delta f = |phi'| <v> beta(r); this gives
   P[y] = (1/2) int p y'^2 dr ,  p = e^{lam0}/V ,  V(r) = 4 pi^2 int int <v>^2 |phi'| dw dL ,
   Q[y] = (1/2) int W y^2 dr ,  W = e^{mu0+3 lam0}(2 r mu0'+1)/r^2  (tail r>Rmax included: int_{Rmax}^infty W dr = 1/(Rmax-2 m_total)).
sup Q/P = nu solves the Sturm-Liouville problem  nu (p y')' = -W y,  y(Rmin)=0,  nu p y'(Rmax) = y(Rmax)/(Rmax-2 m_total)   (shooting in nu).
Second column: perturbations that do not change M_ADM, y(Rmax)=0, with free y(Rmin) (the mass inside may change: M' /= M, or matter was lost).  Then the
quadratic form has in addition the positive boundary term (1/2)[e^{mu0+3 lam0}/r](r_b) y^2 (integration by parts in (6.4)), the interval [r_b,Rmin] contributes
to Q, and y is constant there:  Q-term minus boundary term = -(1/2) y(Rmin)^2 [e^{mu0+3 lam0}/r](Rmin).  This is the case that Theorem B needs, because
Delta_infty^2 is a separate term there.   For general Phi=a_+^k, l:  int int <v>^2 k a^{k-1}(L-L0)^l dw dL = 2 c_l r^{2l+2} int v^3 k (1-e^{-y}v)^{k-1}(v^2-nu0^2)^{l+1/2} dv
over nu0=sqrt(1+L0/r^2)<v<e^y (Gauss-Jacobi quadrature).   For k=l=1 it is elementary: with B=e^{2y0}, h=r^2(B-1)-L0:  int int = 8 B h^{5/2}/(15 r) - 16 h^{7/2}/(105 r^3)."""
import numpy as np
from scipy.integrate import solve_ivp, quad, dblquad
from scipy.optimize import brentq
from scipy.special import roots_jacobi
from grs_shell import Shell
_rule={}
def Iv(S,r,yd):                                                       # int int <v>^2 k a^{k-1} (L-L0)^l dw dL at radius r
    if S.k==1 and S.l==1:
        B=np.exp(2*yd); h=max(r*r*(B-1)-S.L0,0.0); return 8*B*h**2.5/(15*r)-16*h**3.5/(105*r**3)
    return Iquad(S,r,yd)
def Iquad(S,r,yd):
    k,l=S.k,S.l; n0=np.sqrt(1+S.L0/r**2); d=np.exp(yd)-n0
    if d<=0: return 0.0
    if (k,l) not in _rule: _rule[k,l]=roots_jacobi(40,k-1,l+0.5)
    x,w=_rule[k,l]; t=0.5*(1+x); v=n0+d*t
    g=k*v**3*(d*(v+n0))**(l+0.5)*(np.exp(-yd)*d)**(k-1)*d
    return 2*S.cl*r**(2*l+2)*np.sum(w*g)*0.5**(l+0.5+k-1+1)

def coeffs(S,r):
    m,yd=S.sol.sol(r); x=1-2*m/r; V=4*np.pi**2*S.delta/S.Ed*Iv(S,r,yd)
    _,H=S.GH(r,yd); mup=(m/r**2+4*np.pi*r*S.delta*H)/x; mu=np.log(S.Ed)-yd
    return V*np.sqrt(x), np.exp(mu)*x**-1.5*(2*r*mup+1)/r**2          # 1/p , W
def mismatch(S,nu):
    def rhs(r,Y):
        ip,W=coeffs(S,r); return [ip*Y[1],-W*Y[0]/nu]
    s=solve_ivp(rhs,(S.Rmin,S.Rmax),[0.0,1.0],method='DOP853',rtol=1e-10,atol=1e-16)
    return nu*s.y[1,-1]-s.y[0,-1]/(S.Rmax-2*S.mt)
def mismatch0(S,nu):                                                  # y(Rmax)=0;  natural condition at Rmin: nu p y'(Rmin) = beta1 y(Rmin), beta1=[e^{mu0+3lam0}/r](Rmin)
    r=S.Rmin*(1+1e-9); m,yd=S.sol.sol(r); b1=np.exp(np.log(S.Ed)-yd)*(1-2*m/r)**-1.5/r
    def rhs(r,Y):
        ip,W=coeffs(S,r); return [ip*Y[1],-W*Y[0]/nu]
    s=solve_ivp(rhs,(S.Rmin,S.Rmax),[1.0,b1/nu],method='DOP853',rtol=1e-10,atol=1e-16); return s.y[0,-1]
def sup_ratio0(delta,k=1.0):
    S=Shell(delta,k=k); nu=1e4*delta; assert mismatch0(S,nu)>0
    while mismatch0(S,nu/1.3)>0: nu/=1.3
    return brentq(lambda n:mismatch0(S,n),nu/1.3,nu,rtol=1e-9)
def sup_ratio(delta,k=1.0):
    S=Shell(delta,k=k); nu=1e4*delta                                       # start far above the largest eigenvalue, where mismatch>0
    assert mismatch(S,nu)>0
    while mismatch(S,nu/1.3)>0: nu/=1.3                                # first sign change from above = largest eigenvalue
    return brentq(lambda n:mismatch(S,n),nu/1.3,nu,rtol=1e-9),S
def row(a):
    k,d,M_=a
    if d is None: d=float(np.exp(brentq(lambda x:Shell(np.exp(x),k=k).Mshell-M_,np.log(1e-5),np.log(0.5),rtol=1e-6)))
    nu,S=sup_ratio(d,k); return f"{d:9.2e}  {S.Mshell:.4e}     {nu:.5f}                        {nu/d:.1f}      {sup_ratio0(d,k):.5f}"
def crit(k):
    dc=brentq(lambda d:sup_ratio(d,k)[0]-1,*((1e-3,1e-2) if k==1 else (0.1,0.5)),rtol=1e-5); return f"the ratio of the first kind reaches 1 at delta = {dc:.3e}, M^delta = {Shell(dc,k=k).Mshell:.4f}"
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    S=Shell(1e-3); r=12.0; m,yd=S.sol.sol(r); B=np.exp(2*yd); h=r*r*(B-1)-S.L0   # independent quadrature of V at one radius
    num=dblquad(lambda w,L:(1+w*w+L/r**2)*(L-S.L0),S.L0,S.L0+h,lambda L:-np.sqrt(max(B-1-L/r**2,0)),lambda L:np.sqrt(max(B-1-L/r**2,0)),epsabs=1e-10)[0]
    print(f"V: closed form / quadrature - 1 = {(8*B*h**2.5/(15*r)-16*h**3.5/(105*r**3))/num-1:.1e}")
    print(f"   quadrature rule used for k=2, applied to k=1: ratio to the closed form - 1 = {Iquad(S,r,yd)/Iv(S,r,yd)-1:.1e}")
    head="   delta     M^delta    sup(grav/kin), M'=M, M_ADM free   /delta     sup(grav/kin), M_ADM fixed, M' free"
    A=[(1.0,d,None) for d in (1e-5,1e-4,1e-3,3e-3,1e-2)]; A2=[(2.0,None,M_) for M_ in (3.4e-4,3.3e-3,2.9e-2)]
    with ProcessPoolExecutor(4) as ex:
        R=ex.map(row,A+A2); C=ex.map(crit,(1.0,2.0)); R=list(R); C=list(C)
    print("Phi=a_+"); print(head); print("\n".join(R[:len(A)])); print(C[0])
    print("Phi=a_+^2 (in C^1(R), as GRS Theorem 7.1 assumes)"); print(head); print("\n".join(R[len(A):])); print(C[1])
