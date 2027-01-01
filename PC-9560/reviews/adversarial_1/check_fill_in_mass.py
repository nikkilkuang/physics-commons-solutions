# (3.1)/(3.4): numerical check that int F_0 = 0, i.e. flux_{0.7}(h_out) = 16 pi int_{B_0.7} e, and that flux_{0.7}(h_3) = 16 pi gamma^2 int_{B_0.7} rho(L_v y) dy;
# same for the momentum fluxes (with the sign of k_3). Random a, v, kappa, lambda; chi, sigma_0 concrete bumps.
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(3)
V=4*np.pi/3
def step(x):  # smooth 0->1 on [0,1]
    x=np.clip(x,0,1); f=lambda t:np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0.0); return f(x)/(f(x)+f(1-x))
chi=lambda s:step((s-0.59)/0.07)
for trial in range(3):
    a=rng.uniform(.5,3); vv=rng.uniform(.2,.85); g=1/np.sqrt(1-vv**2); kap=rng.uniform(.01,.3); lam=rng.uniform(.02,.1)
    rho0=.5*np.exp(-4/(1-vv)) if vv<.3 else .2      # the value of rho0 plays no role in the flux identities; keep it resolvable
    chi1=lambda s:kap+(1-kap)*step(2*(s-1+lam)/lam)
    Vchi=4*np.pi*quad(lambda s:chi(s)*s*s,.59,.7,epsabs=1e-13)[0]
    I=4*np.pi*quad(lambda s:chi1(s)*s*s,.7,1,points=[1-lam,1-lam/2],epsabs=1e-13,limit=400)[0]
    m1=(a*(V-I-kap*Vchi)-g*g*kap*(.343*V-Vchi))/g
    nrm=4*np.pi*quad(lambda s:np.exp(-1/(1-4*s*s))*s*s if s<.5 else 0,0,.5)[0]
    sig=lambda s:np.where(s<.5,np.exp(-1/np.maximum(1-4*s*s,1e-12)),0)/nrm
    eta0=lambda X:1-step((X-g)/g)
    rho=lambda X:m1*rho0**-3*sig(X/rho0)+kap*eta0(X)
    # e integral in y: axisymmetric quadrature, dust part done analytically in X
    x,w=np.polynomial.legendre.leggauss(60); xs,ws=np.polynomial.legendre.leggauss(400)
    S=.35*(xs+1);W=.35*ws
    Y=np.add.outer(np.zeros(60),S); c=x[:,None]
    absX=Y*np.sqrt(1+(g*g-1)*c*c)
    smooth=kap*eta0(absX)
    int_e=2*np.pi*np.sum(w[:,None]*W[None,:]*Y**2*(chi(Y)*kap*a+(1-chi(Y))*g*g*smooth))+g*m1
    M07=V*(1-.343)-I
    flux_out=16*np.pi*a*(.343*V+M07)
    # flux of h_3, k_3 through S_0.7 from U: U'(R)=-m(R)/R^2
    def mR(R): return 4*np.pi*quad(lambda s:rho(s)*s*s,0,R,points=[p for p in (rho0/2,g) if p<R],limit=400,epsabs=1e-12)[0]
    Rg=np.array([.7*np.sqrt(1+(g*g-1)*t*t) for t in x]); mm=np.array([mR(R) for R in Rg])
    # h_3 = 2U (|dX|^2+dT^2)|_{t=0}: components in y: dX=L dy, dT=g v.dy -> diag(par: g^2(1+v^2), perp:1)*2U ; n=(c,perp)
    hp=2*g*g*(1+vv**2);ht=2.; trh=hp+2*ht
    cth=x; dU=-mm/Rg**3   # grad_X U = dU * X
    dUy_par=g*dU*g*.7*cth; dUy_perp=dU*.7*np.sqrt(1-cth**2)        # grad_y U = L grad_X U
    sn=np.sqrt(1-cth**2)
    fl=hp*dUy_par*cth+ht*dUy_perp*sn-trh*(dUy_par*cth+dUy_perp*sn)
    flux3=2*np.pi*.49*np.sum(w*fl)
    int3=16*np.pi*(g*m1+g*g*2*np.pi*np.sum(w[:,None]*W[None,:]*Y**2*smooth))
    # k_3: kij=1/2(d_t hij - d_i h0j - d_j h0i); d_tU = g v dU_X1 ; h00=2U(1*g^2+g^2v^2) not needed; h_{0 1}=2U*(2 g^2 v)
    dt=g*vv*dU*g*.7*cth; h01=4*g*g*vv
    kpp=.5*(hp*dt-2*h01*dUy_par); ktt=.5*ht*dt; kpt=-.5*h01*dUy_perp   # par-par, perp-perp(each), par-(radial perp)
    trk=kpp+2*ktt
    flk=kpp*cth+kpt*sn-trk*cth
    fluxk=2*np.pi*.49*np.sum(w*flk)
    print("a=%.3f |v|=%.3f kap=%.3f lam=%.3f m1/m*=%.4f"%(a,vv,kap,lam,m1/(V*a/g)),
          " int F0 / flux = %.2e"%((flux_out-16*np.pi*int_e)/flux_out)," flux(h3)/(16 pi g^2 int rho)-1 = %.2e"%(flux3/int3-1)," flux(k3)/(8 pi g^2 v int rho)-1 = %.2e"%(fluxk/(int3/2*vv)-1))
