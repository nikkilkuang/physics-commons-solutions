#!/usr/bin/env python3
"""Section 7: past light cones of a static observer at p=(r_p, axis) in Schwarzschild-AdS, in Bondi form (6.1).
Optical metric g_o=dz^2/F^2+(dth^2+sin^2 th dph^2)/F, F=1+z^2-2Mz^3, z=1/r.  Geodesic from p with angle vth to the outward radial direction:
J=sin(vth)/sqrt(F_p), theta=J int dz/sqrt(1-J^2F), s=int dz/(F sqrt(1-J^2F)), J2=sin(theta)/sqrt F, J1=theta_J sqrt((1-J^2F)/F) dJ/dvth.
Checks: (1) near scri  chi,B->0, U->U0=-J, B=z sigma0+O(z^3), F_b=1+F1 z+f2 z^2+O(z^3) with the constants predicted by (6.4);
(2) near the vertex: exp(chi_b), exp(2B_b), U_b/z, F_b/z^2 have finite limits;
(3) the deformed sphere s=rho_* exp(phi0) with a ring of mass aspect is trapped: max over all directions of rho*theta_+ < 0."""
import numpy as np
M,rp=1.0,10.0; zp=1/rp; Fz=lambda z:1+z*z-2*M*z**3; Fp=Fz(zp)
gx,gw=np.polynomial.legendre.leggauss(60)
def integ(h,a,b): u=(b-a)/2*gx+(a+b)/2; return (b-a)/2*np.sum(gw*h(u))
def geo(zs,vt):
    J=np.sin(vt)/np.sqrt(Fp); th=J*integ(lambda u:(1-J*J*Fz(u))**-.5,zs,zp); s=integ(lambda u:1/(Fz(u)*np.sqrt(1-J*J*Fz(u))),zs,zp)
    thJ=integ(lambda u:(1-J*J*Fz(u))**-1.5,zs,zp); Jv=np.cos(vt)/np.sqrt(Fp); F=Fz(zs)
    return J,th,s,thJ*np.sqrt((1-J*J*F)/F)*Jv,np.sin(th)/np.sqrt(F),thJ*Jv
def bdry(vt):
    J,th,s,_,_,Th=geo(0.0,vt); return J,(1-J*J)*Th,np.sqrt(1-J*J)*np.sin(th)          # J, dx/dvth, c
def zB(zs,vt): J,th,s,J1,J2,_=geo(zs,vt); _,xv,c=bdry(vt); return zs*np.sqrt(c*xv/(Fz(zs)*J1*J2))
h=1e-30; D=lambda f,a: np.imag(f(a+1j*h))/h                                                  # complex step
def D2(f,a,e=1e-4): return (D(f,a+e)-D(f,a-e))/(2*e)
def fields(zs,vt):
    J,th,s,J1,J2,_=geo(zs,vt); _,xv,c=bdry(vt); f=Fz(zs)/zs**2; Z=zB(zs,vt)
    Zz=D(lambda a:zB(a,vt),zs); Zv=D(lambda a:zB(zs,a),vt); sz=D(lambda a:geo(a,vt)[2],zs); sv=D(lambda a:geo(zs,a)[2],vt)
    ech=-Z*Z*f*sz/Zz; e2B=c*J1/(xv*J2); U=-(sv-sz*Zv/Zz)/xv*(xv/J1)**2; Fb=(Z*Z*f+e2B*U*U)/ech
    return Z,np.log(ech),.5*np.log(e2B),U,Fb
vt=0.5; J,xv,c=bdry(vt); dx=lambda f:(lambda a: D(f,a)/bdry(a)[1]) if False else None
cv=D(lambda a:bdry(a)[2],vt); Jv=np.cos(vt)/np.sqrt(Fp); U0=-J; U0x=-Jv/xv; tau=cv/(xv*c)
cx=lambda a: D(lambda b:bdry(b)[2],a)/bdry(a)[1]; cxx=(cx(vt+1e-4)-cx(vt-1e-4))/2e-4/xv; KK=-cxx/c
sig=.5*(U0x-tau*U0); F1=-(U0x+tau*U0); f2=-1.5*sig**2+KK
print(f'M={M}, r_p={rp}, direction vth={vt}:  U0={U0:.6f}, tau={tau:.6f}, KK={KK:.6f}, sigma0={sig:.6f}, F1={F1:.6f}, f2={f2:.6f}')
print('(1)  z_Bondi      chi/z^2     (chi+sig^2 z^2/2)/z^4   (U-U0)/z^2   (B-sig z)/z^3   (F-1-F1 z-f2 z^2)/z^3')
for zs in (.008,.004,.002,.001):
    Z,ch,B,U,Fb=fields(zs,vt); print(f'     {Z:.6f} {ch/Z**2:12.6f} {(ch+sig**2*Z*Z/2)/Z**4:16.6f} {(U-U0)/Z**2:18.6f} {(B-sig*Z)/Z**3:14.6f} {(Fb-1-F1*Z-f2*Z*Z)/Z**3:16.6f}')
