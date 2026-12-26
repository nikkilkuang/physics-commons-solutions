"""Section 7.6: solutions of the full nonlinear equations for J1 != J2 (solver: pde5d.py).  Usage: python3 20_full_pde.py mp | ode | pert xm Ny Nz | table xm o1 o2 Ny Nz O_1 O_2 ...
 mp    : Q=0, one spin: comparison with the exact Myers-Perry solution
 ode   : J1=J2, strong rotation: comparison with an independent solution of the ordinary differential equations (h),(b),(U) of Section 1
 pert  : small spins, directions (1,0),(1,1),(1,1/2): coefficients of the second-order change of M,Q,area and of mu_i/J_i at fixed (T,Phi) divided by the values
         predicted from (7.3)-(7.6); mu_i/J_i contains the third-order amplitude, i.e. the coefficient of g_*
 table : strong rotation in the direction (o1,o2)
 nearmp O1 O2 Ny Nz : two spins, first Q=0 (comparison with Myers-Perry), then small charges at the same Omega_i/kappa (Section 7.7)"""
import sys,time,numpy as np
from pde5d import Prob
from fractions import Fraction
t0=time.time()
def run(xm,O1,O2,Ny,Nz,u=None):
    p=Prob(xm,O1,O2,Ny,Nz); p.solve(u); d=p.phys(); R,xi2=p.res(p.jets(p.u),True); d['res'],d['xi2']=np.abs(R).max(),np.abs(xi2).max(); assert d['res']<1e-8 and d['xi2']<1e-5,'no solution of the Einstein-Maxwell equations: residual %.1e, xi^2 %.1e'%(d['res'],d['xi2']); return p,d
def mp_():
    print('Q=0, one spin, T=1/(2pi): numerical minus exact Myers-Perry values (mh=mu, J1h=Omega mu^2, Ah=mu sqrt(x_h), mu=1/(1+Omega^2))')
    for N in ((12,6),(16,8),(20,10)):
        u=None
        for O in (.2,.4,.5,.6):
            p,d=run(0.,O,0.,*N,u); u=p.u; m=1/(1+O*O); print('  N=%s Omega=%.1f: mh %+.1e  J1h %+.1e  Ah %+.1e  xi^2 %.0e'%(N,O,d['mh']-m,d['J1']-O*m*m,d['Ah']-m*m,d['xi2']),flush=True)
def cheb(N):
    k=np.arange(N); t=np.cos(np.pi*(k+.5)/N); y=(1+t)/2; w=(-1.)**k*np.sin(np.pi*(k+.5)/N); D=np.array([[0. if i==j else w[j]/w[i]/(y[i]-y[j]) for j in range(N)] for i in range(N)]); D-=np.diag(D.sum(1)); return y,w,D
def equal_spins(xp,q,J,N=60):
    """equal spins from the ODEs (h),(b),(U),(P): collocation in y=1-x_+/x for h=u/x, b=v/x, V=x^4 y W, P=x^2 y e^p/4; returns mh, mu, area"""
    y,wt,D=cheb(N); x=xp/(1-y); d=lambda f,f1: (D@f1)*(1-y)**2/xp; Z=np.concatenate([0*y,-q+0*y,(1-q*q/xp/x)/16]).astype(complex)
    def res(Z):
        u,v,W=Z[:N],Z[N:2*N],Z[2*N:]; h,b,V=u/x,v/x,x**4*y*W; dd=lambda f: (D@f)*(1-y)**2/xp
        hp,bp=dd(h),dd(b); e=np.exp(h); B=x*e/4; g=(3+x*hp)/2; c=J+1.5*q*b; w=-(x*x/16)*(2*e-e*e/2)+c*c/(2*B)+3*q*q/32+6*B*b*b; Sh=x*x/8*(e*e-e)-c*c/B+12*B*b*b; SP=2*w+Sh; Rb=q/8*c+B*B*b
        r1=V*dd(hp)+(V/x-x*SP/3+4*x*V*bp**2/B)*hp-Sh+12*V*bp**2/B; r2=V*dd(bp)+(-x*SP/3+4*x*V*bp**2/B-V*hp)*bp-Rb
        U=y*W*g*g; dU=xp/x**2*W*g*g+y*dd(W)*g*g+y*W*g*(hp+x*dd(hp)); r3=x*x*dU+2*x*U-x*x*U/g*(hp+1.5/x-6*x*bp**2/B)+g/x*w      # U=V g^2/x^2 = x^2 (y W g^2); product rule keeps the zero at y=0
        return np.concatenate([r1/x,r2/x**2,r3/x]),(h,hp,b,bp,V,B,SP)
    Z[N:2*N]*=J/(xp+q*q/xp)
    for it in range(30):
        R=res(Z)[0].real; Jm=np.array([res(Z+1e-30j*np.eye(3*N)[k])[0].imag/1e-30 for k in range(3*N)]).T; dZ=np.linalg.solve(Jm,-R); Z=Z+dZ
        if np.abs(dZ).max()<1e-11: break
    h,hp,b,bp,V,B,SP=[a.real for a in res(Z)[1]]; ev=lambda f,y0: (lambda c:(c@f)/c.sum())(wt/(y0-y)) if np.abs(y-y0).min()>1e-14 else f[np.argmin(np.abs(y-y0))]
    # (P): p' = 1/x - x SP/(3V) + 4 x b'^2/B - 2/x - y'/y , regular; p(infinity)=0
    pp=(1/x-x*SP/(3*V)+4*x*bp**2/B-2/x-(xp/x**2)/y)*xp/(1-y)**2; A=np.vstack([D,wt/(1-y)/np.sum(wt/(1-y))]); p=np.linalg.lstsq(A,np.append(pp,0.),rcond=None)[0]
    F=(x*x*y*np.exp(p)/4)**2/V; mh=-ev(D@F,1.)*-1*xp; W=Z[2*N:].real
    return mh,abs(2*ev(Z[N:2*N].real,1.)),xp**1.5*np.exp(ev(h,0.)/2),np.abs(res(Z)[0]).max(),np.abs(D@p-pp).max()
