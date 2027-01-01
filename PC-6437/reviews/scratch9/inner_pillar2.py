# Optional check: can a pillar with H>0 be inserted INSIDE the sealed cavity (remark at the end of 2.16, "we expect")?
# Surface X(tau,theta) = S(r cos,r sin) + z N(r cos,r sin); profile (r,z)(tau) from an ODE that prescribes (model) H = h(r) > 0,
# started at r0 on the wall z = s w (C^1 matching) and shot inward to the neck z=0 with vertical tangent. H is then computed exactly.
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def wfun(r):
    c=(1-r*r)/(1+r*r); q=6-4*c+c*c; d=c+1/3
    w=d*d*q; wc=2*d*q+d*d*(2*c-4); cr=-4*r/(1+r*r)**2
    return w,wc*cr
def Lw(r):
    c=(1-r*r)/(1+r*r); P=-18*c**4+100*c**3/3-16*c**2/9-20*c+74/9
    return 4/(1+r*r)**4*P
def run(s,r0,B,C,a_guess):
    # unknown: psi (tangent = (cos psi, sin psi) outward), arc length t inward
    def h(r): return s*Lw(r)*(1-B)+C*(a_guess/r)**2*(1+np.log(np.maximum(r/a_guess,1)))
    def rhs(t,y):
        r,z,psi=y
        A2=8/(1+r*r)**4; bR=(1+3*r*r)/(r*(1+r*r)**2)     # b=r(1+r^2), b_R/b
        dpsi=h(r)-A2*z*np.cos(psi)-np.sin(psi)*bR           # d psi/d(outward arc length)
        return [-np.cos(psi)/(1+r*r),-np.sin(psi),-dpsi]
    w,wr=wfun(r0); y0=[r0,s*w,np.arctan(s*wr/(1+r0*r0))]
    ev=lambda t,y: y[2]-np.pi/2
    ev.terminal=True
    sol=solve_ivp(rhs,[0,3],y0,method='DOP853',rtol=1e-12,atol=1e-16,events=ev,dense_output=False,max_step=0.02)
    return sol,h,rhs
def exactH(sol,rhs,th):
    r,z,psi=sol.y; d=np.array([rhs(0,y) for y in sol.y.T]).T
    # inward arclength derivative -> outward: tau=-t
    rp=np.cos(psi)/(1+r*r); zp=np.sin(psi); ps=-d[2]
    rpp=-np.sin(psi)*ps/(1+r*r)-np.cos(psi)*2*r*rp/(1+r*r)**2; zpp=np.cos(psi)*ps
    R=r[:,None]; T=th[None,:]; U,V=R*np.cos(T),R*np.sin(T); one=np.ones_like(U)
    # derivatives of S and N with respect to (u,v)
    Su=np.array([1-U**2+V**2,-2*U*V,2*U]); Sv=np.array([2*U*V,-1+V**2-U**2,-2*V])
    Suu=np.array([-2*U,-2*V,2*one]); Suv=np.array([2*V,-2*U,0*one]); Svv=np.array([2*U,2*V,-2*one])
    D=1+U**2+V**2
    n0=np.array([2*U,2*V,D-2]); nu_=np.array([2*one,0*one,2*U]); nv_=np.array([0*one,2*one,2*V])
    Du,Dv=2*U,2*V
    N=n0/D
    Nu=nu_/D-n0*Du/D**2; Nv=nv_/D-n0*Dv/D**2
    nuu=np.array([0*one,0*one,2*one]); 
    Nuu=nuu/D-2*nu_*Du/D**2-n0*2/D**2+2*n0*Du**2/D**3
    Nvv=nuu/D-2*nv_*Dv/D**2-n0*2/D**2+2*n0*Dv**2/D**3
    Nuv=-nu_*Dv/D**2-nv_*Du/D**2+2*n0*Du*Dv/D**3
    Z=z[:,None]
    Yu,Yv=Su+Z*Nu,Sv+Z*Nv; Yuu,Yuv,Yvv=Suu+Z*Nuu,Suv+Z*Nuv,Svv+Z*Nvv
    co,si=np.cos(T),np.sin(T); rp_,zp_,rpp_,zpp_=[q[:,None] for q in (rp,zp,rpp,zpp)]
    ut,vt=rp_*co,rp_*si; uth,vth=-R*si,R*co
    utt,vtt=rpp_*co,rpp_*si; utth,vtth=-rp_*si,rp_*co; uthh,vthh=-R*co,-R*si
    Xt=Yu*ut+Yv*vt+zp_*N; Xh=Yu*uth+Yv*vth
    Nt=Nu*ut+Nv*vt; Nh=Nu*uth+Nv*vth
    Xtt=Yuu*ut**2+2*Yuv*ut*vt+Yvv*vt**2+Yu*utt+Yv*vtt+2*zp_*Nt+zpp_*N
    Xth=Yuu*ut*uth+Yuv*(ut*vth+vt*uth)+Yvv*vt*vth+Yu*utth+Yv*vtth+zp_*Nh
    Xhh=Yuu*uth**2+2*Yuv*uth*vth+Yvv*vth**2+Yu*uthh+Yv*vthh
    n=np.cross(Xt,Xh,axis=0); n/=np.linalg.norm(n,axis=0)
    # orientation: at the outer end the normal into the gap is -N
    if (n[:,0,0]*N[:,0,0]).sum()>0: n=-n
    E=(Xt*Xt).sum(0);F=(Xt*Xh).sum(0);G=(Xh*Xh).sum(0)
    e=-(n*Xtt).sum(0);f=-(n*Xth).sum(0);g=-(n*Xhh).sum(0)
    return (e*G-2*f*F+g*E)/(E*G-F*F)
th=np.linspace(0,2*np.pi,241)
for s,r0 in ((3e-3,1.1),(1e-3,1.1),(3e-4,1.1),(1e-4,1.1),(1e-5,1.1),(1e-5,1.0)):
    a=s*0.45
    for it in range(4):
        def zn(B):
            sol,_,_=run(s,r0,B,C=8.0,a_guess=a); 
            return sol.y[1][-1] if sol.t_events[0].size else 1.0
        # z at the neck decreases with B?
        Bs=np.linspace(0.02,0.999,40); vals=[zn(b) for b in Bs]
        k=[i for i in range(len(Bs)-1) if vals[i]*vals[i+1]<0]
        if not k: print('no bracket',s,vals[:3],vals[-3:]); break
        B=brentq(zn,Bs[k[0]],Bs[k[0]+1],xtol=1e-15)
        sol,h,rhs=run(s,r0,B,8.0,a); a=sol.y[0][-1]
    else:
        H=exactH(sol,rhs,th); r=sol.y[0]
        near=r<30*a
        print('s=%g r0=%.2f: fraction beta=%.3f  neck radius a=%.3e (a/s=%.3f) z_neck=%.1e psi_neck-pi/2=%.1e | exact H: min/s=%.4f at r=%.3e ; min H for r<30a: %.4f ; max H=%.3g ; nodes %d'
              %(s,r0,B,a,a/s,sol.y[1][-1],sol.y[2][-1]-np.pi/2,H.min()/s,r[H.min(1).argmin()],H[near].min(),H.max(),len(r)))
