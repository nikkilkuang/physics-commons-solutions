#!/usr/bin/env python3
"""End-to-end numerical experiment for Theorem 1 (not used in the proof): the ring pulse itself.
The remainder system (6.5)-(6.7) is evolved for the kick beta = beta_delta(v) exp(-(x-x0)^2/l^2) on the past light cones of the point p, for
  M=0, p = centre of AdS (then U_0=0, c=sin x, background u_b=0, static slice), or
  M>0, p at r=r_p (background = light cones of p in Schwarzschild-AdS in Bondi form, Lemma 7.1).
Discretisation: Chebyshev in xi=z/(z+L) on [0,Z], 8th-order finite differences in x, RK4 in v; unknown = deviation from u_b.
Output at v=2 delta: (a) deviation from "background + mass aspect psi^2/2" [(6.10)]; (b) outgoing expansion of the deformed sphere (7.13)
in all directions: closed formula (7.14) for the background plus the change of (7.16) caused by the pulse, computed from the evolved metric.
Usage: ring_pulse.py 0 0 l delta1 [...]   |   ring_pulse.py M r_p l vth0 delta1 [...]"""
import sys, warnings, numpy as np
warnings.filterwarnings("ignore",category=RuntimeWarning)      # removable singularities inside np.where
from scipy.integrate import quad
import sympy as sp
s_=sp.symbols('s'); e_=sp.exp(-1/(s_*(1-s_))); raw=[sp.lambdify(s_,sp.diff(e_,s_,k),'numpy') for k in range(3)]
safe=lambda f,x: float(f(x)) if 1e-3<x<1-1e-3 else 0.0
A0=np.sqrt(0.5/quad(lambda x:safe(raw[2],x)**2,0,1,limit=400,epsabs=1e-14,epsrel=1e-12)[0]); bp=[lambda x,k=k:A0*safe(raw[k],x) for k in range(3)]
gx,gw=np.polynomial.legendre.leggauss(48); gx=(gx+1)/2; gw=gw/2
def bary(nodes,w,pts):
    d=pts[:,None]-nodes[None,:]; hit=np.abs(d)<1e-14; d[hit]=1; q=w/d; q=q/q.sum(1,keepdims=True); r=hit.any(1); q[r]=hit[r]*1.0; return q
class Grid:
    def __init__(g,Z,Nz,L,x):
        k=np.arange(Nz+1); th=np.pi*k/Nz; X=Z/(Z+L); xi=X*(1-np.cos(th))/2; w=(-1.0)**k; w[0]/=2; w[-1]/=2
        g.z=L*xi/(1-xi); g.x=x; dxi=xi[:,None]-xi[None,:]; np.fill_diagonal(dxi,1); D=(w[None,:]/w[:,None])/dxi; np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1))
        g.Dz=((1-xi)**2/L)[:,None]*D; to=lambda z:z/(z+L)
        gq,wq=np.polynomial.legendre.leggauss(64); gq=(gq+1)/2; wq=wq/2; eta=np.log1p(g.z/L); g.I={a:np.zeros((Nz+1,Nz+1)) for a in range(6)}      # I_a = z^(-a-1) int_0^z z'^a phi dz', z'=L(e^eta-1)
        for t_,w_ in zip(gq,wq):
            e=eta*t_; zq=L*np.expm1(e); m_=bary(xi,w,to(zq)); zi=np.where(g.z>0,g.z,1.0)
            for a in g.I: g.I[a]+=np.where(g.z>0,w_*eta*L*np.exp(e)*(zq/zi)**a/zi,w_)[:,None]*m_
        for a in g.I: g.I[a][0]=0; g.I[a][0,0]=1/(a+1)
        g.ev=lambda f,zz,ix:np.array([bary(xi,w,np.array([to(zz[i])]))[0]@f[:,ix[i]] for i in range(len(zz))])
        n=len(x); h=x[1]-x[0]; Dx=np.zeros((n,n)); off=np.arange(-4,5)
        for i in range(n):
            j0=min(max(i-4,0),n-9); o=np.arange(j0,j0+9)-i; A=np.vander(o.astype(float),9,increasing=True).T; r=np.zeros(9); r[1]=1; Dx[i,j0:j0+9]=np.linalg.solve(A,r)/h
        g.Dx=Dx.T; g.Z=g.z[:,None]