def ode():
    from scipy.optimize import brentq
    m,mu,A,r,r2=equal_spins(1.,.5,0.); print('ODE solver, static check: mh-1.25=%.1e'%(m-1.25)); xm=.25; u=None
    for O in (.1,.2,.3):
        p,d=run(xm,O,O,18,6,u); u=p.u; J,q,A=d['J1']/4,d['qh'],d['Ah']; xp=brentq(lambda t: equal_spins(t,q,J)[2]-A,A**(2/3)*.8,A**(2/3)*1.6,xtol=1e-12)
        for N in (40,60): mh,mu,_,r,r2=equal_spins(xp,q,J,N); print('J1=J2, Omega=%.1f: PDE mh=%.8f mu=%.8f; ODE with the same area, Q, J (x_+=%.6f, N=%d): mh=%.8f mu=%.8f; differences %+.1e %+.1e  (%.0fs)'%(O,d['mh'],d['mu1'],xp,N,mh,mu,d['mh']-mh,d['mu1']-mu,time.time()-t0),flush=True)
def predictions(xmr):
    """second- and third-order results of Sections 7.3 at x_+=1, converted to fixed (T,Phi).  bA,bC: coefficients of 1/x of b_3 and b_C at infinity."""
    import sympy as sp, mpmath as mp, uneq as U
    from uneq import x,l,lp,u,v
    from scipy.integrate import solve_ivp
    mp.mp.dps=30; sb={u:sp.Integer(1),v:sp.sqrt(sp.Rational(xmr))}
    for k in ('xp','xm','q','s','De','f','dl','Om1','b1','phi0p','w1','h2','P2','F2','phi2p','ka','K','H0','Ph','H2','y1A','y0A','y1C','y0C','ObA','ObC'): setattr(U,k,sp.sympify(getattr(U,k)).subs(sb))
    xm,q,s,De=U.xm,U.q,U.s,U.De; LP=sp.log(1-xm); Y=sp.Symbol('Y'); c=sp.Symbol('c'); num=lambda e: sp.lambdify((x,l),sp.sympify(e).subs(lp,LP),'mpmath')
    N=lambda e,X: num(e)(mp.mpf(X),mp.log(1-mp.mpf(sp.N(xm,30))/X)); lim=lambda e: float(N(e,mp.mpf(10)**12))
    def ser(e):
        e=sp.cancel(sp.together(e)); co=sp.Poly(sp.numer(e),l).all_coeffs()[::-1]; d=sp.denom(e); L=-sum((xm*Y)**k/sp.Integer(k) for k in range(1,12))
        return sp.expand(sum(sp.series(sp.cancel(sp.together((cj/d).subs(x,1/Y))),Y,0,6).removeO()*L**j for j,cj in enumerate(co)))
    # gamma = lim x g_* = -(int_1^oo y_r x^-4 dx)/(2k), y_r regular at x_+ with y_r(1)=1, y_r ~ k x
    Xm=float(xm); e=1e-6; g=lambda T,Y_: [np.exp(T)*a for a in (lambda X:(Y_[1]*X/((X-1)*(X-Xm)),(1/X+3*Xm/X**3)*Y_[0],Y_[0]/X**4))(1+np.exp(T))]
    so=solve_ivp(g,(np.log(e),np.log(1e7)),[1+(1+3*Xm)/(1-Xm)*e,(1+3*Xm)*e,e],rtol=1e-12,atol=1e-14,method='DOP853').y[:,-1]; X=1+1e7; gam=-so[2]/(2*so[1]*X/((X-1)*(X-Xm))); B={}
    for w in 'AC':
        if w=='A': sm=U.project(U.currents(U.LL(U.VL),U.VL),U.VL)[0]; y1,y0,Ob=U.y1A,U.y0A,U.ObA
        else: sm=U.project(U.currents(U.LL(U.VR),U.VL),U.VL)[0]+U.project(U.currents(U.LR(),U.VR),U.VL)[0]; y1,y0,Ob=U.y1C,U.y0C,U.ObC
        be=y1*l+y0+c/x; O=ser((2*(U.dx(De/x*U.dx(be))-be/x)+sm)*2/q); cs=sp.solve(O.coeff(Y,3),c)[0]            # c from "J has no O(alpha^3) correction": no x^-3 term in Omega_3'
        B[w]=(lim(x*(y1*l+y0))+float(sp.N(cs.subs(lp,LP))),float(Ob)*gam)
    H=mp.mpf(1)+mp.mpf(10)**-12; P2h,h2h=float(N(U.P2,H)),float(N(U.h2,H)); ph2=16/(3*q)*(s/x-2)*l+16*q/(3*x**2)-32*xm/(3*q*x); q_,s_=float(q),float(s)
    dk=P2h-h2h/2; dph=lim(ph2)-float(N(ph2,mp.mpf(1)))+2*q_*float(U.Om1.subs(x,1)); xi,eta=np.linalg.solve([[2*Xm-(1-Xm)/2,-2*q_],[-q_/2,.5]],[-(1-Xm)*dk,-dph]); ds=xi*(1-Xm)+2*q_*eta
    return dict(s=s_,q=q_,m2=ds-lim(x*U.F2),q2=eta,A2=1.5*xi+h2h/2,g2=(eta*s_-q_*ds)/(2*s_**2),bA=sum(B['A']),bC=sum(B['C']),bA0=B['A'][0],bC0=B['C'][0])
