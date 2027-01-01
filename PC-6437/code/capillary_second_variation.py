"""Check of the second variation formula (3.5) for the capillary functional with VARIABLE wetting coefficient b,
  F(Omega) = Area(Sigma) + int_{wet part of W} b dA + int_Omega h dV ,   ambient metric psi^4*delta (not flat),
W = surface of revolution r=Rw(z), Sigma_t : z = U(s)+t*G(s)*cos(k*phi), s=r/Rw(z).
Sigma_0 is made critical by the choice of h (h=-H on Sigma) and b (b=-cos(theta) on the contact line).
Compared:  d^2F/dt^2 at t=0 (finite differences of quadratures)  against
  Q = int |grad f|^2 - (|A|^2+Ric(nu,nu)) f^2 + (d_nu h) f^2 + int_{dSigma} [ A_W(nb,nb)/sin - cot*A(eta,eta) + (d_nb b)/sin^2 ] f^2 ,
f = normal speed.  All with respect to the ambient metric."""
import numpy as np, sympy as sp, sys
s,z,r=sp.symbols('s z r',positive=True); t,ph=sp.symbols('t phi',real=True)
Rw=1+sp.Rational(3,10)*z+sp.Rational(1,5)*z**2               # wall
U=sp.Rational(1,5)*s**2-sp.Rational(1,10)*s**4+sp.Rational(1,20)      # base surface z=U(s)
psi=1+sp.Rational(1,10)*r**2-sp.Rational(3,20)*z+sp.Rational(1,20)*r**2*z      # conformal factor (r,z)
b1=sp.Rational(7,10); c1=sp.Rational(2,5)-sp.Rational(3,10)*s**2
L=lambda e,*v: sp.lambdify(v,e,'numpy')
# --- base geometry (axisymmetric), meridian (r(s),z(s)) ---
rs=(s*Rw.subs(z,U)); zs=U; rp=sp.diff(rs,s); zp=sp.diff(zs,s); q=sp.sqrt(rp**2+zp**2)
nr,nz=-zp/q,rp/q                       # upward unit normal (outward from Omega = region below)
k1=(nr.diff(s)*rp+nz.diff(s)*zp)/q**2  # A(e1,e1) for e1=(rp,zp)/q
k2=nr/rs
f=2*sp.log(psi); on=lambda e: e.subs({r:rs,z:zs})
fr,fz=sp.diff(f,r),sp.diff(f,z)
dnf=on(fr)*nr+on(fz)*nz
P=on(psi)
K1=(k1+dnf)/P**2; K2=(k2+dnf)/P**2; Hg=K1+K2; A2=K1**2+K2**2     # w.r.t. ambient metric
frr,frz,fzz=sp.diff(f,r,2),sp.diff(f,r,z),sp.diff(f,z,2); lapf=frr+fr/r+fzz; g2=fr**2+fz**2
Hnn=on(frr)*nr**2+2*on(frz)*nr*nz+on(fzz)*nz**2
Ric=(-(Hnn-dnf**2)-(on(lapf)+on(g2)))/P**4
# --- wall at the contact point s=1 ---
zc=U.subs(s,1); w1=sp.diff(Rw,z); m=sp.sqrt(1+w1**2)
at=lambda e: sp.N(e.subs({s:1}))
tw=(w1/m,1/m)                         # tangent of wall upward = nb (outward conormal of wet region)
Nw=(-1/m,w1/m)                        # unit normal of wall into X (towards the axis)
kw=(sp.diff(Nw[0],z)*w1+sp.diff(Nw[1],z))/m**2    # A_W^N(nb,nb) flat
AWg=((kw+(fr*Nw[0]+fz*Nw[1]).subs(r,Rw))/psi.subs(r,Rw)**2).subs(z,zc)
eta=(rp/q,zp/q)
cosT=sp.N((tw[0].subs(z,zc)*eta[0]+tw[1].subs(z,zc)*eta[1]).subs(s,1))      # cos(theta)=<nb,eta>
sinT=sp.sqrt(1-cosT**2)
bz=-cosT+b1*(z-zc)
dnb=b1*tw[1].subs(z,zc)/P.subs(s,1)**2
brk=sp.N(AWg/sinT-cosT/sinT*K1.subs(s,1)+dnb/sinT**2)
# h as a function of (s,z)
Hs=sp.lambdify(s,Hg,'numpy'); c1f=L(c1,s); Uf=L(U,s); Rf=L(Rw,z); Rpf=L(w1,z); psif=L(psi,r,z); bf=L(bz,z)
# d_nu h on Sigma: h(sig,z), sig=r/Rw(z):  dh=-H'(s) dsig + c1 (dz-U' dsig)
dsr=1/Rw.subs(z,U); dsz=-rs*w1.subs(z,U)/Rw.subs(z,U)**2
ds_n=nr*dsr+nz*dsz
dnh=(-sp.diff(Hg,s)*ds_n+c1*(nz-sp.diff(U,s)*ds_n))/P**2
def run(k,Gs,ns=80,nph=48,nz_=30,dt=2e-2):
    xs,wx=np.polynomial.legendre.leggauss(ns); xs=(xs+1)/2; wx=wx/2
    xz,wz=np.polynomial.legendre.leggauss(nz_); xz=(xz+1)/2; wz=wz/2
    phi=2*np.pi*np.arange(nph)/nph; dphi=2*np.pi/nph; C=np.cos(k*phi); S=-k*np.sin(k*phi)
    G=L(Gs,s); Gp=L(sp.diff(Gs,s),s); Up=L(sp.diff(U,s),s)
    Hv=Hs(xs); zb=-0.3
    def F(t):
        sg=xs[:,None]; Z=Uf(sg)+t*G(sg)*C; Zs=Up(sg)+t*Gp(sg)*C; Zp=t*G(sg)*S
        R=Rf(Z); Rp=Rpf(Z); rr=sg*R; r_s=R+sg*Rp*Zs; r_p=sg*Rp*Zp
        E=r_s**2+Zs**2; Fm=r_s*r_p+Zs*Zp; Gm=r_p**2+Zp**2+rr**2
        area=np.sum(wx[:,None]*np.sqrt(E*Gm-Fm**2)*psif(rr,Z)**4)*dphi
        Z1=Uf(1.0)+t*float(Gs.subs(s,1))*C
        zz=zb+(Z1[:,None]-zb)*xz; RR=Rf(zz)
        wet=np.sum((Z1[:,None]-zb)*wz*bf(zz)*psif(RR,zz)**4*RR*np.sqrt(1+Rpf(zz)**2))*dphi
        ZZ=zb+(Z[:,:,None]-zb)*xz; s3=sg[:,:,None]; R3=Rf(ZZ)
        h=-Hv[:,None,None]+c1f(s3)*(ZZ-Uf(s3))
        vol=np.sum(wx[:,None,None]*(Z[:,:,None]-zb)*wz*h*psif(s3*R3,ZZ)**6*s3*R3**2)*dphi
        return area+wet+vol
    F0=F(0.0); d1=(F(dt)-F(-dt))/(2*dt)
    D=lambda e:(F(e)-2*F0+F(-e))/e**2
    a,b_,c=D(dt),D(dt/2),D(dt/4); r1=(4*b_-a)/3; r2=(4*c-b_)/3; d2=(16*r2-r1)/15
    d1r=(4*(F(dt/2)-F(-dt/2))/dt-d1)/3
    # formula; normal speed f = psi^2 * <dX/dt,nu_delta>, dX/dt=(s Rw'(z) G, G) cos(k phi)
    sp_=P**2*(s*w1.subs(z,U)*Gs*nr+Gs*nz)
    fs=L(sp_,s)(xs); fps=L(sp.diff(sp_,s),s)(xs); qv=L(q,s)(xs); rv=L(rs,s)(xs); Pv=L(P,s)(xs)
    c0=np.pi if k>0 else 2*np.pi; s0=np.pi if k>0 else 0.0
    dA=Pv**4*qv*rv
    I=np.sum(wx*dA*((fps/qv)**2*c0+(k*fs/rv)**2*s0)/Pv**4)
    I+=np.sum(wx*dA*c0*fs**2*(-L(A2,s)(xs)-L(Ric,s)(xs)+L(dnh,s)(xs)))
    f1=float(sp.N(sp_.subs(s,1))); dl=float(sp.N((P**2*rs).subs(s,1)))
    I+=float(brk)*f1**2*dl*c0
    return d1r,d2,I
