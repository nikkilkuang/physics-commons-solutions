#!/usr/bin/env python3
"""Appendix A: the derivation of the axis solution (2.9)-(2.12) from the Belinski-Zakharov linear system.
1. (sympy, exact) spectral function, involution, polar form, Minkowski solution and its limits, matrix C, identity (A.6) and the integral behind F_j(v_j,v_j)=f_j
2. (numerics) the linear system is integrated numerically on EXACT metrics (Myers-Perry with two spins; ring with two spins of Pomeransky-Sen'kov) at complex k:
   (i)  along a path from the left to the right axis that passes BELOW the branch point w_0: M_0 M_n^{-1} must equal X_0(z_1)^{-1}R_1...R_{n-1}X_n(z_n), i.e. -F_0 C   (nodes);
        for the extremal horizon the factor R_h is replaced by K of Lemma 7
   (ii) from both axes to a point of the cut above w_0:  (Psi^L)^T g^{-1} Psi^R must equal C=diag(-1,1,-1)                                                          (infinity)
   beta_0, beta_n (vanishing at infinity) and eta_j are computed by quadrature from the exact metric, not from the axis solution."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
bad=0
def ok(name,c):
    global bad
    print(('  ok   ' if c else '  FAIL ')+name,flush=True); bad+=not c
def algebra():
    print('1. algebra (exact)')
    r,h,z,k,y=sp.symbols('rho h z k y')                                                  # y^2=(k-z)^2+rho^2; reduce modulo this relation
    red=lambda e:sp.rem(sp.expand(e),y**2-(k-z)**2-r**2,y); dr=lambda e:sp.diff(e,r)+sp.diff(e,y)*r/y; dz=lambda e:sp.diff(e,z)-sp.diff(e,y)*(k-z)/y
    zero=lambda e:sp.simplify(red(sp.numer(sp.together(e))))==0
    m=k-z+y; mm=k-z-y; ok('m_+ m_-=-rho^2, m^2+rho^2=2 y m, d_rho m=2 rho m/(m^2+rho^2), d_z m=-2m^2/(m^2+rho^2)',zero(m*mm+r**2) and zero(m**2+r**2-2*y*m) and zero(dr(m)-2*r*m/(m**2+r**2)) and zero(dz(m)+2*m**2/(m**2+r**2)))
    U,V,s=sp.symbols('U V s'); n=-r**2/s                                                 # involution (gU^T=Ug, gV^T=Vg): V/rho-(rho V-sU)/(s^2+rho^2) is the coefficient for n=-rho^2/s
    ok('involution: g Psi^{-T} solves the system for the other branch',sp.simplify(V/r-(r*V-s*U)/(s**2+r**2)-(r*V-n*U)/(n**2+r**2))==0 and sp.simplify(U/r-(r*U+s*V)/(s**2+r**2)-(r*U+n*V)/(n**2+r**2))==0)
    R,th=sp.symbols('R theta',positive=True); S=U+sp.cos(th)/sp.sin(th)*V; T=sp.cos(th)*U-sp.sin(th)*V; rr=R*sp.sin(th)
    ok('polar form: d_theta Psi=R sin(th)(m S+R T)/(m^2+rho^2) Psi',sp.simplify(R*sp.cos(th)*(rr*U+s*V)-R*sp.sin(th)*(rr*V-s*U)-R*sp.sin(th)*(s*S+R*T))==0)
    # Minkowski: r^2=rho^2+z^2, psi_2=r+k+y for g_22=r+z, psi_1=r-k-y for g_11=r-z
    q=sp.Symbol('q'); d1=lambda e:sp.diff(e,r)+sp.diff(e,y)*r/y+sp.diff(e,q)*r/q; d2=lambda e:sp.diff(e,z)-sp.diff(e,y)*(k-z)/y+sp.diff(e,q)*z/q
    def zero2(e):
        e=sp.expand(sp.numer(sp.together(e))); e=sp.rem(e,y**2-(k-z)**2-r**2,y); return sp.expand(sp.rem(sp.expand(e),q**2-r**2-z**2,q))==0
    for nm,G,ps in (('g_22=r+z, psi=r+k+y',q+z,q+k+y),('g_11=r-z, psi=r-k-y',q-z,q-k-y)):
        u=r*d1(G)/G; v=r*d2(G)/G; ok('Minkowski: '+nm+' solves the system',zero2(d2(ps)-(r*v-m*u)/(2*y*m)*ps) and zero2(d1(ps)-(r*u+m*v)/(2*y*m)*ps))
    e,ph=sp.symbols('epsilon phi',positive=True); yy=sp.I*e*sp.cos(ph); mu=sp.I*e*(1+sp.cos(ph)); rh=e*sp.sin(ph)
    ok('(A.6): (1-rho^2/(y m)) d rho/d phi=eps, -(rho/y) d rho/d phi=i eps sin(phi)',sp.simplify((1-rh**2/(yy*mu))*sp.diff(rh,ph)-e)==0 and sp.simplify(-(rh/yy)*sp.diff(rh,ph)-sp.I*e*sp.sin(ph))==0)
    ok('coefficient of U in dE/dphi is -tan(phi/2)/2; E_0=1+(cos^2(phi/2)-1) omega v^T',sp.simplify(sp.expand_trig((rh/(2*yy*mu)*sp.diff(rh,ph)+sp.sin(ph)/(2*(1+sp.cos(ph))))))==0 and sp.simplify(sp.diff(sp.cos(ph/2)**2,ph)+sp.tan(ph/2)*sp.cos(ph/2)**2)==0)
    ok('integral of 2 sin(phi)/cos^4(phi/2) over [0,pi/2] = 4',sp.simplify(sp.integrate(4*sp.sin(ph/2)/sp.cos(ph/2)**3,(ph,0,sp.pi/2))-4)==0)
C=np.diag([-1.,1,-1])
class MPx:
    """Myers-Perry in Weyl coordinates; complex-step derivatives"""
    def __init__(s,a=.3,b=-.5,m=1.7,ext=False):
        s.ext=ext; m=(abs(a)+abs(b))**2 if ext else m
        s.name='Myers-Perry a1=%s a2=%s %s'%(a,b,'extremal' if ext else 'rho0^2=%s'%m); s.a,s.b,s.m=a,b,m; B=a*a+b*b-m; s.h=B/2; s.L=0. if ext else np.sqrt(B*B-4*a*a*b*b)/2; s.nodes=[-s.L/2,s.L/2]; rp2=-B/2+s.L; xi=np.array([1,a/(rp2+a*a),b/(rp2+b*b)]); s.rod=[np.array([0,0,1.]),xi,np.array([0,1.,0])]
        if ext: s.nodes=[0.]; s.rod=[s.rod[0],s.rod[2]]; s.glue=(np.array([-m*(a*xi[1]+b*xi[2]),m*a,m*b]),xi)               # Lemma 7: K=1-chi xi^T/(2(k-zeta)), chi_i=4J_i/pi=rho_0^2 a_i, chi(xi)=0
    def g(s,rho,z):
        a,b,m=s.a,s.b,s.m; u,w=z+s.L/2,z-s.L/2; rp=np.sqrt(rho**2+u**2); rm=np.sqrt(rho**2+w**2); R=rp+rm; pl=lambda q,t:q+t if t.real>0 else rho**2/(q-t)
        r2=R-s.h; c=(pl(rp,u)+pl(rm,w))/(2*R); si=(pl(rp,-u)+pl(rm,-w))/(2*R); S=r2+a*a*c+b*b*si
        return np.array([[-1+m/S,-m*a*si/S,-m*b*c/S],[-m*a*si/S,(r2+a*a)*si+m*a*a*si*si/S,m*a*b*si*c/S],[-m*b*c/S,m*a*b*si*c/S,(r2+b*b)*c+m*b*b*c*c/S]])
    def UV(s,rho,z):
        h=1e-30; g=s.g(rho+0j,z+0j); gi=np.linalg.inv(g.real); return g.real,rho*s.g(rho+1j*h,z+0j).imag/h@gi,rho*s.g(rho+0j,z+1j*h).imag/h@gi
class Ring:
    """Pomeransky-Sen'kov ring: the metric is given in (x,y); (rho,z)->(x,y) by Newton iteration, derivatives by complex step + chain rule"""
    def __init__(s,la,nu,k=1.):
        s.la,s.nu,s.k=la,nu,k; s.name='ring lambda=%s nu=%s'%(la,nu); yh=s.yh=(-la+np.sqrt(la*la-4*nu))/(2*nu); s.nodes=[s.z(-1.,yh),s.z(1.,yh),s.z(1.,-1.)]
        g=s.gxy(.3,yh*(1-1e-9)); g2=s.gxy(.3,yh*(1-2e-9)); g=2*g-g2; Om=-np.linalg.solve(g[1:,1:],g[0,1:]); s.rod=[np.array([0,0,1.]),np.array([1,Om[0],Om[1]]),np.array([0,0,1.]),np.array([0,1.,0])]; s.last=None
    def G(s,x): return (1-x*x)*(1+s.la*x+s.nu*x*x)
    def rho2(s,x,y): return -4*s.k**4*s.G(x)*s.G(y)/((x-y)**4*(1-s.nu)**2)
    def z(s,x,y): return s.k**2*(1-x*y)*(2+(x+y)*s.la+2*x*y*s.nu)/((x-y)**2*(1-s.nu))
    def gxy(s,x,y):
        la,nu,k,G=s.la,s.nu,s.k,s.G
        H=lambda x,y:1+la**2-nu**2+2*la*nu*(1-x*x)*y+2*x*la*(1-y*y*nu*nu)+x*x*y*y*nu*(1-la**2-nu**2)
        J=2*k**2*(1-x*x)*(1-y*y)*la*np.sqrt(nu)/((x-y)*(1-nu)**2)*(1+la**2-nu**2+2*(x+y)*la*nu-x*y*nu*(1-la**2-nu**2))
        F=lambda x,y:2*k**2/((x-y)**2*(1-nu)**2)*(G(x)*(1-y*y)*(((1-nu)**2-la**2)*(1+nu)+y*la*(1-la**2+2*nu-3*nu**2))+G(y)*(2*la**2+x*la*((1-nu)**2+la**2)+x*x*((1-nu)**2-la**2)*(1+nu)+x**3*la*(1-la**2-3*nu**2+2*nu**3)-x**4*(1-nu)*nu*(-1+la**2+nu**2)))
        Hyx=H(y,x); pre=-2*k*la*np.sqrt((1+nu)**2-la**2)/Hyx; ops=pre*(1-x*x)*y*np.sqrt(nu); oph=pre*(1+y)/(1-la+nu)*(1+la-nu+x*x*y*nu*(1-la-nu)+2*nu*x*(1-y)); h=Hyx/H(x,y); om=[1.,oph,ops]
        M=np.array([[-h*a*b for b in om] for a in om]); M[2,2]+=F(y,x)/Hyx; M[1,1]-=F(x,y)/Hyx; M[1,2]-=J/Hyx; M[2,1]-=J/Hyx; return M
    def xy(s,rho,z,guess):
        x,y=guess; h=1e-30
        for _ in range(60):
            f=np.array([s.rho2(x,y)-rho**2,s.z(x,y)-z]); Jm=np.array([[s.rho2(x+1j*h,y+0j).imag/h,s.rho2(x+0j,y+1j*h).imag/h],[s.z(x+1j*h,y+0j).imag/h,s.z(x+0j,y+1j*h).imag/h]]); d=np.linalg.solve(Jm,f); t=1.
            while not(-1<x-t*d[0]<1 and s.yh<y-t*d[1]<-1): t/=2
            x,y=x-t*d[0],y-t*d[1]
            if max(abs(t*d))<1e-15*(1+abs(y)): break
        return x,y
    def UVxy(s,x,y):
        """g,U,V at (x,y): rho d_rho g and rho d_z g from the chain rule"""
        h=1e-30; g=s.gxy(x+0j,y+0j).real; gx=s.gxy(x+1j*h,y+0j).imag/h; gy=s.gxy(x+0j,y+1j*h).imag/h; rho=np.sqrt(s.rho2(x,y)); rx,ry=s.rho2(x+1j*h,y+0j).imag/h/(2*rho),s.rho2(x+0j,y+1j*h).imag/h/(2*rho); zx,zy=s.z(x+1j*h,y+0j).imag/h,s.z(x+0j,y+1j*h).imag/h
        D=rx*zy-ry*zx; gi=np.linalg.inv(g); return g,rho*(zy*gx-zx*gy)/D@gi,rho*(-ry*gx+rx*gy)/D@gi
