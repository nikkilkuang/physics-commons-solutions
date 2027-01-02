"""Test of (0.1) of solution.md by integrals over the energy surface L.     Numerical, not part of the proof; no formula for X phi is used.

Stokes: int_L (X phi/lambda(X)) lambda^dlambda = 2 pi T_B, because phi winds once around B and S is a function on L.  So the mean of X phi/(omega lambda(X)) with respect
to the volume lambda^dlambda is  m = 2 pi T_B/(omega V),  V = int_L lambda^dlambda, and (0.1) implies m < 1, that is V > (2 pi/omega) T_B >= T_B^2.

Part 1: m at the parameter points of ../../data/margins.txt. It must be < 1 and lie between the smallest and the largest value of X phi/(omega lambda(X)) in that table.
  V = 2 vol(W), W the domain in R^4 bounded by L: for fixed Z the set {K<0} is a disc of area pi Y^2 in the w-plane, so V = pi int_0^{2 pi} dphi int_0^{R_0(phi)} Y^2 dR.
  T_B is computed from the barycentric equations of motion.  The rows mu=0 (Hill's problem) are computed with mu=1e-7.
Part 2: the left side of the identity as a numerical integral, without the term with S, whose integral is 0. X is the field of K/4 with K from (1.1), W_* is defined as in
  section 4 (with a C^1 cut-off between 0.3k and 0.6k that is a little steeper than allowed there, which does not matter for this integral); X arg W_* and the gradient of K
  are difference quotients.  The invariant measure is dvol_4/d(K/4) = 2 dR dtheta dpsi with psi the direction of
  u-i kbar, and lambda^dlambda is lambda(X) times this measure."""
import os,sys,numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def params(mu):
    """c, kappa, R_L, critical k"""
    c=1-mu; kap=mu**(1/3); d=brentq(lambda d:(kap/d)**3-1-c*(2-d)/(1-d)**2,1e-12,1-1e-12,xtol=1e-15,rtol=1e-15)     # (1.4) with R_L=d/kappa
    RL=d/kap; GL=2*(1/RL+RL**2/2+c*RL**2/(1-d)); return c,kap,RL,brentq(lambda k:k*k/4-4/k-GL,3,1e3,xtol=1e-14)

def Y2(R,phi,c,kap,G):
    """Y^2=R y^2 from (1.3)"""
    r=kap*R; h=(1-r*np.cos(phi)-1/np.sqrt(1+2*r*np.cos(phi)+r*r))/kap**2; return 8+4*R**3-8*c*R*h-4*G*R

def volume(mu,k,n=400):
    c,kap,RL,kc=params(mu); G=k*k/4-4/k; x,w=np.polynomial.legendre.leggauss(60); s=0
    for phi in (np.arange(n)+.5)*np.pi/n:                                       # even in phi: twice the integral over [0,pi]
        R0=brentq(Y2,0,RL,args=(phi,c,kap,G),xtol=1e-15); s+=(w*Y2(R0*(x+1)/2,phi,c,kap,G)).sum()*R0/2
    return 2*np.pi*s*np.pi/n

def orbit(mu,k,uB=False):
    """T_B; if uB also the Fourier series of u_B as a list of (coefficient, m), terms exp(-i m phi)"""
    c,kap,RL,kc=params(mu); G=k*k/4-4/k; E=-(G*kap**2+c*c+2*c)/2
    def rhs(t,y):                                                               # q, v=dq/dt and the integral of P.dq, P=v+iq
        q=y[0]+1j*y[1]; v=y[2]+1j*y[3]; a=-2j*v+(q+c)-mu*q/abs(q)**3-c*(q+1)/abs(q+1)**3
        return [v.real,v.imag,a.real,a.imag,abs(v)**2+(np.conj(q)*v).imag]
    def shot(x,dense=False):                                                    # half an orbit: clockwise from (x,0), perpendicular to the axis
        v0=np.sqrt(2*(E+(x+c)**2/2+mu/x+c/(x+1))); T0=2*np.pi*x/v0
        ev=lambda t,y:y[1] if t>1e-2*T0 else -1
        ev.direction=1; ev.terminal=True
        return solve_ivp(rhs,[0,3*T0],[x,0,0,-v0,0],method='DOP853',rtol=1e-12,atol=1e-14*x,events=ev,dense_output=dense,max_step=T0/50),v0
    def f(x): s,v0=shot(x); return s.y_events[0][0][2]/v0                       # zero if the axis is met again at a right angle
    g=np.linspace(.6,1.5,31)*4*kap/k**2; v=[]
    for x in g:
        try: v.append(f(x))
        except Exception: v.append(np.nan)                                      # no such half orbit
    i=[i for i in range(30) if v[i]*v[i+1]<0]; assert len(i)==1
    x=brentq(f,g[i[0]],g[i[0]+1],xtol=1e-14*g[0]); s,_=shot(x,True); T=4*s.y_events[0][0][4]/kap**2      # two halves, and B covers the orbit twice
    if not uB: return T
    n=128; ts=np.linspace(0,s.t_events[0][0],4001); Q=s.sol(ts); a=-np.unwrap(np.angle(Q[0]+1j*Q[1])); ub=[]     # a=-phi grows from 0 to pi
    for j in range(n+1):
        p=np.pi*j/n; i=min(max(np.searchsorted(a,p),1),4000)
        def ang(t): y=s.sol(t); return -np.angle((y[0]+1j*y[1])*np.exp(1j*p))
        t=ts[0] if j==0 else ts[-1] if j==n else brentq(ang,ts[i-1],ts[i],xtol=1e-14)
        y=s.sol(t); q=y[0]+1j*y[1]; P=y[2]+1j*y[3]+1j*q; ub.append(2*P*np.conj(q)/(kap*abs(q))+1j*k)      # u=w/Z+ik with q=z^2, P=w/(2 conj z)
    ub=np.array(ub); co=np.fft.fft(np.concatenate([ub,-np.conj(ub[-2:0:-1])]))/(2*n); m=np.fft.fftfreq(2*n,1/(2*n))
    return T,[(co[i],m[i]) for i in range(2*n) if abs(co[i])>1e-11]

