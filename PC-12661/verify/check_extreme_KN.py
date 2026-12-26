"""Extreme Kerr-Newman map Psi_0=(U0,v0,chi0,psi0) (Section 8 of solution.md).
(1) symbolic: closed form of the twist potential, harmonic map equations, axis values;  (2) numeric: I(Psi_0)=m0 with m0^2=(Q^2+sqrt(Q^4+4J^2))/2,
and the bounds near axis / origin / infinity used in Section 8.   Coordinates: R=r+m0, x=cos(theta), rho=r sin(theta), z=r cos(theta)."""
import sympy as sp, numpy as np
from scipy.integrate import dblquad
r,x,a,m=sp.symbols('r x a m',positive=True); q=sp.symbols('q')            # q=charge, q^2=m^2-a^2
R=r+m; Sg=R**2+a**2*x**2; s2=1-x**2; red=lambda e: sp.together(e)
P=(R**2+a**2)**2-a**2*r**2*s2                                             # g_phiphi = s2*P/Sg, Delta=r^2
e2U=r**2*Sg/P                                                             # e^{2U}=rho^2/g_phiphi
chi=-q*x*(R**2+a**2)/Sg; psi=q*a*R*s2/Sg
Om=a*(2*m*R-q**2)/P
def zero(e):                                                              # numerator with q^2 -> m^2-a^2
    n=sp.numer(sp.together(e)); n=sp.expand(n); pol=sp.Poly(n,q); out=0
    for (k,),c in pol.terms(): out+=c*(m**2-a**2)**(k//2)*q**(k%2)
    return sp.expand(out)==0
# 2D Hodge star in (r,x): metric dr^2+r^2 dtheta^2, dtheta=-dx/sqrt(s2): for f: (*df)_r = -(1/r) f_theta.. ; use  *df = r f_r dtheta-(f_theta/r)dr
dr=lambda f: sp.diff(f,r); dx=lambda f: sp.diff(f,x)
# *df = -r f_r dx/sqrt(s2) + (sqrt(s2) f_x/r) dr ; omega = -(b^4/(2 rho)) *dOm  (sign fixed by the axis values)
b4=(s2*P/Sg)**2
om_r=-(b4/(2*r))*dx(Om)/r ; om_x= (b4/(2*r))*r*dr(Om)/s2                   # sqrt(s2) cancels against rho=r sqrt(s2)
# closed form of v: ansatz v*Sg polynomial
cs=sp.symbols('c0:30'); mon=[R**i*x**j for i in range(3) for j in range(6)]; V=sum(c*mm for c,mm in zip(cs,mon))/Sg
eqs=[]
for lhs,rhs in ((dr(V),om_r-chi*dr(psi)+psi*dr(chi)),(dx(V),om_x-chi*dx(psi)+psi*dx(chi))):
    n=sp.expand(sp.numer(sp.together(lhs-rhs)).subs(q**2,m**2-a**2)); n=sp.expand(n.subs(q,sp.sqrt(m**2-a**2)))
    eqs+=sp.Poly(n,r,x).coeffs()
sol=sp.solve(eqs,cs[:len(mon)],dict=True)
print('twist potential found:',len(sol)==1)
v=sp.factor(sp.simplify(V.subs(sol[0]).subs({c:0 for c in cs}))); print('v0 =',v)
J=a*m
print('axis values v(theta=0),v(theta=pi):',sp.simplify(v.subs(x,1)),',',sp.simplify(v.subs(x,-1)),'  (4J=',sp.simplify(v.subs(x,-1)-v.subs(x,1)),')')
# harmonic map equations. div(F)= r^-2 d_r(r^2 F_r)+ r^-2 d_x(s2 F_x) for gradient-type fields (F_r,F_x)
div=lambda Fr,Fx: dr(r**2*Fr)/r**2+dx(s2*Fx)/r**2
ip=lambda A,B: A[0]*B[0]+s2*A[1]*B[1]/r**2
rho2=r**2*s2; w=(dr(v)+chi*dr(psi)-psi*dr(chi), dx(v)+chi*dx(psi)-psi*dx(chi)); dc=(dr(chi),dx(chi)); dp=(dr(psi),dx(psi))
U_r=dr(e2U)/(2*e2U); U_x=dx(e2U)/(2*e2U); g4=e2U**2/rho2**2; g2=e2U/rho2
print('eq U  :',zero(div(U_r,U_x)-2*g4*ip(w,w)-g2*(ip(dc,dc)+ip(dp,dp))))
print('eq v  :',zero(div(g4*w[0],g4*w[1])))
print('eq chi:',zero(div(g2*dc[0],g2*dc[1])-2*g4*ip(w,dp)))
print('eq psi:',zero(div(g2*dp[0],g2*dp[1])+2*g4*ip(w,dc)))
# numerics
dens=2*sp.pi*r**2*(U_r**2+s2*U_x**2/r**2+g4*ip(w,w)+g2*(ip(dc,dc)+ip(dp,dp)))/(8*sp.pi)
dens=sp.lambdify((r,x,a,m,q),sp.together(dens),'numpy')
h2=sp.lambdify((r,x,a,m,q),sp.together(g4*ip(w,w)+g2*(ip(dc,dc)+ip(dp,dp))),'numpy'); gU2=sp.lambdify((r,x,a,m,q),sp.together(U_r**2+s2*U_x**2/r**2),'numpy')
U0=sp.lambdify((r,x,a,m),sp.log(e2U)/2,'numpy')
vp=sp.lambdify((r,x,a,m,q),(v-v.subs(x,1)+chi.subs(x,1)*psi-psi.subs(x,1)*chi)/s2**2,'numpy'); cp=sp.lambdify((r,x,a,m,q),(chi-chi.subs(x,1))/s2,'numpy'); pp=sp.lambdify((r,x,a,m,q),psi/s2,'numpy')
for (A,Mm) in ((0.,1.),(1.,1.),(.6,1.),(.3,2.),(1.5,1.6)):
    qq=np.sqrt(max(Mm**2-A**2,0)); JJ=A*Mm
    f=lambda t,X: dens(np.exp(t),X,A,Mm,qq)*np.exp(t)
    val=dblquad(f,-1,1,-16,16,epsabs=1e-9,epsrel=1e-9)[0]
    rr=np.exp(np.linspace(-14,14,400))[:,None]; X=np.linspace(-1+1e-6,1-1e-6,401)[None,:]; Xu=X[X>=0][None,:]
    H=np.sqrt(h2(rr,X,A,Mm,qq)); G=np.sqrt(gU2(rr,X,A,Mm,qq))
    print(f'a={A} m0={Mm} Q={qq:.4f} J={JJ:.3f}: I={val:.8f}  sqrt((Q^2+sqrt(Q^4+4J^2))/2)={np.sqrt((qq**2+np.sqrt(qq**4+4*JJ**2))/2):.8f} | sup (|dU0|+|h0|) r(1+r)={np.max((H+G)*rr*(1+rr)):.2f}'
          f' sup|U0-log(r/(1+r))|={np.max(np.abs(U0(rr,X,A,Mm)-np.log(rr/(1+rr)))):.2f} sup|chi-chi+|/sin^2={np.max(np.abs(cp(rr,Xu,A,Mm,qq))):.2f} sup|psi|/sin^2={np.max(np.abs(pp(rr,Xu,A,Mm,qq))):.2f} sup|v+|/sin^4={np.max(np.abs(vp(rr,Xu,A,Mm,qq))):.2f}')