GL=np.polynomial.legendre.leggauss(60)
def gauss(f,a,b): x=(a+b)/2+(b-a)/2*GL[0]; return (b-a)/2*sum(w*f(t) for w,t in zip(GL[1],x))
def potentials(met):
    """b_0(z)=-2 int_{-inf}^z omega_0, b_n(z)=2 int_z^inf omega_n (components transverse to v), eta_j=2 int_{I_j} omega_j, all from the exact metric by Gauss-Legendre quadrature"""
    zs,v=met.nodes,met.rod; n=len(zs); e0=np.array([1,1,0.]); en=np.array([1,0,1.])
    import mpmath as mp; mp.mp.dps=40
    if isinstance(met,MPx):                                                                    # 40 digits: g(xi,.) on the horizon suffers from cancellation in double precision
        from check_exact_metrics import MP
        m=MP(repr(met.a),repr(met.b),repr(met.m),met.ext); vv=[[0,0,1],[1,m.a1/(m.rp2+m.a1**2),m.a2/(m.rp2+m.a2**2)],[0,1,0]]; ep=mp.mpf(10)**(-15)
        if met.ext: vv=[vv[0],vv[2]]
        else: met.nodes=zs=[-float(m.ell)/2,float(m.ell)/2]
        def om(j,z): g=m.g(ep,z); w=[mp.fsum(g[i,l]*vv[j][l] for l in range(3)) for i in range(3)]; q=mp.fsum(w[i]*vv[j][i] for i in range(3)); return np.array([float(t/q) for t in w])
        q=lambda j,zf: gauss(lambda t:om(j,zf(mp.mpf(float(t))))/t**2,0,1)
        b0=lambda z:-2*q(0,lambda t:z-(1/t-1))*e0; bn=lambda z:2*q(n,lambda t:z+(1/t-1))*en
        return b0,bn,[None]+[2*gauss(lambda t:om(j,mp.mpf(float(t))),zs[j-1],zs[j]) for j in range(1,n)]
    from ps_ring import funcs                                                                  # ring: in the coordinates (x,y) of the paper; rods x=-1, y=y_h, x=1, y=-1
    _,g,_,z=funcs(mp.mpf(repr(met.la)),mp.mpf(repr(met.nu)),mp.mpf(1)); la,nu=mp.mpf(repr(met.la)),mp.mpf(repr(met.nu)); yh=(-la+mp.sqrt(la*la-4*nu))/(2*nu); ep=mp.mpf(10)**(-16); o=mp.mpf(1)
    pt={0:lambda t,e:(-o+e,t),1:lambda t,e:(t,yh+e),2:lambda t,e:(o-e,t),3:lambda t,e:(t,-o-e)}
    def om(j,t):
        m=g(*pt[j](t,ep)); w=[mp.fsum(m[i,l]*mp.mpf(float(v[j][l])) if j!=1 else m[i,l]*xi[l] for l in range(3)) for i in range(3)]; q=mp.fsum(w[i]*(mp.mpf(float(v[j][i])) if j!=1 else xi[i]) for i in range(3)); dz=mp.diff(lambda s_:z(*pt[j](s_,0)),t); return np.array([float(a_/q*dz) for a_ in w])
    gx=g(mp.mpf('.3'),yh*(1-mp.mpf(10)**(-34))); Lm=mp.matrix([[gx[1,1],gx[1,2]],[gx[1,2],gx[2,2]]]); O=-(Lm**-1)*mp.matrix([gx[0,1],gx[0,2]]); xi=[o,O[0],O[1]]; met.rod[1]=np.array([1,float(O[0]),float(O[1])])
    from scipy.optimize import brentq
    I=lambda j,a_,b_:gauss(lambda t:om(j,mp.mpf(float(t))),float(a_),float(b_))
    b0=lambda zz:-2*I(0,-1,brentq(lambda y:met.z(-1.,y)-zz,met.yh,-1-1e-6))*e0; bn=lambda zz:2*I(3,brentq(lambda x:met.z(x,-1.)-zz,-1+1e-6,1),-1)*en
    return b0,bn,[None,2*I(1,-1,1),2*I(2,met.yh,-1)]
