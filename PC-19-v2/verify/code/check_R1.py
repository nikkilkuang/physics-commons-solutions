"""Symbolic checks for Theorem 1 (no non-LCF branches off the SO(3)-symmetric solutions), general real m.
Usage: check_R1.py [l ...]   (default 1 2 3 4, one process per l).  Every residual is asserted to be exactly 0; exit code 1 otherwise.
Background g = dt^2+a^2 g_S2, u=b, solving u(Ric-lam g)=m Hess u.  Perturbations of angular degree l, axisymmetric representative Y=P_l(cos theta).
All metric components are kept and the background ODEs are imposed afterwards.  In the gauge used every coefficient is affine in l(l+1), so two values of l suffice."""
import sympy as sp, sys
from multiprocessing import Pool
t,th,ph,e=sp.symbols('t theta phi epsilon'); m,lam=sp.symbols('m lambda',positive=True); X=[t,th,ph]
a,b=sp.Function('a')(t),sp.Function('b')(t); f=lambda n: sp.Function(n)(t)
H0,K,chi,Psi,w1,w2=[f(n) for n in ('H0','K','chi','Psi','w1','w2')]
A,B,Ap,Bp,Q=sp.symbols('A B Ap Bp Q')
# background ODEs: b''/b=(m-1)(1-b'^2)/b^2-2a'b'/(ab)-lam, a''/a=(1-a'^2)/a^2-m a'b'/(ab)-lam, constraint -2a''/a-m b''/b=lam
bpp=b*((m-1)*(1-sp.diff(b,t)**2)/b**2-2*sp.diff(a,t)*sp.diff(b,t)/(a*b)-lam); app=a*((1-sp.diff(a,t)**2)/a**2-m*sp.diff(a,t)*sp.diff(b,t)/(a*b)-lam)
con=sp.expand((-2*app/a-m*bpp/b-lam))
def bg(x):
    for _ in range(3):
        x=x.subs({sp.diff(a,t,3):sp.diff(app,t),sp.diff(b,t,3):sp.diff(bpp,t)}).doit().subs({sp.diff(a,t,2):app,sp.diff(b,t,2):bpp}).doit()
    return x
def algebraic(x):
    """eliminate b'^2 through the constraint and return a simplified rational expression"""
    x=sp.together(bg(x).subs({sp.diff(a,t):Ap,sp.diff(b,t):Bp}).subs({a:A,b:B})); c=con.subs({sp.diff(a,t):Ap,sp.diff(b,t):Bp}).subs({a:A,b:B})
    lamsol=sp.solve(c,lam)[0]     # the constraint is linear in lambda
    return sp.factor(sp.simplify(x.subs(lam,lamsol)))