def pert(xmr,Ny,Nz):
    P=predictions(xmr); xm=float(Fraction(xmr)); s,q=P['s'],P['q']; print('x_-/x_+=%s: predicted coefficients'%xmr,{k:round(float(a),8) for k,a in P.items()},'(%.0fs)'%(time.time()-t0),flush=True)
    for dr in ((1,0),(1,1),(1,.5)):
        rows=[]
        for O in (.04,.02):
            p,d=run(xm,O*dr[0],O*dr[1],Ny,Nz); j1,j2=[(d[k]/(4*s))**2 for k in ('J1','J2')]; L=(j1+j2)/2; mu=lambda a,b,A,C: P['g2']*L-(A*(a+3*b)+C*(a-b))/(8*s)
            o={'M':(d['mh']-s)/(P['m2']*L),'Q':(d['qh']-q)/(P['q2']*L),'area':(d['Ah']-1)/(P['A2']*L),'mu1/J1':(d['mu1']/d['J1']-q/(2*s))/mu(j1,j2,P['bA'],P['bC']),'(without g_*)':(d['mu1']/d['J1']-q/(2*s))/mu(j1,j2,P['bA0'],P['bC0'])}
            if dr[1]: o['mu2/J2']=(d['mu2']/d['J2']-q/(2*s))/mu(j2,j1,P['bA'],P['bC'])
            rows.append(o)
        print('  (O1,O2) ~ %s, numerical/predicted, extrapolated to O=0: '%(dr,)+'  '.join('%s %.5f'%(k,(4*rows[1][k]-rows[0][k])/3) for k in rows[0])+'   (%.0fs)'%(time.time()-t0),flush=True)