def run(met,kL,kC,L):
    """returns the two residuals (i), (ii); L = radius of the semicircle"""
    from scipy.optimize import brentq
    b0,bn,eta=potentials(met); n=len(met.nodes); zs=met.nodes; v=met.rod; cen=(zs[0]+zs[-1])/2; ea=1e-6; zl,zr=cen-L,cen+L
    X0=lambda z,k:-np.eye(3)+np.outer(b0(z)+(2*(k-z)+1)*np.array([0,0,1.]),v[0]); Xn=lambda z,k:-np.eye(3)+np.outer(bn(z)+(2*(k-z)+1)*np.array([0,1.,0]),v[n])
    def integrate(k,th0,th1,Psi0):
        guess=[None]
        if isinstance(met,Ring): guess=[(-1+1e-9,brentq(lambda y:met.z(-1.,y)-zl,met.yh,-1-1e-6)) if th0>1 else (brentq(lambda x:met.z(x,-1.)-zr,-1+1e-6,1),-1-1e-9)]
        def f(th,p):
            rho,z=L*np.sin(th),L*np.cos(th)+cen
            if isinstance(met,MPx): _,U,V=met.UV(rho,z)
            else: guess[0]=met.xy(rho,z,guess[0]); _,U,V=met.UVxy(*guess[0])
            y=np.sqrt((k-z)**2+rho**2+0j); y=y if y.imag>0 else -y; m=k-z+y
            return ((L*np.cos(th)*(rho*U+m*V)-rho*(rho*V-m*U))/(2*y*m)@p.reshape(3,3)).ravel()
        s=solve_ivp(f,(th0,th1),Psi0.astype(complex).ravel(),method='DOP853',rtol=1e-12,atol=1e-13); return s.y[:,-1].reshape(3,3)
    P=integrate(kL,np.pi-ea,ea,X0(zl,kL)); Mn=np.linalg.solve(Xn(zr,kL),P)                                                      # (i): start with M_0=1
    prod=np.linalg.inv(X0(zs[0],kL))
    if getattr(met,'ext',False): prod=prod@(np.eye(3)-np.outer(*met.glue)/(2*(kL-zs[0])))
    for j in range(1,n): prod=prod@(np.eye(3)+np.outer(eta[j],v[j])/(2*(kL-zs[j])))
    e1=abs(prod@Xn(zs[-1],kL)@Mn-np.eye(3)).max()                                                                                # M_0=(product) M_n
    ths=np.arccos((kC.real-cen)/L); PL=integrate(kC,np.pi-ea,ths+1e-10,X0(zl,kC)); PR=integrate(kC,ea,ths-1e-10,Xn(zr,kC)); rho,z=L*np.sin(ths),L*np.cos(ths)+cen
    g=met.g(rho+0j,z+0j).real if isinstance(met,MPx) else met.gxy(*met.xy(rho,z,(0.,-1.5)))
    Cn=PL.T @ np.linalg.inv(g)@PR; return met.name,e1,abs(Cn-C).max(),Cn,kL,kC,L
def job(a):
    if a=='MP': return run(MPx(),.2+3.5j,.3+.4j,2.0)
    if a=='MPext': return run(MPx(ext=True),.2+3.5j,.3+.4j,2.0)
    m=Ring(*a); s=m.nodes[-1]-m.nodes[0]; c=(m.nodes[-1]+m.nodes[0])/2; return run(m,c+.1*s+2.2j*s,c+.12*s+.3j*s,.9*s)
if __name__=='__main__':
    from multiprocessing import Pool
    algebra(); print('2. numerical integration of the linear system on exact metrics')
    with Pool(4) as pool: res=pool.map(job,['MP','MPext',(.7,.1),(.5,.03)],chunksize=1)
    for name,e1,e2,Cn,kL,kC,L in res:
        print('  %s: path radius %.3f, k=%s below / %s above'%(name,L,np.round(kL,3),np.round(kC,3))); ok('(i) M_0 M_n^{-1}=product over the nodes: %.1e'%e1,e1<1e-6); ok('(ii) (Psi^L)^T g^{-1} Psi^R=diag(-1,1,-1) on the cut: %.1e'%e2,e2<1e-6)
    print('failures',bad)