e1=lambda w: np.where(np.abs(w)<1e-5,1+w/2+w*w/6,np.expm1(w)/np.where(w==0,1,w))
def e2(w): sm=np.abs(w)<1e-2; ww=np.where(sm,1.0,w); return np.where(sm,.5+w/6+w*w/24+w**3/120+w**4/720,(np.expm1(ww)-ww)/ww**2)
def geom(g,co,b0,b1,u):
    Y,N,m=u; dx=lambda a:a @ g.Dx; dz=lambda a:g.Dz@a; I=lambda k,a:g.I[k]@a; z=g.Z; tau,KK,U0=co['tau'],co['K'],co['U0']; dt=lambda a:dx(a)+tau*a
    b0x,b1x=dx(b0),dx(b1); em=np.exp(-2*b0); q=I(1,Y); A=q+Y; Bz=b1+z**2*A; Ax=dx(A); qx=dx(q); c2=-I(1,Bz*Bz); chi=z**2*c2
    ph=b1*Ax+b1x*A+z**2*A*Ax; Xi=-2*I(3,ph); X=-b1*b1x+z**2*Xi; P=2*(b1x-2*b0x*b1+2*tau*b1); om=chi-2*z*b1-2*z**3*q; omz=z*c2-2*b1-2*z**2*q
    E0=np.exp(om); E=em*E0; E1=omz*e1(om); E2=c2-2*z*q+omz**2*e2(om)
    R=-2*Ax+4*b0x*A-4*tau*A+4*z*(b1x*A+b1*qx)+4*z**3*qx*A+2*z*Xi-2*z*ph; NN=N+z*I(0,R); W=P+z*NN; V=P*I(1,E)+z*I(2,E*NN)
    Uz=z*E*W; Bzz=2*z*A+z**2*dz(A); Ez=E*(-z*Bz**2-2*Bz); Vz=P*I(2,Ez)+I(2,E*NN)+z*I(3,Ez*NN+E*R); V1=I(0,Vz); EW2=.25*E*W*W
    f2=-1.5*b1**2+em*(KK+dx(b0x)+3*tau*b0x-2*b0x**2); chh=-2*b1*I(3,A)-z**2*I(5,A*A); F1=-(co['U1']+tau*U0)
    Q0=4*b0x**2-6*tau*b0x-2*dx(b0x)-2*KK; Q1=8*b0x*b1x-6*tau*b1x-2*dx(b1x)
    Q2=4*b1x**2+8*z*qx*b0x+8*z**2*qx*b1x+4*z**4*qx**2-2*(b0x+z*b1x+z**3*qx)*X-6*z*tau*qx-2*z*dx(qx)+.5*z**2*X*X+tau*X+dx(X)
    G0=-3*(chh+c2**2*e2(chi))+dt(V1-.5*Vz)+EW2+.5*em*(E0*Q2+E1*Q1+E2*Q0); G=I(0,G0); F=1+F1*z+f2*z**2-2*m*z**3+z**4*G
    return dict(b0x=b0x,b1x=b1x,em=em,q=q,A=A,Bz=Bz,Yx=dx(Y),qx=qx,chi=chi,X=X,E=E,V=V,Vz=Vz,G=G,G0=G0,F=F,EW2=EW2,f2=f2,F1=F1,B=b0+z*b1+z**3*q,U=U0+z**2*V)