def lin(g1,v1):
    """first-order part of u(Ric-lam g)-m Hess u for g=g0+e g1, u=b+e v1"""
    g0=sp.diag(1,a**2,a**2*sp.sin(th)**2); gi0=g0.inv(); u0=b
    D=lambda F,i: sp.diff(F,X[i])
    G0=[[[sum(gi0[i,s]*(D(g0[s,j],k)+D(g0[s,k],j)-D(g0[j,k],s)) for s in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    cov=lambda j,k,s: D(g1[j,k],s)-sum(G0[r][s][j]*g1[r,k]+G0[r][s][k]*g1[j,r] for r in range(3))
    dG=[[[sp.simplify(sum(gi0[i,s]*(cov(s,j,k)+cov(s,k,j)-cov(j,k,s)) for s in range(3))/2) for k in range(3)] for j in range(3)] for i in range(3)]
    def covG(i,j,k,s): return D(dG[i][j][k],s)+sum(G0[i][s][r]*dG[r][j][k]-G0[r][s][j]*dG[i][r][k]-G0[r][s][k]*dG[i][j][r] for r in range(3))
    R0=lambda j,k: sum(D(G0[i][j][k],i)-D(G0[i][j][i],k)+sum(G0[i][i][s]*G0[s][j][k]-G0[i][k][s]*G0[s][j][i] for s in range(3)) for i in range(3))
    out=sp.zeros(3)
    for j in range(3):
        for k in range(j,3):
            dR=sum(covG(i,j,k,i)-covG(i,j,i,k) for i in range(3))
            hess1=sp.diff(v1,X[j],X[k])-sum(G0[i][j][k]*D(v1,i) for i in range(3))-sum(dG[i][j][k]*D(u0,i) for i in range(3))
            out[j,k]=out[k,j]=v1*(R0(j,k)-lam*g0[j,k])+u0*(dR-lam*g1[j,k])-m*hess1
    return out
S=lambda x: sp.simplify(sp.expand(sp.expand_trig(x)))
p=m*sp.diff(b,t)/b+2*sp.diff(a,t)/a
def run(l):
    out=[]; bad=[]
    def zero(name,x):
        x=sp.simplify(x); out.append('   %s: %s'%(name,x)); bad.extend([name] if x!=0 else [])
    Y=sp.legendre(l,sp.cos(th)); dY=sp.diff(Y,th)
    # (2.2): Lie derivative of g0 along xi = xi0 Y d_t + xi1 grad Y, from the coordinate formula
    x0,x1=f('xi0'),f('xi1'); g0=sp.diag(1,a**2,a**2*sp.sin(th)**2); xi=[x0*Y,x1*dY,0]; Lie=sp.Matrix(3,3,lambda i,j: sum(xi[k]*sp.diff(g0[i,j],X[k])+g0[k,j]*sp.diff(xi[k],X[i])+g0[i,k]*sp.diff(xi[k],X[j]) for k in range(3)))
    ga=sp.diag(0,1,sp.sin(th)**2); HY=sp.diag(0,sp.diff(Y,th,2),sp.sin(th)*sp.cos(th)*dY); F=2*a*sp.diff(a,t)*x0*Y*ga+2*a**2*x1*HY; F[0,0]=2*sp.diff(x0,t)*Y; F[0,1]=F[1,0]=(x0+a**2*sp.diff(x1,t))*dY; zero('(2.2), sum of squares of the nine components of the difference',sum(sp.simplify(z)**2 for z in Lie-F))
    if l==1: zero('l=1: Hess Y + Y gamma, sum of squares',sum(sp.simplify(z)**2 for z in HY+Y*ga))
    # polar sector with g_{tA}=0 and no trace-free angular part: h=H0 Y dt^2 + a^2 K Y g_S2, du=b chi Y
    L=lin(sp.diag(H0*Y,a**2*K*Y,a**2*sp.sin(th)**2*K*Y),b*chi*Y)
    L_pol=L
    if l>1:
        tf=sp.simplify((L[1,1]-L[2,2]/sp.sin(th)**2)/(sp.diff(Y,th,2)-sp.cos(th)/sp.sin(th)*dY)); zero('trace-free angular equation + b/2 (H0+2 m chi)',tf+b*(H0+2*m*chi)/2)
    sub={H0:-2*m*chi,K:-2*m*chi-2*Psi}
    tA=sp.simplify(L[0,1].subs(sub).doit()/dY); zero("(t,theta) equation / b - [Psi'-m(m+1) chi b'/b]",algebraic(sp.simplify(sp.expand(tA/b)-(sp.diff(Psi,t)-m*(m+1)*chi*sp.diff(b,t)/b))))
    dPsi=m*(m+1)*chi*sp.diff(b,t)/b
    tt=(L[0,0].subs(sub).doit()/Y).subs(sp.diff(Psi,t,2),sp.diff(dPsi,t)).doit().subs(sp.diff(Psi,t),dPsi).doit(); tt=sp.expand(sp.simplify(tt)); c2=sp.simplify(tt.coeff(sp.diff(chi,t,2)))
    zero("(t,t) equation: coefficient of chi'' - m b",c2-m*b); ode=sp.expand(tt/c2)
    p_=sp.simplify(ode.coeff(sp.diff(chi,t))); q_=sp.simplify(ode.coeff(chi)); zero("(t,t) equation: remainder without chi'', chi', chi",ode-sp.diff(chi,t,2)-p_*sp.diff(chi,t)-q_*chi)
    zero("coefficient of chi' - p",algebraic(p_-p)); Kt=(1-sp.diff(a,t)**2)/a**2; ab=sp.diff(a,t)*sp.diff(b,t)/(a*b); zero("coefficient of chi - explicit r",algebraic(q_-(-l*(l+1)/a**2-4*(m+1)/m*Kt+8*(m+1)*ab-2*(m+1)*sp.diff(b,t)**2/b**2+(4*m+2)*lam/m))); y=a**2/b**(m+1); Lyy=-(sp.diff(y,t,2)+p_*sp.diff(y,t)+q_*y)/y
    zero('L_l y/y - Q_l, y=a^2/b^(m+1)',algebraic(Lyy-((l*(l+1)-6)/a**2+(6+2/m)*(1-sp.diff(a,t)**2)/a**2-lam*(m+1)/m)))
    # chi=0, Psi=const: the angular trace forces Psi=0 for l>=2
    z=sp.simplify(sp.expand(L[1,1].subs({H0:0,K:-2*Psi,chi:0}).doit()).subs({sp.diff(Psi,t,2):0,sp.diff(Psi,t):0})); z=algebraic(sp.simplify(z/Y)) if l>1 else z
    zero('chi=0, Psi const: angular equation / Y + (l-1)(l+2) b Psi',algebraic(z)+(l-1)*(l+2)*B*Psi)
    # axial sector, S=sin(theta) Y' dphi, gauge w2=0
    V=sp.sin(th)*dY; g1=sp.zeros(3); g1[0,2]=g1[2,0]=w1*V; L=lin(g1,0)
    zero('axial, w2=0: (t,S) equation - (l-1)(l+2) b w1/(2a^2)',algebraic(sp.simplify(L[0,2]/(b*w1*V)))-sp.Rational((l-1)*(l+2),2)/A**2)
    if l==1:
        # angular trace equation in the gauge H1=0, H0=-2m chi, after (2.3): no Psi, first order in chi, solved by b'/b^(m+1)
        z=sp.simplify((L_pol[1,1]+L_pol[2,2]/sp.sin(th)**2)/(2*Y)).subs(sub).doit().subs(sp.diff(Psi,t,2),sp.diff(dPsi,t)).doit().subs(sp.diff(Psi,t),dPsi).doit(); z=sp.expand(sp.simplify(z)); z=sp.expand(z.subs(sp.diff(chi,t,2),-p_*sp.diff(chi,t)-q_*chi).doit()); d1=z.coeff(sp.diff(chi,t)); d0=sp.expand(sp.simplify(z-d1*sp.diff(chi,t)))
        zero("l=1: angular trace: coefficient of chi' - m(m+1) a^2 b'",algebraic(d1)-m*(m+1)*A**2*Bp); zero('l=1: angular trace: coefficient of Psi',algebraic(sp.simplify(d0.coeff(Psi)))); y1=sp.diff(b,t)/b**(m+1); zero("l=1: angular trace: remainder without chi, chi', Psi",sp.simplify(d0-d0.coeff(chi)*chi-d0.coeff(Psi)*Psi)); zero("l=1: b'/b^(m+1) solves the angular trace equation",algebraic(sp.simplify((d1*sp.diff(y1,t)+sp.simplify(d0.coeff(chi))*y1)/y1*sp.diff(b,t))))
        y1=sp.diff(b,t)/b**(m+1); zero("l=1: chi=b'/b^(m+1) solves the mode equation",algebraic((sp.diff(y1,t,2)+p_*sp.diff(y1,t)+q_*y1)/y1*sp.diff(b,t)))
    return l,out,bad
if __name__=='__main__':
    ls=[int(q) for q in sys.argv[1:]] or [1,2,3,4]; fail=0
    with Pool(min(4,len(ls))) as P:
        for l,out,bad in P.imap(run,ls): print('l =',l); print('\n'.join(out),flush=True); fail+=len(bad)
    print('ALL ZERO' if not fail else '%d NONZERO RESIDUALS'%fail); sys.exit(bool(fail))
