"""c3: explicit examples in which g(lambda,mu), s^+, s^- are known, compared with (4.12)  (q_i replaced by its exact value Q_i(1)).
E1: X = (R^2/L Z^2 x R or T^3) minus the ball of radius rho,  Gamma_0 = flat torus {z = z0}, N_0 = e_z.  Minimizers: planes outside the ball at height +lambda rho
    (f = 1 between plane and Gamma_0, wetted cap above: type +) or -mu rho (f = -1: type -).  chi(Sigma) = -1, H_S = 2/rho.
E2: X = (T^2 minus disc) x S^1_l, class 2[a]: two copies of the same strip (m = 2) if lambda < mu, or one strip of type + and one of type -.
E3: X = (T^2 minus disc) x S^1_l, class [a]+[b]: two strips, each with ONE boundary curve of type + and ONE of type -  (f = 1 on the NE arc, f = -1 on the SW arc).
"""
import numpy as np, sympy as sp, sys
from scipy.optimize import minimize
ok=True
def chk(name,c):
    global ok; ok&=bool(c); print(('ok   ' if c else 'FAIL ')+name)
la,mu,rho,l=sp.symbols('lambda mu rho l',positive=True)
# E1
c=sp.symbols('c')
P=-sp.pi*(rho**2-c**2)+la*2*sp.pi*rho*(rho-c)          # |plane outside ball| - L^2 + lambda*|cap above|
c0=sp.solve(sp.diff(P,c),c)[0]; G=sp.simplify(P.subs(c,c0)); splus=sp.simplify(2*sp.pi*rho*(rho-c0))
chk(f'E1: optimal height {c0}, g - L^2 = {sp.factor(G)}, dg/dlambda = s^+',sp.simplify(sp.diff(G,la)-splus)==0)
sing=sp.sqrt(1-la**2); ell=2*sp.pi*sp.sqrt(rho**2-c0**2)
u=sp.simplify(ell/sing); Q1=2*sp.pi*(-1)+(2/rho)*u     # 2 pi chi - 1/2 int(R+|A|^2) + int H_S/sin
chk(f'E1: -g_ll = {sp.simplify(-sp.diff(G,la,2))}  equals u^2/Q(1) = {sp.simplify(u**2/Q1)}  (equality in (4.12))',sp.simplify(-sp.diff(G,la,2)-u**2/Q1)==0)
# text version with q = 2 pi + 3 u, for H_S < 3 i.e. rho > 2/3
q=2*sp.pi+3*u
chk('E1: with q_i of the text (rho=1): -g_ll >= u^2/q',float((-sp.diff(G,la,2)-u**2/q).subs({rho:1,la:0.5}))>=0)
# E2: h(p) = -2 rho sqrt(1-p^2) + p rho (pi-2 asin p)   (length of a strip minus b, plus price*wetted arc)
p=sp.symbols('p',positive=True)
h=-2*rho*sp.sqrt(1-p**2)+p*rho*(sp.pi-2*sp.asin(p))
g2=2*l*h.subs(p,la)            # m = 2, both sheets of type +  (lambda <= mu)
s2=sp.diff(g2,la)
chk('E2: s^+ = 2 * l * rho (pi - 2 asin lambda)',sp.simplify(s2-2*l*rho*(sp.pi-2*sp.asin(la)))==0)
u=2*l/sing; Q1=u/rho            # chi = 0, flat strip, H_S = 1/rho
chk('E2: -g_ll = m u^2/Q(1) with m = 2 (equality, so the factor m_i is right)',sp.simplify(-sp.diff(g2,la,2)-2*u**2/Q1)==0)
chk('E2: h is increasing (h(lambda) < h(mu) for lambda < mu: the double sheet of type + is cheaper than one + and one -)',all(float(sp.diff(h,p).subs({p:t,rho:1}))>0 for t in (0.1,0.5,0.9,0.999)))
# E3 numerically, critical point of the 4-angle function, any a,b,rho
def P3(x,lam,m,a,b,r):
    t1,t2,f1,f2=x
    A=r*np.array([np.cos(t1),np.sin(t1)]); B=np.array([0,b])+r*np.array([np.cos(t2),np.sin(t2)])
    C=r*np.array([np.cos(f1),np.sin(f1)]); D=np.array([a,0])+r*np.array([np.cos(f2),np.sin(f2)])
    return np.hypot(*(A-B))+np.hypot(*(C-D))+lam*r*(t1-f1)+m*r*(t2+2*np.pi-f2)