def rhs(g,co,b0,b1,b1d,u):
    """right sides of (6.5)/2, (6.6), (6.7), the term (d_v b1)^2 removed (it is integrated separately)"""
    Y,N,m=u; dx=lambda a:a @ g.Dx; dz=lambda a:g.Dz@a; z=g.Z; T,K,U0,U1,U2,K1,K2=[co[k] for k in ('tau','K','U0','U1','U2','K1','K2')]; o=geom(g,co,b0,b1,u)
    A,Bz,V,Vz,a1,p1,em,qx,X=[o[k] for k in ('A','Bz','V','Vz','b0x','b1x','em','qx','X')]; dt=lambda a:dx(a)+T*a
    r=o['F']*dz(A)+2*o['F1']*A-2*U0*o['Yx']+2*z*A*(o['f2']-2*m*z+z**2*o['G'])+Bz*(-2*m+z*(o['G']+o['G0']))-a1*Vz-(p1+z**2*qx)*(2*V+z*Vz)\
      -2*z**2*o['Yx']*V-Bz*dt(V)-.5*(dx(Vz)-T*Vz)+o['EW2']+o['E']*(.25*z**2*X*X-.5*T*X+.5*dx(X))
    q0=o['q'][0]; p=b1; a2=dx(a1); a3=dx(a2); a4=dx(a3); p2=dx(p1); p3=dx(p2); d0=b1d; d1=dx(d0); d2=dx(d1)
    LN=p*d1-3*p1*d0+p*p*(U2+T*U1-(T*T+K)*U0)+U0*(p*p2-T*p*p1-3*p1*p1)+6*(T-a1)*p**3+9*p*p*p1+em*p*(6*T*T*a1+12*T*a1**2-6*T*a2+10*K*a1-2*K1-8*a1**3+12*a1*a2-2*a3)
    Nv=-2*dx(m)-U0*dx(N)-(2*U1+T*U0)*N-6*(dx(q0)+2*(T-a1)*q0)+LN
    l2=.5*d2+(1.5*T-2*a1)*d1-(K+3*T*a1-2*a1**2+a2)*d0+U0*(.5*p3+(1.75*T-2*a1)*p2+(.25*T*T-4*T*a1-1.5*K+2*a1**2-a2)*p1+(-T**3-.5*T*T*a1-1.5*T*K+T*a1**2-.5*T*a2+K*a1)*p)\
       +U1*(1.25*p2+(2.75*T-3*a1)*p1+(T*T-2.5*T*a1-.5*K+a1**2-.5*a2)*p)+U2*(p1+(T-a1)*p)-2*p*p*(T*T+T*a1+K-a1**2+a2)+p*(.25*T*p1-.5*a1*p1+.25*p2)-.25*p1**2
    l4=-.75*T**3*a1-3*T*T*a1**2+.75*T*T*a2-.25*T*K*a1-.25*T*K1-7*T*a1**3+7.5*T*a1*a2-T*a3-6.5*K*a1**2+2*K*a2+2.25*K1*a1-.25*K2+4*a1**4-9*a1**2*a2+2.5*a1*a3+1.5*a2**2-.25*a4
    s2=U0*p1+.5*(U1+T*U0)*p
    mv=-U0*dx(m)-1.5*(U1+T*U0)*m-3*p*q0-.25*em*(dx(N)+(T-2*a1)*N)+2*d0*s2+s2**2+1.5*p**4+em*l2+em**2*l4
    return [r/2,Nv,mv]
def background_AdS(x,z,Z=None):
    co=dict(tau=np.cos(x)/np.sin(x),K=np.ones_like(x),U0=0*x,sig=0*x); zero=np.zeros((len(z),len(x)))
    return co,[zero,0*x,0*x],(lambda vt:vt),(lambda vt,r:1/np.tan(r)),(lambda x_:x_)
gl,wl=np.polynomial.legendre.leggauss(48); gl=(gl+1)/2; wl=wl/2
class Cone:
    """past light cone of p (r=r_p) in Schwarzschild-AdS in terms of z_s=1/r and the momentum J, formulas (7.2)-(7.5)"""
    def __init__(k,M,rp): k.M=M; k.zp=1/rp; k.F=lambda z:1+z*z-2*M*z**3; k.Fp=k.F(k.zp); k.fp=k.Fp*rp**2; k.J=k.x=None
    def ints(k,zs,J):
        zs,J=np.broadcast_arrays(zs,J); L=k.zp-zs; th=0*(zs*J); thJ=0*th; s=0*th
        for a,w in zip(gl,wl): F=k.F(zs+a*L); R=1-J*J*F; r=np.sqrt(R); th=th+w*L/r; thJ=thJ+w*L/(R*r); s=s+w*L/(F*r)
        return J*th,thJ,s
    def xJ(k,J): return (1-J*J)*k.ints(0.0,J)[1]                      # dx/dJ on scri
    def xof(k,J): return sum(w*J*k.xJ(a*J) for a,w in zip(gl,wl))
    def setx(k,x):
        J=np.full_like(x,.3/np.sqrt(k.Fp))
        for _ in range(60): J=np.clip(J-(k.xof(J)-x)/k.xJ(J),1e-6,.98/np.sqrt(k.Fp))
        assert np.abs(k.xof(J)-x).max()<1e-11,"band leaves the range of directions vth<pi/2"; k.J,k.x=J,x; k.xj=k.xJ(J); k.c=np.sqrt(1-J*J)*np.sin(k.ints(0.0,J)[0])
    def zB(k,zs): th,thJ,s=k.ints(zs,k.J); R=np.sqrt(1-k.J**2*k.F(zs)); return zs*np.sqrt(k.c*k.xj/(thJ*np.sin(th)*R)),.5*np.log(k.c*thJ*R/(k.xj*np.sin(th))),s,thJ,R