def integrals(mu,k,n=(48,160,160),e=1e-6):
    """int_L (X arg W_*/lambda(X)) lambda^dlambda,  V as int_L lambda(X) d(invariant measure),  T_B"""
    c,kap,RL,kc=params(mu); G=k*k/4-4/k; T,co=orbit(mu,k,True); J=V=0
    def K(Z,w):                                                                 # (1.1)
        R=abs(Z)**2; q=kap*Z*Z; return abs(w)**2/2+2*G*R-4-2*R*(np.conj(Z)*w).imag+4*c*R*(1-q.real-1/abs(1+q))/kap**2
    def W(Z,w):                                                                 # W_* of section 4, g is the cut-off function
        u=w/Z+1j*k; uB=sum(a*np.exp(-2j*m*np.angle(Z)) for a,m in co); y=np.clip(np.log(abs(u)/(.3*k))/np.log(2),0,1); g=1-(3*y*y-2*y**3)
        return Z*u*np.where(g>0,np.exp(g*np.log(np.where(g>0,(u-uB)/u,1))),1)
    x,wx=np.polynomial.legendre.leggauss(n[1]); x=(x+1)/2; psi=(np.arange(n[2])+.5)*2*np.pi/n[2]
    for phi in (np.arange(n[0])+.5)*np.pi/n[0]:                                 # phi in [0,pi] by symmetry
        R0=brentq(Y2,0,RL,args=(phi,c,kap,G),xtol=1e-15); R=(R0*x*x)[:,None]    # R=R0 x^2
        wt=(wx*R0*x)[:,None]*4*(np.pi/n[0])*(2*np.pi/n[2])                      # 2 dR dtheta dpsi; theta in [0,2 pi] is four times phi in [0,pi], dtheta=dphi/2
        u=np.sqrt(np.maximum(Y2(R,phi,c,kap,G),0)/R)*np.exp(1j*psi)[None,:]+1j*(k+2*R); Z=np.sqrt(R)*np.exp(.5j*phi)*np.ones_like(u); w=Z*(u-1j*k)
        def d(a,b): return (K(Z+e*a,w+e*b)-K(Z-e*a,w-e*b))/(2*e)/4
        XZ=d(0,1)+1j*d(0,1j); Xw=-(d(1,0)+1j*d(1j,0))
        J+=(np.angle(W(Z+e*XZ,w+e*Xw)/W(Z-e*XZ,w-e*Xw))/(2*e)*wt).sum(); V+=(.5*(np.conj(w)*XZ-np.conj(Z)*Xw).real*wt).sum()
    return J,V,T

if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__)); rows=[l.split() for l in open(here+'/../../data/margins.txt').readlines()[1:]]; bad=0; M=[]
    print("Part 1\nmu        k/k_c   k         T_B           V/T_B^2     m          range of X phi/(omega lambda(X)) in margins.txt")
    for r in rows:
        mu=float(r[0]) or 1e-7; k=params(mu)[3]*max(float(r[1]),1.0000001); T=orbit(mu,k); V=volume(mu,k); m=2*np.pi*T/(k/4*(1-24/k**6)*V); M.append(m)
        ok=V>T*T and m<1 and float(r[3])<m<float(r[4])
        if not ok: bad+=1
        print("%-9s %-6s  %-8.4f  %-12.8f  %.7f   %.6f   %s  %s   %s"%(r[0],r[1],k,T,V/T**2,m,r[3],r[4],"ok" if ok else "VIOLATED"),flush=True)
    print("%d points, %d violations; m between %.4f and %.4f"%(len(M),bad,min(M),max(M)))
    print("Part 2\nmu        k/k_c   int (X arg W_*/lambda(X)) lambda^dlambda / (2 pi T_B)      V from this integration / V of part 1")
    for mu,f in [(1e-4,1.001),(1e-4,1.3),(.1,1.001),(.1,1.7),(.5,1.001),(.5,1.1),(.9,1.001),(.9,1.3),(.99,1.001),(.99,1.1),(.9999,1.001),(.9999,2.5)]:
        k=params(mu)[3]*f; J,V,T=integrals(mu,k); a=J/(2*np.pi*T); b=V/volume(mu,k)
        if not (abs(a-1)<1e-5 and abs(b-1)<1e-5): bad+=1
        print("%-9g %-6g  %.6f %58.6f"%(mu,f,a,b),flush=True)
    print("OK" if bad==0 else "VIOLATIONS: %d"%bad); sys.exit(1 if bad else 0)