def crit(lam,m,a,b,r):
    x0=np.array([np.pi/2-.3*lam,-np.pi/2-.3*m,.3*lam,np.pi+.3*m])
    # Newton with finite differences
    x=x0.copy()
    for _ in range(60):
        e=1e-4; n=4; g=np.zeros(n); H=np.zeros((n,n)); I=np.eye(n)*e
        F=lambda y:P3(y,lam,m,a,b,r)
        for i in range(n):
            g[i]=(F(x+I[i])-F(x-I[i]))/(2*e)
            for j in range(n): H[i,j]=(F(x+I[i]+I[j])-F(x+I[i]-I[j])-F(x-I[i]+I[j])+F(x-I[i]-I[j]))/(4*e*e)
        d=np.linalg.solve(H,g); x=x-np.clip(d,-.2,.2)
        if np.abs(d).max()<1e-10: break
    return x,H
rng=np.random.default_rng(5)
for k in range(12):
    a,b=rng.uniform(3,8,2); r=1.0; lam,m=rng.uniform(.1,.65),rng.uniform(.1,.65)
    x,H=crit(lam,m,a,b,r); t1,t2,f1,f2=x
    if np.linalg.eigvalsh(H).min()<=0: print('unstable',a,b,lam,m); continue
    A=r*np.array([np.cos(t1),np.sin(t1)]); B=np.array([0,b])+r*np.array([np.cos(t2),np.sin(t2)]); d=(B-A)/np.hypot(*(B-A))
    # angle at A inside the NE region (f=1): directions: along the circle into the arc = clockwise; along the strip = d
    cw=np.array([np.sin(t1),-np.cos(t1)]); ang=cw@d; ccw=np.array([-np.sin(t2),np.cos(t2)])       # SW arc: from B clockwise (decreasing angle to f2)
    ang2=(-ccw)@(-d)
    Lp=np.array([r,0,-r,0]); Lm=np.array([0,r,0,-r])
    gll=Lp@np.linalg.solve(H,Lp); gmm=Lm@np.linalg.solve(H,Lm)
    e=1e-3; spl=lambda l1,m1:(lambda y:r*(y[0]-y[2]))(crit(l1,m1,a,b,r)[0]); smi=lambda l1,m1:(lambda y:r*(y[1]+2*np.pi-y[3]))(crit(l1,m1,a,b,r)[0])
    fd=-(spl(lam+e,m)-spl(lam-e,m))/(2*e); fdm=-(smi(lam,m+e)-smi(lam,m-e))/(2*e)
    up,um=1/np.sqrt(1-lam**2),1/np.sqrt(1-m**2); Q1=(up+um)/r
    chk(f'E3 a={a:.2f} b={b:.2f} lam={lam:.3f} mu={m:.3f}: cos(gamma)={ang:+.4f} cos(gamma_-)={ang2:+.4f}; -g_ll={gll:.4f} (fd {fd:.4f}) >= 2u+^2/Q1={2*up**2/Q1:.4f}; -g_mm={gmm:.4f} (fd {fdm:.4f}) >= {2*um**2/Q1:.4f} >= one term {um**2/Q1:.4f}',
        abs(ang+lam)<1e-5 and abs(ang2+m)<1e-5 and gll>=2*up**2/Q1*(1-1e-6) and gmm>=2*um**2/Q1*(1-1e-6) and abs(fd-gll)<1e-3*gll and abs(fdm-gmm)<1e-3*gmm)
print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