def bisect(f,lo,hi,target,inc):
    for _ in range(70): mid=(lo+hi)/2; up=(f(mid)<target)==inc; lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    return (lo+hi)/2
def background_SAdS(k,g):
    x,Dx=g.x,g.Dx; J=k.J; U0=-J; tau=(k.c@Dx)/k.c; KK=-(k.c@Dx@Dx)/k.c; sig=.5*(U0@Dx-tau*U0); P=2*(sig@Dx+2*tau*sig)
    K=64; zc=.4*k.zp*np.exp(2j*np.pi*np.arange(K)/K)[:,None]; z,B,s,thJ,R=k.zB(zc); fr=np.fft.fftfreq(K,1/K)[:,None]; zzs=np.fft.ifft(1j*fr*np.fft.fft(z,axis=0),axis=0)/(1j*zc)
    F_=k.F(zc); ech=z**2/(zc**2*R*zzs); sx=J*thJ/k.xj+(z@Dx)/(F_*R*zzs); U=-sx*k.xj**2*F_/(thJ*R)**2; Fb=(z**2*F_/zc**2+np.exp(2*B)*U*U)/ech
    co_=lambda f,n:np.real(np.mean(f*zzs*zc/z**(n+1),axis=0)); N=3*co_(U,3)+2*sig*P; m=-.5*co_(Fb,3)
    chk=[np.abs(co_(B,0)).max(),np.abs(co_(B,1)-sig).max(),np.abs(co_(B,2)).max(),np.abs(co_(U,0)-U0).max(),np.abs(co_(U,1)).max(),np.abs(co_(U,2)-P/2).max(),np.abs(co_(Fb,1)+U0@Dx+tau*U0).max()]
    sig=co_(B,1); q=(B-sig*z)/z**3; zt=g.z;      # sigma_0 from the expansion (spectrally accurate; agrees with (U0'-tau U0)/2, see chk)
    Q=np.zeros((len(zt),len(x))); rmin=np.abs(z).min(); small=zt<.45*rmin
    for i in np.where(small)[0]: Q[i]=np.real(np.mean(q*zzs*zc/(z-zt[i]),axis=0))
    Y=2*Q; sm=np.where(small)[0]
    for i in sm: Y[i]=np.real(np.mean((2*q*1.0)*zzs*zc/(z-zt[i])+zt[i]*q*zzs*zc/(z-zt[i])**2,axis=0))        # 2q+z q_z by Cauchy's formula
    zl=zt[~small][:,None]*np.ones(len(x)); zs=bisect(lambda a:k.zB(a)[0],np.zeros_like(zl),np.full_like(zl,k.zp*(1-1e-13)),zl,True); _,Bl,_,thJ,R=k.zB(zs)
    th=k.ints(zs,J)[0]; dt_=-J/R; dtJ=-1/R**3; dR=-J*J*(2*zs-6*k.M*zs**2)/(2*R**2)                        # d/dz_s of theta, theta_J, log R
    dlz=1/zs-.5*(dtJ/thJ+dt_/np.tan(th)+dR); dB=.5*(dtJ/thJ+dR-dt_/np.tan(th)); Bz=dB/(zl*dlz)
    Y[~small]=(Bz-sig)/zl**2-(Bl-sig*zl)/zl**3
    return dict(tau=tau,K=KK,U0=U0,sig=sig),[Y,N,m],max(chk)
def evolve(g,co,ub,psi,delta,vend,nst):
    sig=co['sig']; pd=psi @ g.Dx; H=vend/nst; r0=rhs(g,co,0*sig,sig,0*sig,ub); w=[0*a for a in ub]
    def kick(v): b=[delta**(1.5-k)*bp[k](v/delta) for k in range(3)]; return b[0]*psi,b[1]*psi+co['U0']*b[0]*pd+sig,b[2]*psi+co['U0']*b[1]*pd
    fine=np.linspace(0,vend,2*nst+1); mp_=[0*sig]; q5=np.array([-0.9061798459386640,-0.5384693101056831,0,0.5384693101056831,0.9061798459386640]); w5=np.array([.2369268850561891,.4786286704993665,.5688888888888889,.4786286704993665,.2369268850561891])
    for i in range(2*nst): a,b=fine[i],fine[i+1]; mp_.append(mp_[-1]+(b-a)/2*sum(w5[j]*kick((a+b)/2+(b-a)/2*q5[j])[2]**2 for j in range(5)))
    def f(i,w): u=[ub[0]+w[0],ub[1]+w[1],ub[2]+w[2]+mp_[i]]; r=rhs(g,co,*kick(fine[i]),u); return [a-b for a,b in zip(r,r0)]
    for n in range(nst):
        k1=f(2*n,w); k2=f(2*n+1,[a+H/2*b for a,b in zip(w,k1)]); k3=f(2*n+1,[a+H/2*b for a,b in zip(w,k2)]); k4=f(2*n+2,[a+H*b for a,b in zip(w,k3)])
        w=[a+H/6*(p+2*q+2*r+s) for a,p,q,r,s in zip(w,k1,k2,k3,k4)]
    return [ub[0]+w[0],ub[1]+w[1],ub[2]+w[2]+mp_[-1]],w,mp_[-1]