print('(2)  z_Bondi      chi_b        B_b          U_b/z        F_b/z^2')
for e in (1e-1,1e-2,1e-3,1e-4):
    Z,ch,B,U,Fb=fields(zp*(1-e),vt); print(f'     {Z:.4e} {ch:12.6f} {B:12.6f} {U/Z:12.6f} {Fb/Z**2:12.6f}')
# (3) deformed sphere: geodesics near p for all directions by RK4 in s (unknown z,theta; momentum conserved J), J1 from complex step in vth
def shoot(S,vt,n=24):
    J=np.sin(vt)/np.sqrt(Fp); y=np.array([zp+0*vt,0*vt,-np.cos(vt)],dtype=complex)          # z, theta, w=z'/F ; w'=-J^2F'/2 ... (geodesic eq.)
    def rh(y): z,t,w=y; F=Fz(z); dF=2*z-6*M*z*z; return np.array([w*F,J*F,-.5*J*J*dF*F])       # w=z'/F, w^2+J^2F=1 => w'=-J^2 F' z'/(2w)=-J^2F'F/2
    H=S/n
    for _ in range(n): k1=rh(y);k2=rh(y+H/2*k1);k3=rh(y+H/2*k2);k4=rh(y+H*k3); y=y+H/6*(k1+2*k2+2*k3+k4)
    return y
def geom3(s,v):
    y=shoot(s,v+1j*h); z=y[0].real; dz=y[0].imag/h; dt=y[1].imag/h; F=Fz(z); return np.sqrt(dz**2/F**2+dt**2/F),np.sin(y[1].real)/np.sqrt(F),F/z**2
def test(vt0,w,cst):
    v=np.linspace(1e-3,np.pi-1e-3,20001); wv=.8*w/bdry(vt0)[1]; u=np.clip((v-vt0)/wv,-1,1); H=.5+(35*u-35*u**3+21*u**5-5*u**7)/32
    Q=2*(1-np.cos(v))-4*H; dphi=Q/np.sin(v); phi=np.concatenate([[0],np.cumsum((dphi[1:]+dphi[:-1])/2*np.diff(v))]); phi-=np.interp(vt0,v,phi)
    r=cst*w*np.exp(phi); rv=r*dphi; e=1e-4*r
    J1,J2,f=geom3(r,v); a=geom3(r+e,v); b=geom3(r-e,v); ls=lambda i:(np.log(a[i])-np.log(b[i]))/(2*e); mu_s=ls(0)+ls(1); lf_s=ls(2)
    ev=1e-5; lf_v=(np.log(geom3(r,v+ev)[2])-np.log(geom3(r,v-ev)[2]))/(2*ev); al=(1-rv**2/J1**2)/2
    lap=np.gradient(J2/J1*rv,v)/(J1*J2); thb=(1+rv**2/J1**2)/2*mu_s-lap+al*lf_s-rv/J1**2*lf_v; thm=-(mu_s+lf_s)
    J0,xv0,c0=bdry(vt0); g2=c0*xv0/(Fz(zp)/zp**2*np.sin(vt0)); x=np.zeros_like(v); mE=np.exp(-2*((v-vt0)*xv0/w)**2)                 # ring in x of width w; amplitude normalised: mE*g2 -> mE
    th=thb-2*mE/r**2; ring=np.abs(v-vt0)<wv
    print(f'     vth0={vt0}, w={w}, rho_*={cst*w:.2e}: max r*theta_+ (all directions) = {np.max(r*th):.4f}, outside ring (no mass used) {np.max((r*thb)[~ring]):.4f}, max r*theta_- = {np.max(r*thm):.4f}; without mass: {np.max(r*thb):.1f}; r in [{r.min():.1e},{r.max():.1e}]')
print('(3) deformed sphere, mass aspect exp(-2(x-x0)^2/w^2)/g2')
for a in ((.5,.002,.02),(.5,.001,.02),(.3,.001,.02)): test(*a)