def table(xm,o1,o2,Ny,Nz,Os):
    U=[]                                                                                 # continuation in O with secant predictor
    for O in Os:
        g=None if not U else (U[-1][1] if len(U)<2 else U[-1][1]+(O-U[-1][0])/(U[-1][0]-U[-2][0])*(U[-1][1]-U[-2][1]))
        p,d=run(xm,O*o1,O*o2,Ny,Nz,g); U.append((O,p.u))
        print('x_-=%.2f O=(%.2f,%.2f) N=(%d,%d): mh=%.7f J1h=%.7f J2h=%.7f qh=%.7f Ah=%.7f mu1=%.7f mu2=%.7f | J1h^2/mh^3=%.3f | Smarr %+.0e xi^2 %.0e z-variation %.0e  (%.0fs)'%(xm,O*o1,O*o2,Ny,Nz,d['mh'],d['J1'],d['J2'],d['qh'],d['Ah'],d['mu1'],d['mu2'],d['J1']**2/d['mh']**3,d['smarr'],d['xi2'],d['var'],time.time()-t0),flush=True)
def nearmp(O1,O2,Ny,Nz):
    from scipy.optimize import fsolve
    A,B=fsolve(lambda v:[v[0]*(1+v[1]**2)/(1-(v[0]*v[1])**2)-O1,v[1]*(1+v[0]**2)/(1-(v[0]*v[1])**2)-O2],[O1,O2]); r=(1-A*A*B*B)/((1+A*A)*(1+B*B)); a1,a2=A*r,B*r; m=(r*r+a1*a1)*(r*r+a2*a2)/r**2
    print('Myers-Perry black hole with kappa=1, Omega=(%.2f,%.2f): a1=%.6f a2=%.6f m=%.6f, (|a1|+|a2|)^2/m=%.3f, N=(%d,%d)'%(O1,O2,a1,a2,m,(a1+a2)**2/m,Ny,Nz)); U=[]
    for O in (.2,.4,.55,.7,.8,.9,1.):                                                    # small steps with secant predictor: larger steps lead to solutions with xi^2 != 0
        g=None if not U else (U[-1][1] if len(U)<2 else U[-1][1]+(O-U[-1][0])/(U[-1][0]-U[-2][0])*(U[-1][1]-U[-2][1])); p,d=run(0.,O*O1,O*O2,Ny,Nz,g); U.append((O,p.u))
    u=p.u; e=[d['mh']-m,d['J1']-m*a1,d['J2']-m*a2,d['Ah']-m*r]; print('  Q=0: numerical-exact: mh %+.1e J1h %+.1e J2h %+.1e Ah %+.1e | xi^2 %.0e (%.0fs)'%(*e,d['xi2'],time.time()-t0),flush=True); C=[]
    W=[(0.,u)]
    for xm in (.0025,.01,.0225,.04):                                                     # secant predictor in the charge ~ sqrt(xm)
        s=xm**.5; g=W[-1][1] if len(W)<2 else W[-1][1]+(s-W[-1][0])/(W[-1][0]-W[-2][0])*(W[-1][1]-W[-2][1]); p,d=run(xm,O1*(1-xm),O2*(1-xm),Ny,Nz,g); W.append((s,p.u)); q2=(d['qh']/d['mh'])**2; g=[(2*d['mh']*d['mu%d'%i]/(d['J%d'%i]*d['qh'])-1)/q2 for i in (1,2)]; C.append(g)
        print('  (qh/mh)^2=%.6f: mh=%.6f J1h^2/mh^3=%.4f J2h^2/mh^3=%.4f (g_i/3-1)/(qh/mh)^2 = %+.5f %+.5f | Smarr %+.0e xi^2 %.0e (%.0fs)'%(q2,d['mh'],d['J1']**2/d['mh']**3,d['J2']**2/d['mh']**3,*g,d['smarr'],d['xi2'],time.time()-t0),flush=True)
    print('PASS' if max(map(abs,e))<1e-5 and all(abs(C[0][i]-C[1][i])<.01 for i in (0,1)) else 'FAIL','charged solutions exist near this Myers-Perry black hole and g_i/3-1=O(Q^2)')
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='mp': mp_()
    elif a[0]=='ode': ode()
    elif a[0]=='nearmp': nearmp(float(a[1]),float(a[2]),int(a[3]),int(a[4]))
    elif a[0]=='pert': pert(a[1],int(a[2]),int(a[3]))
    else: table(*[float(b) for b in a[1:4]],int(a[4]),int(a[5]),[float(b) for b in a[6:]])