def sphere(vt0,lp):
    """phi_0 of (7.12): H'(u)=(15/16)(1-u^2)^2 on |u|<1, ring centre vth0, half width lp;  returns grid, phi_0, phi_0'"""
    v=np.linspace(1e-3,np.pi-1e-3,40001); u=np.clip((v-vt0)/lp,-1,1); H=.5+(15/16)*(u-2*u**3/3+u**5/5); f=(2*(1-np.cos(v))-4*H)/np.sin(v)
    ph=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(v))]); return v,ph-np.interp(vt0,v,ph),f
def polar_jets(M,rp,s,v):
    """J1,J2,f at distance s from p in the direction v (all directions; geodesic equation by RK4, J1 by complex step)"""
    if M==0: return np.sin(s),np.sin(s)*np.sin(v),1/np.cos(s)**2
    F=lambda z:1+z*z-2*M*z**3; h=1e-30; vv=v+1j*h; J=np.sin(vv)/np.sqrt(F(1/rp)); y=[1/rp+0*vv,0*vv,-np.cos(vv)]; H=s/24
    rh=lambda y:[y[2]*F(y[0]),J*F(y[0]),-.5*J*J*(2*y[0]-6*M*y[0]**2)*F(y[0])]
    for _ in range(24): k1=rh(y);k2=rh([a+H/2*b for a,b in zip(y,k1)]);k3=rh([a+H/2*b for a,b in zip(y,k2)]);k4=rh([a+H*b for a,b in zip(y,k3)]); y=[a+H/6*(p+2*q+2*r+w) for a,p,q,r,w in zip(y,k1,k2,k3,k4)]
    z=y[0].real; Fz=F(z); return np.sqrt((y[0].imag/h)**2/Fz**2+(y[1].imag/h)**2/Fz),np.sin(y[1].real)/np.sqrt(Fz),Fz/z**2
def theta_background(M,rp,v,r,rv):
    """(7.14) for S={s=r(vth)} on a cone of the background; returns r*theta_+, r*theta_-"""
    e=1e-4*r; J1,J2,f=polar_jets(M,rp,r,v); a=polar_jets(M,rp,r+e,v); b=polar_jets(M,rp,r-e,v); ls=lambda i:(np.log(a[i])-np.log(b[i]))/(2*e); ev=1e-5
    lfv=(np.log(polar_jets(M,rp,r,v+ev)[2])-np.log(polar_jets(M,rp,r,v-ev)[2]))/(2*ev); g=rv**2/J1**2; mu=ls(0)+ls(1)
    return r*(.5*(1+g)*mu-np.gradient(J2/J1*rv,v)/(J1*J2)+.5*(1-g)*ls(2)-rv/J1**2*lfv),-r*(mu+ls(2))
def theta_plus(x,Dx,tau,zeta,chi,B,U,F):
    """(7.16) along S={z=zeta(x)}; chi,B,U,F are the values on S; Dx = differentiation matrix along x"""
    E=np.exp(chi-2*B); zp=zeta@Dx; lam=U+E*zp; al=-.5*F+.5*E*zp**2; return lam@Dx+tau*lam-2*al/zeta
