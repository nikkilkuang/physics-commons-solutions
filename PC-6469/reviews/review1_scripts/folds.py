# (a) thin-ring family has no fold in the charge map; (b) thin rings around Kerr-AdS5 holes do have folds (extrema of M_r/J_r at fixed hole)
import sympy as sp, numpy as np
x=sp.symbols('x',positive=True)
f=9*(1+x)**3/(x*(1+3*x)*(2+3*x)); d=sp.factor(sp.together(sp.diff(sp.log(f),x)/2)); print('thin ring: d ln(M/J1)/dx =',d)
R,mu,ch=sp.symbols('R mu chi',positive=True)
M=3*sp.pi*mu*R*(1+R**2)**sp.Rational(3,2); J=sp.pi*mu*R**2*sp.sqrt((1+3*R**2)*(2+3*R**2)); J2=2*sp.pi*R*mu**2*ch*sp.sqrt(2+3*R**2)
Jac=sp.Matrix([M,J,J2]).jacobian([R,mu,ch]).det(); print('Jacobian d(M,J1,J2)/d(R,mu,chi) =',sp.factor(sp.simplify(Jac)))
# (b) static hole, flat limit: closed form
xp=sp.symbols('xp',positive=True); Om2=(1-xp**2/x**2)/(2*x-xp); N=(x-xp)*(x-2*xp)/(x*(2*x-xp)); ej=sp.sqrt(Om2)+2*N/(sp.sqrt(Om2)*x)
g=sp.numer(sp.together(sp.simplify(sp.diff(ej.subs(xp,1),x)))); r=[sp.N(z) for z in sp.Poly(sp.expand(sp.simplify(sp.diff(sp.expand(sp.simplify((ej.subs(xp,1))**2)),x).together().as_numer_denom()[0])),x).nroots() if abs(sp.im(z))<1e-12 and sp.re(z)>2]
print('flat, static hole: extremum of M_r/J_r at x/x_+ =',r,'(equilibria exist for x>2 x_+)')
# general Kerr-AdS5: scan x at fixed hole
import mpmath as mp
def fam(rp,a,b,xs):
    Xa,Xb=1-a*a,1-b*b; y0=rp*rp; m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); out=[]
    gtt=lambda X:-(1+X)/Xa+2*m/((X+b*b)*Xa**2); gtp=lambda X:-2*m*a/((X+b*b)*Xa**2); gpp=lambda X:(X+a*a)/Xa+2*m*a*a/((X+b*b)*Xa**2)
    # frame non-rotating at infinity (Gibbons-Perry-Pope): e = Dt/(Xa Xb) dt - a sin^2 dphi/Xa ..., at theta=pi/2 Dt=Xb
    def F(X,O): N=-(gtt(X)+2*O*gtp(X)+O*O*gpp(X)); D2=gtp(X)**2-gtt(X)*gpp(X); return D2,N
    h=1e-6
    for X in xs:
        # d(D2*N)/dX=0: quadratic in O
        c=[]
        for fn in (gpp,gtp,gtt):
            D2=lambda Z:gtp(Z)**2-gtt(Z)*gpp(Z); c.append((D2(X*(1+h))*fn(X*(1+h))-D2(X*(1-h))*fn(X*(1-h)))/(2*h*X))
        A,B,C=c; disc=B*B-A*C
        if disc<=0: out.append((np.nan,)*3); continue
        O=(-B+np.sqrt(disc))/A; D2_,N=F(X,O); Kp=gtp(X)+O*gpp(X); out.append((O,N,O+2*N/Kp if N>0 else np.nan))
    return np.array(out)
for rp,a,b in ((.1,0,0),(.5,0,0),(1.,0,0),(3.,0,0),(.3,.05,0),(.3,.09,.09),(.5,.2,0),(1.,.5,.3),(2.,.9,0)):
    xs=rp*rp*(1+np.logspace(-3,5,20001)); o=fam(rp,a,b,xs); e=o[:,2]; k=np.isfinite(e); ee=e[k]; X=xs[k]; dd=np.diff(ee); ix=np.where(dd[1:]*dd[:-1]<0)[0]
    y=rp*rp; O1=a*(1+y)/(y+a*a); O2=b*(1+y)/(y+b*b)
    print('r+=%.2f a=%.2f b=%.2f (Om_c=%.3f,%.3f): equilibria for x/x+ > %.4f; extrema of M_r/J_r at x/x+ = %s, Omega_r there %s'%(rp,a,b,O1,O2,X[0]/y,['%.3f'%(X[i+1]/y) for i in ix],['%.3f'%o[k][i+1,0] for i in ix]))