# identity (3.6): A_W(nb,nb)/sin - cot*A(eta,eta) = k_g + H_W/sin - cot*H_Sigma  (ambient metric)
kphi=((Nw[0]/Rw+(fr*Nw[0]+fz*Nw[1]).subs(r,Rw))/psi.subs(r,Rw)**2).subs(z,zc)          # A_W^N(e,e), e = direction of the contact circle
kg=((eta[0]/rs+on(fr)*eta[0]+on(fz)*eta[1])/P**2).subs(s,1)                        # geodesic curvature of the contact circle in Sigma
lhs=sp.N(AWg/sinT-cosT/sinT*K1.subs(s,1)); rhs=sp.N(kg+(AWg+kphi)/sinT-cosT/sinT*(K1+K2).subs(s,1))
print("identity (3.6): lhs=",sp.N(lhs,12)," rhs=",sp.N(rhs,12))
print("contact angle theta (deg):",float(sp.acos(cosT))*180/np.pi," boundary bracket:",float(brk))
for k,Gs in [(0,1+s**2/3),(1,s*(1-s**2/4)),(2,s**2*(1+s**2/2)),(3,s**3)]:
    d1,d2,Q=run(k,Gs); print(f"k={k}: dF/dt={d1:.2e}  d2F/dt2={d2:.8f}  formula Q={Q:.8f}  rel.diff={(d2-Q)/abs(Q):.1e}")
