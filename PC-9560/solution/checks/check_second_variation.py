"""Check of (4.6), (4.7) in Section 4 for constant and non-constant phi, in flat and curved metrics (more general: with a volume term, so W need not be minimal).
   Second variation of  F(Omega) = |W| - cos(gT) t - cos(gS) s + int_Omega h   for walls with H_W = -h (N out of Omega), normal speed phi:
   Q(phi) = int (|D phi|^2 + K phi^2) + oint k_g phi^2 - 1/2 int (R+|A|^2+H^2) phi^2 + int d_N h phi^2
            + (1/sin gS) oint (H_S + cos(gS) h) phi^2 - (1/sin gT) oint (H_T - cos(gT) h) phi^2
(H_S: normal into Y; H_T: normal out of Y.)  Conformally flat metric g = e^{2f} delta, axisymmetric f; W is an ARBITRARY surface of revolution,
and h is defined near W by h(X(u)+e N) = -H_W(u) + e psi(u) with an arbitrary psi, so no ODE is needed."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]
import numpy as np, sympy as sp, sys
from scipy.optimize import brentq
ok=True
r,z,u=sp.symbols('r z u',real=True)
gl=np.polynomial.legendre.leggauss(80)
def quad(fun,a,b): x=(b-a)/2*gl[0]+(a+b)/2; return (b-a)/2*np.sum(gl[1]*fun(x))
def lam(e,v): return sp.lambdify(v,e+0*v[0] if isinstance(v,tuple) else e+0*v,'numpy')
def test(label,f,prof,S,T,ub,psi,phi,wet):
    """prof=(r(u),z(u)); S,T graph functions z=S(r) (S: Y above; T: Y below; T=None for a disc); ub = brackets for the ends; wet=+1: Omega on the axis side."""
    global ok
    disc=(wet=='disc'); wet=-1 if disc else wet; wn=1 if disc else wet      # wet: orientation of N; wn: side of the wetted region
    R=-sp.exp(-2*f)*(4*(sp.diff(f,r,2)+sp.diff(f,r)/r+sp.diff(f,z,2))+2*(sp.diff(f,r)**2+sp.diff(f,z)**2))
    pr,pz=prof; ds=sp.sqrt(sp.diff(pr,u)**2+sp.diff(pz,u)**2); tr_,tz=sp.diff(pr,u)/ds,sp.diff(pz,u)/ds
    n=(wet*tz,-wet*tr_)                                   # Euclidean unit normal, out of Omega
    k1=(sp.diff(n[0],u)*tr_+sp.diff(n[1],u)*tz)/ds; k2=n[0]/pr     # principal curvatures (div n)
    on=lambda e:e.subs({r:pr,z:pz},simultaneous=True)
    H=on(sp.exp(-f))*(k1+k2+2*(on(sp.diff(f,r))*n[0]+on(sp.diff(f,z))*n[1]))
    A2=on(sp.exp(-2*f))*(k1-k2)**2/2+H**2/2
    Nr,Nz=on(sp.exp(-f))*n[0],on(sp.exp(-f))*n[1]
    e=sp.symbols('e'); Xr,Xz=pr+e*phi*Nr,pz+e*phi*Nz
    F_=lambda ex:sp.lambdify((u,e),ex+0*u,'numpy')
    dA=F_(2*sp.pi*Xr*sp.exp(2*f.subs({r:Xr,z:Xz},simultaneous=True))*sp.sqrt(sp.diff(Xr,u)**2+sp.diff(Xz,u)**2))
    jac=sp.diff(Xr,e)*sp.diff(Xz,u)-sp.diff(Xz,e)*sp.diff(Xr,u)
    dV=F_(2*sp.pi*Xr*sp.exp(3*f.subs({r:Xr,z:Xz},simultaneous=True))*wet*jac*(-H+e*phi*psi))
    xr,xz=F_(Xr),F_(Xz)
    ef=on(sp.exp(f)); G=pr*ef; ls=ds*ef                        # circle radius function G, arclength element ls du
    Gs=sp.diff(G,u)/ls; Kw=-sp.diff(Gs,u)/ls/G
    Jin=F_(2*sp.pi*G*ls*((sp.diff(phi,u)/ls)**2+Kw*phi**2)); Jbd=F_(2*sp.pi*Gs*phi**2); ph=F_(phi)
    Hw,A2w,Rw,ps=[F_(q) for q in (H,A2,on(R),psi)]
    walls=[('S',S)]+([('T',T)] if T is not None else [])
    W={}
    for nm,G in walls:
        g=sp.lambdify(r,G+0*r,'numpy'); w2=sp.sqrt(1+sp.diff(G,r)**2)
        a2=sp.lambdify(r,2*sp.pi*r*sp.exp(2*f.subs(z,G))*w2,'numpy')
        up=(-sp.diff(G,r)/w2,1/w2)     # upward Euclidean normal: into Y for S, out of Y for T
        kk=-sp.diff(G,r,2)/w2**3-sp.diff(G,r)/(r*w2)
        HH=sp.lambdify(r,sp.exp(-f.subs(z,G))*(kk+2*(sp.diff(f,r).subs(z,G)*up[0]+sp.diff(f,z).subs(z,G)*up[1])),'numpy')
        W[nm]=(g,a2,HH,sp.lambdify(r,sp.diff(G,r)+0*r,'numpy'))
    def end(nm,ep): return brentq(lambda uu:xz(uu,ep)-W[nm][0](xr(uu,ep)),*ub[nm],xtol=1e-15,rtol=8.9e-16)
    u0={nm:end(nm,0.0) for nm,_ in walls}
    # contact angle: cos = <outer conormal of W, conormal of the wetted region pointing out of Omega>
    trn=sp.lambdify(u,tr_+0*u,'numpy'); tzn=sp.lambdify(u,tz+0*u,'numpy'); cosg={}
    lo,hi=('S','T') if T is not None else (None,'S')
    for nm,_ in walls:
        sg=-1.0 if nm==lo else 1.0
        ru=xr(u0[nm],0.0); sl=W[nm][3](ru); q=np.array([1,sl])/np.hypot(1,sl)*wn     # direction of increasing r times wet
        cosg[nm]=sg*(trn(u0[nm])*q[0]+tzn(u0[nm])*q[1])
    def Fe(ep):
        us={nm:end(nm,ep) for nm,_ in walls}
        a=us[lo] if lo else 0.0; b=us[hi]
        val=quad(lambda x:dA(x,ep),a,b)
        for nm,_ in walls: val-=cosg[nm]*wn*quad(W[nm][1],xr(u0[nm],0.0),xr(us[nm],ep))      # change of the wetted area
        # int_0^ep of int h dV over W_e'
        xe=ep/2*(gl4[0]+1); we=ep/2*gl4[1]
        for x1,w1 in zip(xe,we):
            a1=end(lo,x1) if lo else 0.0; b1=end(hi,x1); val+=w1*quad(lambda x:dV(x,x1),a1,b1)
        return val
    hh=0.02; N=9; nd=hh*np.cos(np.pi*(np.arange(N)+0.5)/N)
    co=np.linalg.solve(np.vander(nd/hh,N,increasing=True),np.array([Fe(x) for x in nd])); F1,F2=co[1]/hh,2*co[2]/hh**2
    a=u0[lo] if lo else 0.0; b=u0[hi]
    Q=quad(lambda x:Jin(x,0.0)+dA(x,0.0)*ph(x,0.0)**2*(-0.5*(Rw(x,0.0)+A2w(x,0.0)+Hw(x,0.0)**2)+ps(x,0.0)),a if lo else 1e-9,b)+Jbd(b,0.0)-(Jbd(a,0.0) if lo else 0.0); parts=[Q]
    for nm,_ in walls:
        rr=xr(u0[nm],0.0); zz=xz(u0[nm],0.0); ell=2*np.pi*rr*np.exp(float(f.subs({r:rr,z:zz}))); hh_=-Hw(u0[nm],0.0); c=cosg[nm]; s_=np.sqrt(1-c*c)
        p2=ph(u0[nm],0.0)**2; parts.append(p2*ell*(W['S'][2](rr)+c*hh_)/s_ if nm=='S' else -p2*ell*(W['T'][2](rr)-c*hh_)/s_); Q+=parts[-1]
    good=abs(F2-Q)<2e-6*max(1,abs(Q)) and abs(F1)<1e-6; ok&=good
    print(f"{label:46s} cos="+' '.join(f'{nm}:{c:+.3f}' for nm,c in cosg.items())+f"  h(ends)={-Hw(a if a else 1e-9,0.0):+.2f},{-Hw(b,0.0):+.2f}  F'={F1:+.1e} F''={F2:+.7f} Q={Q:+.7f} (bdry {', '.join(f'{p:+.3f}' for p in parts[1:])}) {'ok' if good else 'FAIL'}")
gl4=np.polynomial.legendre.leggauss(12)
f0=sp.Integer(0)*r; f1=sp.Rational(1,5)*sp.sin(r+2*z)+z**2/10; f2=sp.Rational(3,10)*sp.exp(-r**2-(z-1)**2)
fd=sp.Rational(1,5)*sp.cos(r**2+2*z)+z/7
Sg,Tg=sp.Rational(1,10)*r**2-r/5,sp.Rational(3,5)+sp.Rational(3,20)*sp.sin(2*r)
pA=(1+u/3-u**2/2,-sp.Rational(1,10)+u); pB=(sp.Rational(6,5)-u+u**2,-sp.Rational(1,10)+u/2+u**2/3)
psi1,psi2=sp.cos(3*u)+u,1-2*u
bA={'S':(-0.1,0.2),'T':(0.4,1.0)}; bB={'S':(-0.2,0.3),'T':(0.7,1.4)}
phi1,phi2=1+0*u,1+u/2-u**2
for lab,f in (('flat',f0),('curved 1',f1),('curved 2',f2)):
    for ip,phi in ((1,phi1),(2,phi2)):
        test(f'annulus A, {lab}, phi{ip}, Omega side {+1:+d}',f,pA,Sg,Tg,bA,psi1,phi,+1)
        test(f'annulus B, {lab}, phi{ip}, Omega side {-1:+d}',f,pB,Sg,Tg,bB,psi2,phi,-1)
pD=(u,sp.Rational(1,10)-u**2/3+u**4/5); Sd=-sp.Rational(1,2)+sp.Rational(3,5)*r**2
for lab,f in (('flat',f0),('curved',fd)):
    for ip,phi in ((1,phi1),(2,1-u**2/2)):
        test(f'disc over S, {lab}, phi{ip}',f,pD,Sd,None,{'S':(0.4,1.2)},psi1,phi,'disc')
print('ALL OK' if ok else 'SOMETHING FAILED'); sys.exit(0 if ok else 1)
