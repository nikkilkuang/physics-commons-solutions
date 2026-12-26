"""Section 9.23, Theorem 17: closed formulas for weakly charged black holes with arbitrary J1,J2 (magnetic moments, potential of the horizon, area).
 A (exact):     the test fields p/Sigma and G0 e_k solve P[z]=0; fluxes and integrals in Green's identity; limits: slow rotation (7.11), equal spins; [CCLP]: first law, expansion at fixed M,J1,J2; the boundary term in step (1) of the corollary
 B (numerical): global solution of P[w]=S for four pairs (a1,a2): coefficients of 1/x at infinity against the closed formulas; corollary, step (5): the number gamma of (7.11) continued around the extremal limit
 C (numerical): nonlinear black holes with J1=J2 (solver of script 20): g and area at fixed M,J for small q, extrapolated
 D (numerical): nonlinear black holes with two different large spins (output of script 20 nearmp, in ../results)
 E (numerical): nonlinear black holes with two different large spins (solver of script 20, about 1 min): potential of the horizon, surface gravity and area against Theorem 17 (ii), (iii)
 F (exact):     Remark 3, J1=J2: elementary solutions of the linear equations of every order; the potential b through order q^3; comparison with [NL, (5)]
Usage: python3 40_small_charge_thermo.py A|B|C|D|E|F"""
import sys, os, re, time
import numpy as np
t0=time.time(); res=[]; here=os.path.dirname(os.path.abspath(__file__))
def ck(name,ok,info=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ')+name+('  '+str(info) if info!='' else ''),flush=True)
def hor(m,a1,a2): s=m-a1**2-a2**2; d=np.sqrt(s*s-4*(a1*a2)**2); return (s+d)/2,(s-d)/2,d
def WH(m,a1,a2): xp,xm,d=hor(m,a1,a2); return -2*(a1**2+a2**2-xm)/(3*m**3*xp)                         # W in (9.74)
def lam(m,ai,ak):                                                                                  # (9.74): <(G0 S)_phi_i>/(2 a_i)
    xp,xm,d=hor(m,ai,ak); ci,ck_=xp+ai*ai,xp+ak*ak; t=(ci-ck_)/ck_; k=(t-np.log1p(t))/(ci-ck_)**2 if abs(t)>1e-5 else (.5-t/3)/ck_**2; return 2/3*(2/(m*ck_)-k)
def area(m,a1,a2):                                                                                 # (9.71): A_0, A_2, A_4
    xp,xm,d=hor(m,a1,a2); s=a1**2+a2**2; return m*xp**.5,-1.5*xp**.5/d,-.75*xp**.5/(m*m*d)*(1+2*(s-xm)/(3*xp)+(xp**2+16*xp*xm+7*xm**2+3*(xp+3*xm)*s)/(2*d*d))
def gam(m,ai,ak): return 3*(1/m**2-m*WH(m,ai,ak)-lam(m,ai,ak))                                      # (g_i-3)/q^2, (9.70)
if 'A' in sys.argv[1:]:
    import sympy as sp
    R=sp.Rational; x,Y,m,a1,a2,q,h_=sp.symbols('x Y m a1 a2 q h'); xp=sp.Symbol('x_p',positive=True); ze=(1-Y)/2
    H=sp.diag(-1,(x+a1**2)*ze,(x+a2**2)*(1-ze)); p=sp.Matrix([1,-a1*ze,-a2*(1-ze)]); Sg=x+a1**2*(1-ze)+a2**2*ze; Pi=(x+a1**2)*(x+a2**2); De=Pi-m*x
    r=sp.Matrix([-1,-a1/(x+a1**2),-a2/(x+a2**2)]); G=H+m/Sg*p*p.T; Gi=H.inv()-m*Pi/(De*Sg)*r*r.T
    P=lambda w: (De*Gi*w.diff(x)).applyfunc(lambda f: sp.diff(f,x))+((1-Y**2)*Gi*w.diff(Y)).applyfunc(lambda f: sp.diff(f,Y))
    z0=lambda M: all(sp.cancel(sp.together(e))==0 for e in M)
    ck('P[p/Sigma]=0 and P[G0 e_k]=0 for the three Killing fields e_k (exact)',z0(P(p/Sg)) and all(z0(P(G[:,k])) for k in range(3)))
    S=2/(m*Sg**3)*sp.Matrix([a1**2+a2**2,a1,a2])
    # behaviour at the horizon and at infinity
    F=lambda w: De*Gi*w.diff(x)
    lim=lambda e: sp.limit(sp.cancel(sp.together(e)),x,sp.oo); I=lambda e: sp.integrate(sp.expand(e),(Y,-1,1))
    ck('r.p/Sigma=-x/Pi (=-1/m at the horizon), r^T G0=(Delta/Pi)p^T (=0 at the horizon)',sp.cancel((r.T*p)[0]/Sg+x/Pi)==0 and all(sp.cancel(sp.together((r.T*G)[k]-De/Pi*p[k]))==0 for k in range(3)))
    ck('fluxes of the t-component at infinity: 2 for p/Sigma, -2 m a_i for G0 e_i',I(lim(F(p/Sg)[0]))==2 and sp.simplify(I(lim(F(G[:,1])[0]))+2*m*a1)==0 and sp.simplify(I(lim(F(G[:,2])[0]))+2*m*a2)==0)
    # integrals over x>x_+, -1<Y<1; m=Pi(x_+)/x_+
    mm=(xp+a1**2)*(xp+a2**2)/xp; xm=a1**2*a2**2/xp; c1,c2=xp+a1**2,xp+a2**2; Z=sp.Symbol('zeta'); Sz=c1-(a1**2-a2**2)*Z; e=a1**2*(1-Z)+a2**2*Z
    J0=2*2*(a1**2+a2**2)/(2*mm)/Sz**2; J1=2*(2/mm)*e/(3*Sz**3)           # after the x-integration; dY=2 d zeta
    ok=sp.simplify(sp.diff(Z/(c1*Sz),Z)-1/Sz**2)==0; I0=2*(a1**2+a2**2)/(mm*c1*c2)
    prim=lambda f,F_: sp.cancel(sp.together(sp.diff(F_,Z)-f))==0
    K2=Z/(c1*Sz); K3=(1/Sz**2-1/c1**2)/(2*(a1**2-a2**2)); F1=(4/(3*mm))*(K2-xp*K3); ok1=prim(J0,2*(a1**2+a2**2)/mm*K2) and prim(J1,F1); I1=sp.cancel(sp.together(F1.subs(Z,1)-F1.subs(Z,0)))
    W=sp.cancel(sp.together((I1-I0/mm)/2)); ck('W_H=(1/2) int(p.S/Sigma - S_t/m)=-2(a1^2+a2^2-x_-)/(3 m^3 x_+)  (9.74)',ok1 and sp.cancel(sp.together(W+2*(a1**2+a2**2-xm)/(3*mm**3*xp)))==0)
    # (G0 S)_phi1: x-integral, then zeta-integral with a logarithm
    f=sp.cancel(sp.together(((G*S)[1]).subs(Y,1-2*Z))); X_=sp.Symbol('X_',positive=True); Sx=x+e
    prx=-(2*a1*Z)*((1/m)*(1/Sx+(a1**2-a2**2)*Z/(2*Sx**2))-e/(3*Sx**3)); ok2=sp.cancel(sp.together(sp.diff(prx,x)-f))==0
    g1=2*(-prx).subs(x,xp).subs(m,mm); L=sp.log(Sz/c1); d12=a1**2-a2**2
    F2=4*a1*(Z**2/(2*mm*Sz)-R(1,3)*((Z/Sz+L/d12)/d12-xp*((c1*(1/Sz**2-1/c1**2)/2-(1/Sz-1/c1))/d12**2)))
    ok3=sp.cancel(sp.together(sp.diff(F2,Z)-g1))==0; val=F2.subs(Z,1)-F2.subs(Z,0); t=sp.Symbol('Lg')
    cl=2*a1*R(2,3)*(2/(mm*c2)-((c1-c2)/c2+t)/(c1-c2)**2); ck('int (G0 S)_phi1=(4 a1/3)[2/(m c_2)-((c_1-c_2)/c_2-ln(c_1/c_2))/(c_1-c_2)^2], c_i=x_++a_i^2  (9.74)',ok2 and ok3 and sp.cancel(sp.together(val.subs(sp.log((c1-d12)/c1),t).subs(sp.log(Sz.subs(Z,1)/c1),t)-cl))==0)
    # limits of g_i
    ep=sp.Symbol('epsilon'); A1,A2,M=sp.symbols('A1 A2 M',positive=True)
    s_=M-ep**2*(A1**2+A2**2); Xp=sp.series((s_+sp.sqrt(s_**2-4*ep**4*A1**2*A2**2))/2,ep,0,4).removeO(); Xm=M-ep**2*(A1**2+A2**2)-Xp; C1,C2=Xp+ep**2*A1**2,Xp+ep**2*A2**2; T=(C1-C2)/C2
    g=3/M**2+2*(ep**2*(A1**2+A2**2)-Xm)/(M**2*Xp)-4/(M*C2)+2*(R(1,2)-T/3+T**2/4)/C2**2; g=sp.series(sp.together(g),ep,0,3).removeO()
    ck('slow rotation: (g_i-3)/q^2=(-(2/3)a_i^2+(8/3)a_k^2)/m^3+..., equal to the limit q->0 of (7.11), where gamma=-1/(4 s^2)',sp.expand(g-ep**2*(-R(2,3)*A1**2+R(8,3)*A2**2)/M**3)==0 and sp.expand(32*(A1**2+8*A2**2)-R(128,3)*(A1**2+5*A2**2)-16*(-R(2,3)*A1**2+R(8,3)*A2**2))==0)
    rho,Rr=sp.symbols('rho R',positive=True); m_=Rr*(1+rho); a2_=Rr*Rr*rho/m_; xq=Rr-a2_; xmq=Rr*rho-a2_
    ck('equal spins: (g-3)/q^2=rho(2-rho)/m^2, rho=x_-/x_+ in the coordinate x of Section 1',sp.simplify(3/m_**2+2*(2*a2_-xmq)/(m_**2*xq)-4/(m_*Rr)+1/Rr**2-rho*(2-rho)/m_**2)==0)
    # comparison with F. Navarro-Lerida, arXiv:0706.0591 (J1=J2): Mh=m/2, Jh^2=m^2 a^2/4, charge q_NL=(sqrt3/2)q
    ee,nu=sp.symbols('e nu',positive=True); Mh=M/2; eta=Mh**2*ee; r0=(1-ee)/(1+ee); qn2=R(3,4)      # e=sqrt(1-4a^2/m)
    ck('[NL, (13)] times 1/3 = rho(2-rho)/m^2; [NL, (12)]: q_NL^2/(12 nu^4) for e=0, m=4 nu^2',sp.simplify((Mh**2-eta)*(Mh**2+3*eta)/(3*Mh**2*(Mh**2+eta)**2)*qn2-r0*(2-r0)/M**2)==0 and sp.simplify((r0*(2-r0)/M**2).subs(ee,0).subs(M,4*nu**2)/qn2-1/(12*nu**4))==0)
    qN=sp.Symbol('q_NL'); q_=2/sp.sqrt(3)*qN; mN=4*nu**2+qN**2/(3*nu**2); ph=q_/mN+q_**3/(4*nu**2)**3*(1+2*(2*nu**2-nu**2)/(3*nu**2)); ph=sp.series(sp.sqrt(3)/2*ph,qN,0,4).removeO()
    ck('potential of the horizon of extremal black holes, with M(J,q) from [NL, (6)]: q_NL/(4 nu^2)+q_NL^3/(72 nu^6)=[NL, (10)]',sp.simplify(ph-qN/(4*nu**2)-qN**3/(72*nu**6))==0)
    y=sp.Symbol('y',positive=True)
    ck('one spin (a_2=0, y=a_1^2/m): (g_1-3)/q^2=(1+2/y+2 ln(1-y)/y^2)/m^2  (9.72)',sp.simplify(3+2*y/(1-y)-4/(1-y)+2*(y/(1-y)+sp.log(1-y))/y**2-(1+2/y+2*sp.log(1-y)/y**2))==0)
    # [CCLP] at fixed M, J1, J2
    b1,b2,X=sp.symbols('b1 b2 X'); D=(X+b1**2)*(X+b2**2)+b1*b2*q; ms=((X+b1**2)*(X+b2**2)+q**2+2*b1*b2*q)/X
    Ah=D/sp.sqrt(X); J1h,J2h=ms*b1+q*b2,ms*b2+q*b1; Om1,Om2=(b1*(X+b2**2)+b2*q)/D,(b2*(X+b1**2)+b1*q)/D; ka=(X**2-(b1*b2+q)**2)/(sp.sqrt(X)*D); ph=q*X/D
    ck('[CCLP]: first law dm=(2 kappa/3)dA+(2/3)Omega_i dJ_i+2 phi dq (exact)',all(sp.simplify(sp.diff(ms,v)-R(2,3)*(ka*sp.diff(Ah,v)+Om1*sp.diff(J1h,v)+Om2*sp.diff(J2h,v))-(2*ph if v==q else 0))==0 for v in (X,b1,b2,q)))
    B1=(a1-q*a2/mm)/(1-q**2/mm**2); B2=(a2-q*a1/mm)/(1-q**2/mm**2); tr=lambda e,n: sum(sp.cancel(sp.together(sp.diff(e,q,k).subs(q,0)/sp.factorial(k)))*q**k for k in range(n+1))
    ck('m b_1+q b_2=m a_1, m b_2+q b_1=m a_2',sp.simplify(mm*B1+q*B2-mm*a1)==0 and sp.simplify(mm*B2+q*B1-mm*a2)==0)
    s1=tr(B1**2+B2**2,3); s2=tr(B1*B2,3); xk=xp                                                      # x_+ of [CCLP] at fixed m,J1,J2 by iteration
    for k in range(1,4):
        c=sp.Symbol('c_'); eq=(xk+c*q**k)**2+(xk+c*q**k)*(s1-mm)+s2**2+q**2+2*s2*q; xk=xk+sp.cancel(sp.solve(sp.expand(eq).coeff(q,k),c)[0])*q**k
    Dk=mm*xk-q**2-s2*q; ph3=tr(q*xk/Dk,3); s=a1**2+a2**2; is0=lambda e: sp.cancel(sp.together(e))==0
    ck('[CCLP] at fixed M,J1,J2: phi=q/m+q^2 a1 a2/(m^2 x_+)+q^3/m^3+...',is0(ph3.coeff(q,1)-1/mm) and is0(ph3.coeff(q,2)-a1*a2/(mm**2*xp)) and is0(ph3.coeff(q,3)-1/mm**3))
    k2=tr((xk**2-(s2+q)**2)**2/(xk*Dk**2),2); d_=xp-xm
    ck('[CCLP] at fixed M,J1,J2: kappa=(delta/(m sqrt x_+))(1-q^2(x_+^2+16x_+x_-+7x_-^2+3(x_++3x_-)(a1^2+a2^2))/(2m^2 delta^2)+...)',is0(k2.coeff(q,0)-d_**2/(mm**2*xp)) and k2.coeff(q,1)==0 and is0(k2.coeff(q,2)/k2.coeff(q,0)/2+(xp**2+16*xp*xm+7*xm**2+3*(xp+3*xm)*s)/(2*mm**2*d_**2)))
    # corollary, step (1): boundary term on the sphere |c|=R in R^4 for psi=c1 dc2-c2 dc1 (rotation) and a dipole field A=mu psi/|c|^4; the mean value of c_i^2 is R^2/4, the area 2 pi^2 R^3
    c=sp.symbols('c1:5',real=True); mu=sp.Symbol('mu'); r2=sum(v**2 for v in c); psi=sp.Matrix([-c[1],c[0],0,0]); Ad=mu*psi/r2**2; d=lambda w: sp.Matrix(4,4,lambda i,j: sp.diff(w[j],c[i])-sp.diff(w[i],c[j]))
    dA,dp=d(Ad),d(psi); bt=sum(c[i]*(psi[j]*dA[i,j]-Ad[j]*dp[i,j]) for i in range(4) for j in range(4))/sp.sqrt(r2)
    ck('corollary: d*dA=0, d*dpsi=0; boundary term psi^*dA-A^*dpsi = -4 mu (c1^2+c2^2)/R^5, integral over the sphere -4 pi^2 mu',all(sp.simplify(sum(sp.diff(w[i,j],c[i]) for i in range(4)))==0 for w in (dA,dp) for j in range(4)) and sp.simplify(bt+4*mu*(c[0]**2+c[1]**2)/sp.sqrt(r2)**5)==0)
if 'B' in sys.argv[1:]:
    def cheb(N,lo,hi):
        th=(np.arange(N)+.5)*np.pi/N; T=np.cos(np.outer(th,np.arange(N))); dT=np.array([[n*np.sin(n*u)/np.sin(u) for n in range(N)] for u in th]); Ti=np.linalg.inv(T); return (lo+hi)/2+(hi-lo)/2*np.cos(th),dT@Ti*2/(hi-lo),Ti
    def solve(m,a1,a2,N,n):
        s=m-a1**2-a2**2; de=np.sqrt(s*s-4*(a1*a2)**2); xp,xm=(s+de)/2,(s-de)/2; b=.35*m; u,Du,Tu=cheb(N,0,1); y,Dy,Ty=cheb(N,-1,1); U,YY=[z.ravel() for z in np.meshgrid(u,y,indexing='ij')]; Id=np.eye(N); cs=np.cos(np.outer((np.arange(N)+.5)*np.pi/N,np.arange(n))); P1=np.kron(cs,cs)
        x=(xp+b)/U-b; DX=(-U**2/(xp+b))[:,None]*np.kron(Du,Id); DY=np.kron(Id,Dy); O=np.zeros_like(P1); d=lambda v,M: v[:,None]*M
        ze=(1-YY)/2; Up=1-YY**2; Pi=(x+a1**2)*(x+a2**2); D=(x-xp)*(x-xm); Sig=x+a1**2*(1-ze)+a2**2*ze; r1=-a1/(x+a1**2); r2=-a2/(x+a2**2)
        E=np.hstack([d((1-U)*U,P1),O,O]); f1=np.hstack([O,d(U,P1),O]); f2=np.hstack([O,O,d(U,P1)]); wt=-E+d(r1*ze,f1)+d(r2*(1-ze),f2)
        al=-DX@wt+d(r1*ze,DX@f1)+d(r2*(1-ze),DX@f2); be=DY@np.hstack([d(U/((x+b)*(x-xm)),P1),O,O]); A=DX@d(Pi/Sig,al); B=DY@d(Up*Pi/Sig,be); xx=1/U**2
        e0=-DX@d(D,DX@wt)-DY@d(Up,DY@wt)+m*(A+B)
        e1=DX@d(D/(x+a1**2),DX@f1)+d(1/(x+a1**2),DY@(d(Up,DY@f1)-d(1+YY,f1)))-m*(DX@d(Pi*r1/Sig,al)+d(r1,B))
        e2=DX@d(D/(x+a2**2),DX@f2)+d(1/(x+a2**2),DY@(d(Up,DY@f2)+d(1-YY,f2)))-m*(DX@d(Pi*r2/Sig,al)+d(r2,B))
        kv=2/m*np.array([a1**2+a2**2,a1,a2]); rhs=np.concatenate([xx*z/Sig**3 for z in kv]); M=np.vstack([d(xx,e0),d(xx,e1),d(xx,e2)])
        sc=1/np.abs(M).max(1); M*=sc[:,None]; cn=1/np.linalg.norm(M,axis=0); M*=cn; c,*_=np.linalg.lstsq(M,rhs*sc,rcond=None); c=cn*c
        # values/coefs at infinity: derivative with respect to u at u=0
        Tu0=np.cos(np.arange(n)*np.pi)   # T_k(-1)
        ys=np.linspace(-.9,.9,7); Tv=np.cos(np.outer(np.arccos(ys),np.arange(n)))
        co=[(Tu0@c[i*n*n:(i+1)*n*n].reshape(n,n))@Tv.T*(xp+b) for i in range(3)]   # e, f1, f2: coefficient of 1/x
        return xp,xm,de,ys,co
    # the solution w0 of this program has w0(xi_H)=0 at the horizon, so w0=w-m W_H p/Sigma: coefficients of 1/x: w0_t: -m W_H, w0_phi_i/zeta_i: -I_i/2
    for (m,a1,a2) in ((1.,.5,.2),(1.,.4,-.3),(1.,.6,0.),(1.,.45,.45)):
        xp,xm,de,ys,co=solve(m,a1,a2,26,20); num=np.array([-co[0],co[1],co[2]]); cl=np.array([-m*WH(m,a1,a2),-a1*lam(m,a1,a2),-a2*lam(m,a2,a1)]); err=np.abs(num-cl[:,None]).max()
        ck('m=1 a1=%.2f a2=%+.2f: coefficients of 1/x of the regular solution of P[w]=S: %.9f %.9f %.9f; closed formulas %.9f %.9f %.9f'%(a1,a2,*num.mean(1),*cl),err<1e-8,'largest deviation %.0e  (%.0f s)'%(err,time.time()-t0))
    # corollary, step (5): gamma of (7.11) as a function of delta=x_+-x_- for x_++x_-=1, continued around delta=0; the path from x_+ to infinity is dragged along
    from scipy.integrate import solve_ivp
    def polys(xp,q2):                       # x=xp+t, s=1: P2=x^3 D, P1=x^4-q2 x^2, P0=-(x^3+3 q2 x); D=x^2-x+q2
        X=np.poly1d([1,xp]); D=X*X-X+q2; return [np.array((p).c[::-1],complex) for p in (X**3*D, X**4-q2*X**2, -(X**3+3*q2*X))]
    def frob(xp,q2,inh,N=200):
        p2,p1,p0=polys(xp,q2); y=np.zeros(N+2,complex); y[0]=0 if inh else 1
        for n in range(N):
            r=(1. if (inh and n==0) else 0.)
            for j in range(len(p2)):
                k=n-j+2
                if 0<=k<=n: r-=p2[j]*k*(k-1)*y[k]
            for j in range(len(p1)):
                k=n-j+1
                if 0<=k<=n: r-=p1[j]*k*y[k]
            for j in range(len(p0)):
                k=n-j
                if 0<=k<=n: r-=p0[j]*y[k]
            y[n+1]=r/(p2[1]*(n+1)*n+p1[0]*(n+1))
        return y
    def ev(y,t): k=np.arange(len(y)); return np.array([np.sum(y*t**k),np.sum(k[1:]*y[1:]*t**(k[1:]-1))])
    def rhs(x,Y,q2,inh):
        D=x*x-x+q2; return np.array([Y[1],((1. if inh else 0.)/x**4+(1/x+3*q2/x**3)*Y[0]-((2*x-1)/x-D/x**2)*Y[1])*x/D])
    def go(Y,q2,inh,path,dpath):
        f=lambda u,v: rhs(path(u),v,q2,inh)*dpath(u); return solve_ivp(f,(0,1),Y,method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1]
    def inf(q2,x,inh,N=400):
        c=np.zeros(N+1,complex); c[1]=0 if inh else 1
        for k in range(2,N+1): c[k]=((1. if (inh and k==3) else 0.)+k*(k-1)*c[k-1]-(q2*(k+1)*(k-3)*c[k-2] if k>=3 else 0))/(k*k-1)
        k=np.arange(N+1); return np.array([np.sum(c*x**(-1.*k)),np.sum(-k*c*x**(-1.*k-1))])
    R=.3; b=.5+R
    def gamma(delta,theta,extra=0):         # delta e^{i theta}; the path from x_+ is dragged along: arc from angle theta back to 0 (plus extra full turns)
        d=delta*np.exp(1j*theta); xp=.5+d/2; q2=(1-d*d)/4; out=[]
        for inh in (False,True):
            y=frob(xp,q2,inh); t0=.3*d; Y=ev(y,t0); x0=xp+t0; x1=.5+R*np.exp(1j*theta); Y=go(Y,q2,inh,lambda u:x0+u*(x1-x0),lambda u:x1-x0)
            a=theta+2*np.pi*extra; Y=go(Y,q2,inh,lambda u:.5+R*np.exp(1j*a*(1-u)),lambda u:-1j*a*R*np.exp(1j*a*(1-u))) if a else Y
            out.append(go(Y,q2,inh,lambda u:b+u*(3.-b),lambda u:3.-b))
        W=lambda a,c:a[0]*c[1]-a[1]*c[0]; yr,Yp=out; yi,P=inf(q2,3.,False),inf(q2,3.,True); return W(Yp-P,yr)/W(yi,yr)
    def rho(delta):                         # multiplier of the loop around both points
        q2=(1-delta**2)/4; M=np.array([go(np.array(e,complex),q2,False,lambda u:.5+R*np.exp(2j*np.pi*u),lambda u:2j*np.pi*R*np.exp(2j*np.pi*u)) for e in ((1,0),(0,1))]).T; return np.linalg.eigvals(M),np.trace(M),np.linalg.det(M)
    l0=(17**.5-1)/2; tr=[rho(v)[1] for v in (.05,.2,.4)]
    ck('L0: trace of the continuation around both points x_+-: %.6f %.6f %.6f for delta=0.05,0.2,0.4 (real), limit 2cos(2 pi lambda0)=%.6f'%(*[v.real for v in tr],2*np.cos(2*np.pi*l0)),max(abs(v.imag) for v in tr)<1e-9 and abs(tr[0]-2*np.cos(2*np.pi*l0))<1e-3)
    g0=gamma(.2,0.); g1=gamma(.2,2*np.pi); gn=[abs(gamma(.2,0.,n)-g0) for n in range(1,9)]; sn=[abs(np.sin(np.pi*n*17**.5)) for n in range(1,9)]
    ck('gamma(delta=0.2)=%.7f; after one turn of delta around 0: %.7f%+.7fi (path from x_+ dragged along), %.7f%+.7fi (extra turn of the path)'%(g0.real,g1.real,g1.imag,gamma(.2,0.,1).real,gamma(.2,0.,1).imag),abs(g1-gamma(.2,0.,1))<1e-8 and abs(g1-g0)>1e-3)
    ck('   change after n=1..8 turns: %s; divided by |sin(pi n sqrt17)|: %s'%(' '.join('%.4f'%v for v in gn),' '.join('%.4f'%(v/w) for v,w in zip(gn,sn))),min(gn)>1e-4)
if 'C' in sys.argv[1:]:
    import importlib.util; from scipy.optimize import brentq
    sp_=importlib.util.spec_from_file_location('s20',os.path.join(here,'20_full_pde.py')); s20=importlib.util.module_from_spec(sp_); sp_.loader.exec_module(s20)
    for a in (.3,.45):
        m=1.; J=a*m/4; xp,xm,d=hor(m,a,a); Rr=xp+a*a; G_,A_=[],[]; A0,A2,A4=area(m,a,a); qs=(.16,.08,.04)
        for q in qs:
            X=brentq(lambda X: s20.equal_spins(X,q,J,40)[0]-m,Rr*(1-3*q*q),Rr*(1+.5*q*q),xtol=1e-14,rtol=1e-14); mh,mu,A,r1,r2=s20.equal_spins(X,q,J,40); assert max(r1,r2)<1e-9
            G_.append((6*mh*mu/(4*J*q)-3)/q**2); A_.append((A-A0-A2*q*q)/q**4)
        ex=lambda v: np.polyval(np.polyfit(np.array(qs)**2,v,2),0.); e1,e2=ex(G_)/gam(m,a,a)-1,ex(A_)/A4-1
        ck('J1=J2, m=1, a=%.2f, nonlinear black holes at fixed M,J: (g-3)/q^2 = %s for q=%s, extrapolated %.6f, formula %.6f'%(a,', '.join('%.6f'%v for v in G_),', '.join('%.2f'%v for v in qs),ex(G_),gam(m,a,a)),abs(e1)<1e-3,'relative deviation %.0e'%e1)
        ck('   area: (A-A_0-A_2 q^2)/q^4 = %s, extrapolated %.5f, formula (9.71) %.5f'%(', '.join('%.5f'%v for v in A_),ex(A_),A4),abs(e2)<1e-2,'relative deviation %.0e  (%.0f s)'%(e2,time.time()-t0))
if 'D' in sys.argv[1:]:
    for f,tol in (('20_full_pde_nearmp_.5_.3_16_8.txt',.002),('20_full_pde_nearmp_.7_.2_16_8.txt',.01)):
        tx=open(os.path.join(here,'..','results',f)).read(); a1,a2,m=[float(v) for v in re.search(r'a1=([-\d.]+) a2=([-\d.]+) m=([-\d.]+)',tx).groups()]
        rows=np.array([[float(v) for v in g] for g in re.findall(r'\(qh/mh\)\^2=([\d.]+):.*?= ([-+][\d.]+) ([-+][\d.]+) \|',tx)])[1:]       # the first charge is too small for the accuracy of these solutions
        ex=[np.polyfit(rows[:,0],rows[:,i],1)[1] for i in (1,2)]; cl=[gam(m,a1,a2)*m*m/3,gam(m,a2,a1)*m*m/3]
        ck('a1=%.6f a2=%.6f m=%.6f: (g_i/3-1)/(q/m)^2 of nonlinear black holes, extrapolated to q=0: %+.4f %+.4f; formula (9.70): %+.4f %+.4f'%(a1,a2,m,*ex,*cl),max(abs(u-v) for u,v in zip(ex,cl))<tol)
if 'E' in sys.argv[1:]:
    import importlib.util; sp_=importlib.util.spec_from_file_location('s20',os.path.join(here,'20_full_pde.py')); s20=importlib.util.module_from_spec(sp_); sp_.loader.exec_module(s20)
    O1,O2=.5,.3; U=[]; rows=[]
    for O in (.2,.4,.55,.7,.8,.9,1.):                # first Q=0, then small charges at fixed Omega_i/kappa, as in script 20 (nearmp)
        g=None if not U else (U[-1][1] if len(U)<2 else U[-1][1]+(O-U[-1][0])/(U[-1][0]-U[-2][0])*(U[-1][1]-U[-2][1])); p,d=s20.run(0.,O*O1,O*O2,16,8,g); U.append((O,p.u))
    W=[(0.,p.u)]
    for v in (.05,.1,.15,.2):                        # in the units of this program phi_H=v and kappa_H=1-v^2 exactly
        g=W[-1][1] if len(W)<2 else W[-1][1]+(v-W[-1][0])/(W[-1][0]-W[-2][0])*(W[-1][1]-W[-2][1]); p,d=s20.run(v*v,O1*(1-v*v),O2*(1-v*v),16,8,g); W.append((v,p.u))
        m,q=d['mh'],d['qh']; a1,a2=d['J1']/m,d['J2']/m; xp,xm,de=hor(m,a1,a2); s=a1**2+a2**2; A0,A2,A4=area(m,a1,a2); k0=de/(m*xp**.5); kh=(xp**2+16*xp*xm+7*xm**2+3*(xp+3*xm)*s)/(2*m*m*de*de)
        rows.append(((q/m)**2,(v-q/m)*(m/q)**3,1+2*(s-xm)/(3*xp),(1-(1-v*v)/k0)/q**2,kh,(d['Ah']-A0-A2*q*q)/q**4,A4)); print('   (q/m)^2=%.5f: (phi_H-q/m)(m/q)^3=%.4f, formula %.4f; (1-kappa_H/kappa_0)/q^2=%.4f, formula %.4f; (A-A_0-A_2 q^2)/q^4=%.4f, formula %.4f'%rows[-1],flush=True)
    R_=np.array(rows)[1:]; ex=lambda i: np.polyval(np.polyfit(R_[:,0],R_[:,i]/R_[:,i+1],1),0.); e=[ex(i) for i in (1,3,5)]      # the ratios numerical/formula, extrapolated to q=0 (without the first charge)
    ck('two different spins, Omega_i/kappa=(%.1f,%.1f): numerical/formula, extrapolated to q=0, for phi_H, kappa_H, area: %.4f %.4f %.4f'%(O1,O2,*e),max(abs(v-1) for v in e)<.03,'(%.0f s)'%(time.time()-t0))
if 'F' in sys.argv[1:]:
    import sympy as sp
    R=sp.Rational; x,m,mu,A_,B_=sp.symbols('x m mu A B'); De=x**2-m*x+mu; z0=lambda e: sp.cancel(sp.together(e))==0; num=lambda e: sp.Poly(sp.numer(sp.together(e)),x).coeffs()
    # (9.60) for x=x0 e^f, B=B0 e^g, q=b=0, with the coordinate x of Myers-Perry as variable (d/ds=-(2 Delta/delta)d/dx, S=-4 Delta/delta^2), linearised
    ff,gg,e=sp.Function('f')(x),sp.Function('g')(x),sp.Symbol('e'); B0=(x**2+mu)/(4*x); X_=x*sp.exp(e*ff); Bn=B0*sp.exp(e*gg); J2=m*mu/16; lg=lambda h,h1: De*(sp.diff(h,x)/h+e*sp.diff(h1,x))
    n1=sp.diff(lg(x,ff),x)+(4*Bn/X_-2); n2=sp.diff(lg(B0,gg),x)+(4*J2/(X_*Bn**2)-4*Bn/X_); K=(x**2+mu)/x**2; W=4*m*mu*x/(x**2+mu)**2
    E=lambda f,g:(sp.diff(De*sp.diff(f,x),x)+K*(g-f),sp.diff(De*sp.diff(g,x),x)-W*(f+2*g)-K*(g-f)); lin=[sp.diff(n,e).subs(e,0).doit() for n in (n1,n2)]
    ck('Myers-Perry solves (9.60); the linearised equations for (ln x, ln B)',all(z0(n.subs(e,0).doit()) for n in (n1,n2)) and all(sp.simplify(a-b)==0 for a,b in zip(lin,E(ff,gg))))
    c=sp.symbols('c0:3'); d=sp.symbols('d0:5'); f=sum(c[i]*x**i for i in range(3))/x; g=sum(d[i]*x**i for i in range(5))/(x*(x**2+mu)); s=sp.solve([v for w in E(f,g) for v in num(w)],c+d,dict=True)[0]; fr=f.subs(s).subs({d[3]:A_,d[4]:B_}); gr=g.subs(s).subs({d[3]:A_,d[4]:B_})
    ck('two-parameter family of rational solutions (f_r,g_r)',all(z0(w) for w in E(fr,gr)) and sp.Matrix(2,2,lambda i,j: sp.diff((fr,gr)[i],(A_,B_)[j])).det().equals(0) is False)
    C=sp.symbols('C0:5'); D=sp.symbols('D0:8'); f0=sum(C[i]*x**i for i in range(5))/x**2; g0=sum(D[i]*x**i for i in range(8))/(x**2*(x**2+mu)); rh=(-2*sp.diff(fr,x),-2*sp.diff(gr,x)); s=sp.solve([v for w,h in zip(E(f0,g0),rh) for v in num(w-h)],C+D,dict=True)
    ck('for each of them a solution f_r L+f_0, g_r L+g_0 with rational f_0,g_0 and L\'=1/Delta',len(s)==1 and all(z0(w-h) for w,h in zip(E(f0.subs(s[0]),g0.subs(s[0])),rh)))
    Lb=lambda y: sp.diff(De/B0*sp.diff(y,x),x)-4*y/x; y1=x-mu/x; y20=1+2*mu/(m*x)
    ck('equation for b: solutions y_1=x-mu/x and y_1 L+1+2mu/(m x)',z0(Lb(y1)) and z0(Lb(y20)+sp.diff(y1/B0,x)+sp.diff(y1,x)/B0))
    xp,xm,a,nu,l=sp.symbols('x_p x_m a nu l',positive=True); M=xp+xm; MU=xp*xm; w=lambda L: (x**2-MU)/(6*MU**2*x)*L+1/(6*MU*xp)+(2*xm-xp)/(6*xp*M**2*x)-1/(6*M*x**2); sb={m:M,mu:MU}; dd=lambda y: sp.diff(y,x)+sp.diff(y,l)*xm/(x*(x-xm))
    ck('w/a=(x^2-mu)ln(1-x_-/x)/(6 mu^2 x)+1/(6 mu x_+)+(2x_- -x_+)/(6 x_+ m^2 x)-1/(6 m x^2) solves the equation in part (5) of 9.22',z0(dd((De/B0).subs(sb)*dd(w(l)))-4*w(l)/x-2*(x**4-2*MU*x**2-MU**2)/(M*x**3*(x**2+MU)**2)))
    ser=sp.expand(w(-sum((xm/x)**j/j for j in range(1,6)))); r=xm/xp; om=sp.limit(x*ser,x,sp.oo)
    ck('   w -> 0 at infinity; coefficient of 1/x gives (g-3)/q^2=3(1/m^2+4 omega/a)=rho(2-rho)/m^2',sp.limit(ser,x,sp.oo)==0 and z0(3*(1/M**2+4*om)-r*(2-r)/M**2))
    qN=sp.Symbol('q_N'); q_=2/sp.sqrt(3)*qN; mN=4*nu**2+qN**2/(3*nu**2); aN=4*nu**3/mN; b1=-(q_*aN/(4*x))*(1+q_**2/mN**2); b3=sp.series(b1,qN,0,4).removeO().coeff(qN,3)-(q_/qN)**3*nu*w(l).subs({xp:2*nu**2,xm:2*nu**2})
    ck('   extremal black holes, 2 sqrt3 b: q_N^3 term = -(2x^2+nu^2 x-4nu^4)/(18 nu^5 x^2)-(x^2-4nu^4)ln(1-2nu^2/x)/(18 nu^7 x) = [NL, (5)]',z0(sp.simplify(2*sp.sqrt(3)*b3)+(2*x**2+nu**2*x-4*nu**4)/(18*nu**5*x**2)+(x**2-4*nu**4)*l/(18*nu**7*x)))
print('ALL PASS' if res and all(res) else 'NOT ALL PASS',len(res),'checks, %.0f s'%(time.time()-t0))