if __name__=='__main__':
    M,rp,l=map(float,sys.argv[1:4]); dl=[float(t) for t in sys.argv[4+(M>0):]]
    if M==0: vt0=x0=1.4; Nx=109; Z,Nz,L=170.,64,12.; x=np.linspace(x0-4.5*l,x0+4.5*l,Nx); g=Grid(Z,Nz,L,x); co,ub,_,_,_=background_AdS(x,g.z); fp=1.; xv=1+0*x; vt=x; k=None
    else:
        k=Cone(M,rp); vt0=float(sys.argv[4]); x0=k.xof(np.array([np.sin(vt0)/np.sqrt(k.Fp)]))[0]; Nx=109; x=np.linspace(x0-4.5*l,x0+4.5*l,Nx); k.setx(x); vt=np.arcsin(k.J*np.sqrt(k.Fp)); xv=k.xj*np.cos(vt)/np.sqrt(k.Fp); fp=k.fp
    mid=Nx//2; c_=np.sin(x) if M==0 else k.c; g2=c_*xv/(fp*np.sin(vt)); lp=.7*l/xv[mid]; rho=.7*g2[mid]*lp*np.sin(vt0)/3.75; vf,ph,dph=sphere(vt0,lp); r=rho*np.exp(np.interp(vt,vf,ph))
    if M==0: ze=1/np.tan(r)
    else:
        zs=bisect(lambda a:k.zB(a)[2],np.zeros(Nx),np.full(Nx,k.zp*(1-1e-15)),r,False); ze=k.zB(zs)[0]; Z=1.08*ze.max(); g=Grid(Z,90,3*x0,x); co,ub,chk=background_SAdS(k,g)
    for a,n in (('U1','U0'),('U2','U1'),('K1','K'),('K2','K1')): co[a]=co[n]@g.Dx
    assert x[0]>0 and ze.max()<Z; psi=np.exp(-((x-x0)/l)**2); gb=geom(g,co,0*x,co['sig'],ub); ix=np.arange(Nx); val=lambda f,n=0:g.ev(f/(1+g.Z)**n,ze,ix)*(1+ze)**n; r0=rhs(g,co,0*x,co['sig'],0*x,ub)
    print(f'M={M}, r_p={rp}: ring at vth0={vt0}, width l={l} (x0={x0:.4f}); sphere rho_*={rho:.3e}, z on S in the band [{ze.min():.1f},{ze.max():.1f}], grid z<={Z:.0f}; U0(x0)={co["U0"][mid]:.4f}, sigma0(x0)={co["sig"][mid]:.4f}')
    if M: print(f'  background: expansion coefficients at scri vs. prediction: {chk:.1e}; stationarity residuals of (6.5)-(6.7) for u_b: {np.abs(r0[0]/(1+g.Z)).max():.1e} {np.abs(r0[1]).max():.1e} {np.abs(r0[2]).max():.1e}')
    tp=lambda q:r*theta_plus(x,g.Dx,co['tau'],ze,val(q['chi']),val(q['B']),val(q['U'],3),val(q['F'],3)); th0=tp(gb)
    rf=rho*np.exp(ph); tb,tm=theta_background(M,rp,vf,rf,rf*dph); ring=np.abs(vf-vt0)<lp; xf=np.interp(vf,vt,x); band=(vf>vt[4])&(vf<vt[-5])
    print(f'  background alone, all directions: max r*theta_+ outside the ring {tb[~ring].max():.4f}, inside the ring {tb[ring].max():.2f}; max r*theta_- = {tm.max():.4f}')
    for delta in dl:
        res=[]
        for nst in ((60,) if delta!=dl[-1] else (60,120)):                  # for the last delta: time-step check
            u,w,mp_=evolve(g,co,ub,psi,delta,2*delta,nst); o=geom(g,co,0*x,co['sig'],u); dth=tp(o)-th0; res.append(dth)
        tot=tb+np.where(band,np.interp(xf,x,dth),0)          # background by (7.14) + change of theta_+ caused by the pulse
        n=1+g.Z; dev=[np.abs(o['chi']-gb['chi']).max(),np.abs((o['U']-gb['U'])/n).max(),np.abs(o['B']-gb['B']).max(),np.abs((o['F']-gb['F']+psi**2*g.Z**3)/n**2).max()]
        print(f'  delta={delta:.1e}: |chi-chi_b|<={dev[0]:.1e}, |U-U_b|/(1+z)<={dev[1]:.1e}, |B-B_b|<={dev[2]:.1e}, |F-F_b+psi^2z^3|/(1+z)^2<={dev[3]:.1e};  PULSE: max r*theta_+ over ALL directions = {tot.max():.4f}, inside the ring {tot[ring].max():.3f}; change of r*theta_+ = -r psi^2 zeta^2 + {np.abs(dth+r*(psi*ze)**2)[4:-4].max():.1e}')
        if len(res)>1: print(f'      time-step check (60 vs 120 steps): max change of r*theta_+ = {np.abs(res[1]-res[0])[4:-4].max():.1e} (values up to {np.abs(res[1]).max():.0f})')
