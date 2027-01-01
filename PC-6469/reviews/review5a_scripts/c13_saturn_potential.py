"""Sec. 5.1/5.2: induced metric on the plane theta=pi/2 of Kerr-AdS5 from the full Hawking-Hunter-Taylor metric, compared with the closed forms of the text; signs; eq. (5.1)."""
import numpy as np
from sstar_own import sstar
rng=np.random.default_rng(5)
def metric(r,a,b,m,th):
    """HHT metric in BL coordinates (phi,psi rotating at infinity); returns g in (t,phi,psi) after passing to the frame non-rotating at infinity (phi=phi'+a t ... )"""
    Xa,Xb=1-a*a,1-b*b; s,c=np.sin(th),np.cos(th); De=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(r*r)-2*m; Dt=1-a*a*c*c-b*b*s*s; rho2=r*r+a*a*c*c+b*b*s*s
    w1=np.array([1,-a*s*s/Xa,-b*c*c/Xb]); w2=np.array([a,-(r*r+a*a)/Xa,0]); w3=np.array([b,0,-(r*r+b*b)/Xb]); w4=np.array([a*b,-b*(r*r+a*a)*s*s/Xa,-a*(r*r+b*b)*c*c/Xb])
    g=-De/rho2*np.outer(w1,w1)+Dt*s*s/rho2*np.outer(w2,w2)+Dt*c*c/rho2*np.outer(w3,w3)+(1+r*r)/(r*r*rho2)*np.outer(w4,w4)
    # HHT angles phi = phi' + a t? the frame at infinity rotates with -a: phi' = phi + a t is non-rotating -> d_t' = d_t - a d_phi - b d_psi
    Jm=np.array([[1,0,0],[-a,1,0],[-b,0,1]],float)   # columns: d/dt' = d_t - a d_phi - b d_psi
    return Jm.T@g@Jm
bad=0; mx1=mx2=0; n=0; worst=9; kinc=0
for _ in range(20000):
    a,b=rng.uniform(-.98,.98,2); rp=10**rng.uniform(-1.5,1); m=(rp**2+a*a)*(rp**2+b*b)*(1+rp**2)/(2*rp*rp); T=(rp*(1+rp*rp)*(1/(rp*rp+a*a)+1/(rp*rp+b*b))-1/rp)/(2*np.pi)
    if T<=1e-4: continue
    x=rp**2*(1+10**rng.uniform(-2.5,4)); g=metric(np.sqrt(x),a,b,m,np.pi/2); gtt,gtp,gpp=g[0,0],g[0,1],g[1,1]; h=gtp**2-gtt*gpp; xp=rp*rp; Xa=1-a*a
    q=x+1+a*a+xp-b*b*(xp+a*a)*(1+xp)/(xp*(x+b*b)); h2=(x-xp)*q/Xa**2; mx1=max(mx1,abs(h/h2-1)); O=rng.uniform(-3,3); K=-(gtt+2*O*gtp+O*O*gpp); K2=1+(1-O*O)*(x+a*a)/Xa-2*m*(1-a*O)**2/(Xa**2*(x+b*b)); mx2=max(mx2,abs(K-K2)/(1+abs(K2))*1); n+=1
    O=rng.uniform(-1,1); f=lambda x:(x-xp)*(x+1+a*a+xp-b*b*(xp+a*a)*(1+xp)/(xp*(x+b*b)))/Xa**2; k=lambda x:1+(1-O*O)*(x+a*a)/Xa-2*m*(1-a*O)**2/(Xa**2*(x+b*b))
    if k(x)>1e-9:
        d=1e-6*(x-xp); L=(np.log(f(x+d)*k(x+d))-np.log(f(x-d)*k(x-d)))/(2*d)*(x-xp); worst=min(worst,L)
print('%d random holes: max rel. dev. of -det h %.1e, of |K|^2 %.1e;  smallest (x-x+) dln[(-det h)|K|^2]/dx for |Omega|<=1: %.4f'%(n,mx1,mx2,worst))
# (5.1): corner a->-1, x->infinity, X^2=x/(2(1+a)), lambda=2m/(x(1+a)^2)
for lam in (.1,1/3,.45):
    for (ea,X2) in ((1e-5,1e4),(1e-6,1e5)):
        x=2*ea*X2; a=-(1-ea)
        # b=0: 2m = lam x ea^2 ; horizon from m=(r^2+a^2)(1+r^2)/2 (b=0) -> needs m>=a^2/2; not possible for tiny m, so b=0 hole does not exist: report
        m=lam*x*ea*ea/2; print('   lambda=%.3f ea=%g: 2m=%.2e, needs 2m>=a^2 b^0=%.3f for b=0 (r+>=0) ->'%(lam,ea,2*m,a*a),'consistent' if 2*m>=a*a else 'x must be >> : X^2 >= %.1e'%(a*a/(lam*2*ea**3)))
