#!/usr/bin/env python3
"""Checks for Sections 2 and 3 of solution.md (Theorem 2, data with H < 0 somewhere).
In the supplement these are Lemmas 4.1, 4.3, 4.4, 4.5, 4.6 of its Section 4 (Theorem 4 there).

 (a) symbolic: scalar curvature of ds^2 + f(s)^2 g_{S^2} with f'^2 = 1 - f^2 - 2m(f)/f is 6 + 4m'(f)/f^2;
     conformal formulas for R and for the mean curvature; trace formula used in Lemma 2.4
 (b) numeric: an explicit neck of Lemma 2.3 (r' = 0.45): V > 0 on (rho_*, 2 rho_1], one zero, R >= 2, f reaches sin r'
 (c) Lemma 2.1 on examples: exterior = R^3 minus unit ball and Schwarzschild-like (1+mu/|x|)^4 delta with cut-off:
     R(g_P) >= 0, exact boundary data, smooth at infinity
 (d) Lemmas 3.1, 3.2 on an example: P = flat unit ball (H = -2 at the north pole): random planes, trace of Hess phihat < 0,
     and the three bounds used in the proof of Lemma 3.2
 (e) Lemma 2.4: random points and planes for g_lambda
Runs in about 5 s.  Usage: python3 negative_H_check.py
"""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng = np.random.default_rng(20261230)
ok = True
def check(name, cond, info=""):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ")+name, info)

# ---------- (a) symbolic ----------
s,th,ph = sp.symbols('s theta phi', positive=True)
def scal(G, X):
    n=len(X); Gi=G.inv()
    Gam=[[[sum(Gi[i,l]*(sp.diff(G[l,j],X[k])+sp.diff(G[l,k],X[j])-sp.diff(G[j,k],X[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    def ric(j,k):
        return sum(sp.diff(Gam[i][j][k],X[i]) for i in range(n))-sum(sp.diff(Gam[i][j][i],X[k]) for i in range(n)) \
             +sum(Gam[i][i][l]*Gam[l][j][k] for i in range(n) for l in range(n))-sum(Gam[i][k][l]*Gam[l][j][i] for i in range(n) for l in range(n))
    return sum(Gi[j,k]*ric(j,k) for j in range(n) for k in range(n))
f=sp.Function('f')(s)
R=sp.simplify(scal(sp.diag(1,f**2,f**2*sp.sin(th)**2),[s,th,ph]))
R0=-4*sp.diff(f,s,2)/f+2*(1-sp.diff(f,s)**2)/f**2
check("(a1) R of a warped product", sp.simplify(R-R0)==0)
rho=sp.symbols('rho',positive=True); m=sp.Function('m')(rho)
V=1-rho**2-2*m/rho
R1=-4*(sp.diff(V,rho)/2)/rho+2*(1-V)/rho**2
check("(a2) R = 6 + 4 m'/rho^2 if f'^2 = V(f)", sp.simplify(R1-(6+4*sp.diff(m,rho)/rho**2))==0)
x,y,z=sp.symbols('x y z',real=True)
u=sp.Function('u')(x,y,z)
Ru=scal(sp.diag(u**4,u**4,u**4),[x,y,z])
check("(a3) R(u^4 delta) = -8 u^-5 Lap u", sp.simplify(Ru+8*u**-5*(sp.diff(u,x,2)+sp.diff(u,y,2)+sp.diff(u,z,2)))==0)
# mean curvature of {z=0} in u^4 delta w.r.t. +z : (1/sqrt g) d_z( sqrt g N^z ), N^z = u^-2
Hc=sp.simplify(u**-6*sp.diff(u**6*u**-2,z))
check("(a4) mean curvature of v^4 g: v^-2(H + 4 v^-1 dv/dN) (H=0 plane)", sp.simplify(Hc-u**-2*4*sp.diff(u,z)/u)==0)
# trace formula: g = e^{2w} delta, plane with unit normal n
w=sp.Function('w')(x,y,z); phc=x**2+y**2-z**2/2; X=[x,y,z]
G=sp.exp(2*w)*sp.eye(3); Gi=G.inv()
Hess=sp.Matrix(3,3,lambda i,j: sp.diff(phc,X[i],X[j])-sum(sum(Gi[k,l]*(sp.diff(G[l,i],X[j])+sp.diff(G[l,j],X[i])-sp.diff(G[i,j],X[l])) for l in range(3))/2*sp.diff(phc,X[k]) for k in range(3)))
n1,n2,n3=sp.symbols('n1 n2 n3',real=True); n=sp.Matrix([n1,n2,n3])
tr=(Hess.trace()-(n.T*Hess*n)[0])
dn=lambda F: n1*sp.diff(F,x)+n2*sp.diff(F,y)+n3*sp.diff(F,z)
target=3-(2*n1**2+2*n2**2-n3**2)+2*dn(w)*dn(phc)
diff=sp.expand(tr-target).subs(n1**2,1-n2**2-n3**2)
check("(a5) trace formula of Lemma 2.4", sp.simplify(sp.expand(diff))==0)

# ---------- (b) neck ----------
def bump_int(a,b):
    g=lambda t: np.exp(-1/((t-a)*(b-t))) if a<t<b else 0.0
    c=quad(g,a,b,limit=200)[0]
    return g,c
rp=0.45; r1=0.5*np.sin(rp); m0=r1**3/10
# m' = -rho^2 * (smooth plateau function) with total m0
def plate(t):   # smooth, support (0,1), values in [0,1]
    def st(q): return 0.0 if q<=0 else (1.0 if q>=1 else 1/(1+np.exp(1/q-1/(1-q))))
    return st(t/0.2)*st((1-t)/0.2)
I=quad(lambda q: q*q*plate((q-r1/2)/(r1/2)),r1/2,r1,limit=200)[0]
fac=m0/I
check("(b1) mass function with -rho^2 <= m' <= 0 exists", fac<1, "factor %.3f"%fac)
def mp(q): return -fac*q*q*plate((q-r1/2)/(r1/2)) if r1/2<q<r1 else 0.0
grid=np.linspace(r1/2,r1,4001); mpv=np.array([mp(q) for q in grid])
cum=np.concatenate([[0],np.cumsum((mpv[1:]+mpv[:-1])/2*np.diff(grid))])
def mm(q):
    if q<=r1/2: return m0
    if q>=r1: return 0.0
    return m0+np.interp(q,grid,cum)
VV=lambda q: 1-q*q-2*mm(q)/q
qs=np.linspace(m0*0.5,2*r1,40001); vs=np.array([VV(q) for q in qs])
zeros=np.sum((vs[:-1]<0)&(vs[1:]>=0)); changes=np.sum(np.sign(vs[:-1])!=np.sign(vs[1:]))
rst=brentq(VV,m0,r1/2*0.9)
check("(b2) V has exactly one zero on (0,2 rho_1]", zeros==1 and changes==1, "rho_* = %.6g (2m0 = %.6g)"%(rst,2*m0))
Rn=np.array([6+4*mp(q)/q**2 for q in np.linspace(rst,2*r1,20001)])
check("(b3) R >= 2 on the neck", Rn.min()>=2-1e-9, "min R = %.4f"%Rn.min())
def rhs(t,Y):
    q=Y[0]; Vp=-2*q-2*mp(q)/q+2*mm(q)/q**2
    return [Y[1],0.5*Vp]
ev=lambda t,Y: Y[0]-2*r1
ev.terminal=True
sol=solve_ivp(rhs,[0,3],[rst,0.0],events=ev,rtol=1e-10,atol=1e-13,max_step=2e-3)
fe,fpe=sol.y[0,-1],sol.y[1,-1]
check("(b4) f reaches sin r' with slope cos r'", abs(fe-np.sin(rp))<1e-9 and abs(fpe-np.cos(rp))<1e-6, "s_1 = %.4f, f' - cos r' = %.1e"%(sol.t[-1],fpe-np.cos(rp)))
check("(b5) f increasing for s > 0", np.all(np.diff(sol.y[0])>0))
print("all PASS so far" if ok else "SOME CHECK FAILED")
if not ok: raise SystemExit(1)

# ---------- (c) closing an exterior: g_1 = (1+mu/r)^4 delta on r >= 1 (radial, so everything is an ODE in r) ----------
mu=0.3; vr=2000.0
def chi(q):      # 1 for q<=1, 0 for q>=2
    t=np.clip(q-1,0,1); 
    with np.errstate(divide='ignore',over='ignore',invalid='ignore'):
        a=np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0.0); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-300)),0.0)
    return b/(a+b)
N=400001
lr=np.linspace(0,np.log(4*vr),N); r=np.exp(lr); h=lr[1]-lr[0]
U=(1+chi(r/vr)*((1+mu/r)**4-1))**0.25
d1=lambda F: np.gradient(F,h,edge_order=2)          # d/dlog r
lap=lambda F: (d1(d1(F))+d1(F))/r**2                  # flat Laplacian of a radial function
Rhat=-8*U**-5*lap(U); Rhat[r>2.0001*vr]=0.0
from scipy.integrate import cumulative_simpson
g=1/(r*U**2)                                          # dw/dlog r = -const * g (g-hat-harmonic)
I=cumulative_simpson(g,x=lr,initial=0); tail=1/r[-1]
tot=I[-1]+tail
wv=(tot-I)/tot                                        # w=1 at r=1, w -> 0
dw2=(g/tot)**2/r**2/U**4                              # |dw|^2 in g-hat
A=(r>vr)&(r<2*vr)
need=np.max(np.where(A,-Rhat*wv/(8*dw2),0.0))         # need -f''/kappa_0 >= need on I_rho (f <= kappa_0 w)
Il,Ir=wv[A].min(),wv[A].max()
drop=need*(Ir-Il)
# k: 1 near 0, slope -K on I_rho, linear to 0 at t=1
K=1.5*need+1e-9
t0=Il/4; ta=Il/2
def st5(q): q=np.clip(q,0,1); return q
# k' piecewise: smooth ramps (C^1 is enough for the test): k' = 0 on [0,t0], ramps to -K' on [ta, Ir*1.5], then to slope kend up to t=1
tt=np.concatenate([np.linspace(0,3*Ir,200001),np.linspace(3*Ir,1,200001)[1:]])
kp=np.interp(tt,[0,t0,ta,1.5*Ir,3*Ir,1],[0,0,-K,-K,-1.0,-1.0])
kint=np.concatenate([[0],np.cumsum((kp[1:]+kp[:-1])/2*np.diff(tt))])
slope=(1+0*kint[-1])
kend=-(1+np.interp(3*Ir,tt,kint)+ (0))/(1-3*Ir)       # rescale last slope so that k(1)=0
kp=np.interp(tt,[0,t0,ta,1.5*Ir,3*Ir,1],[0,0,-K,-K,kend,kend])
kint=1+np.concatenate([[0],np.cumsum((kp[1:]+kp[:-1])/2*np.diff(tt))])
corr=kint[-1]; mask=tt>=3*Ir
kp=np.where(mask,kp-corr/(1-3*Ir),kp); kint=1+np.concatenate([[0],np.cumsum((kp[1:]+kp[:-1])/2*np.diff(tt))])
fint=np.concatenate([[0],np.cumsum((kint[1:]+kint[:-1])/2*np.diff(tt))]); k0=1/fint[-1]
fw=k0*np.interp(wv,tt,fint); f2=k0*np.interp(wv,tt,kp)
num=-8*f2*dw2+Rhat*fw                                 # v^5 R(g_P)
scale=np.abs(8*f2*dw2)+np.abs(Rhat*fw)+1e-300
check("(c1) k in [0,1], decreasing, k(1)=0", abs(kint[-1])<1e-9 and np.all(np.diff(kint)<=1e-15), "relative drop on I_rho = %.4f"%drop)
check("(c2) R(g_P) >= 0", np.min(num/scale)>=-1e-6, "min of v^5 R / scale = %.2e, min of R(g-hat) rho^3 on A_rho = %.3f"%(np.min(num/scale),Rhat[A].min()*vr**3))
check("(c3) R(g_P) > 0 at the boundary", num[0]>0, "%.4f"%num[0])
vfull=fw; Hhat=lambda F: (2+4*d1(F)[0]/F[0])/F[0]**2  # mean curvature of r=1 for F^4 delta, F^4 = g_rr at r=1
check("(c4) boundary data unchanged", abs(vfull[0]-1)<1e-9 and abs(Hhat(U*vfull)-Hhat(U))<2e-4, "H = %.6f, H_P = %.6f"%(Hhat(U),Hhat(U*vfull)))
hh=wv[-2000:]*r[-2000:]
check("(c5) Kelvin transform constant near infinity (radial case)", np.ptp(hh)/hh.mean()<1e-6, "h = %.6f"%hh.mean())

# ---------- (d) barrier on the flat unit ball at the north pole ----------
Lz,z0=2.0,0.2; rho0=0.3
r3=sp.sqrt(x**2+y**2+z**2); zz=1-r3; XX=(x**2+y**2)/r3**2
def hess_fn(F):
    H=sp.hessian(F,(x,y,z)); return sp.lambdify((x,y,z),[H[0,0],H[1,1],H[2,2],H[0,1],H[0,2],H[1,2]],'numpy')
def tr_plane(H,n):
    H=[np.broadcast_to(np.asarray(q,float),n[0].shape) for q in H]
    return H[0]+H[1]+H[2]-(H[0]*n[0]**2+H[1]*n[1]**2+H[2]*n[2]**2+2*(H[3]*n[0]*n[1]+H[4]*n[0]*n[2]+H[5]*n[1]*n[2]))
Npt=400000
def sample(Npt):
    r2=rng.uniform(1-z0,1,Npt); q=rho0*np.sqrt(rng.uniform(0,1,Npt)); al=rng.uniform(0,2*np.pi,Npt)
    P=np.array([r2*q*np.cos(al),r2*q*np.sin(al),r2*np.sqrt(1-q**2)])
    n=rng.normal(size=(3,Npt)); half=Npt//2
    n[:,:half]=P[:,:half]/np.linalg.norm(P[:,:half],axis=0)+0.3*rng.normal(size=(3,half))*rng.uniform(0,1,half)
    return P,n/np.linalg.norm(n,axis=0)
P,n=sample(Npt)
h0=2.0; h1=Lz*h0*np.exp(-Lz*z0)/2
t1=tr_plane(hess_fn(1-sp.exp(-Lz*zz))(*P),n); tX=np.abs(tr_plane(hess_fn(XX)(*P),n)).max()
check("(d1) tr Hess(1-exp(-Lz)) <= -2 h_1", t1.max()<=-2*h1+1e-9, "max %.4f, -2h_1 = %.4f"%(t1.max(),-2*h1))
a0=h1/(1.2*tX); phi0=min(1-np.exp(-Lz*z0),a0*rho0**2)
t=-np.log(1-phi0/8)/Lz*0.9
a=(0,0,1-t)
rr=(t/2)**2*0.25; beta=phi0/np.log(1/rr); rplus=np.sqrt(rr)
ss=sp.sqrt(x**2+y**2+(z-a[2])**2)
phit=1-sp.exp(-Lz*zz)+a0*XX; phih=phit-beta*sp.log(ss)
# points: uniform in the neighbourhood and concentrated around a (log-uniform distances)
P2=P.copy(); half=Npt//2
dirv=rng.normal(size=(3,half)); dirv/=np.linalg.norm(dirv,axis=0); dist=np.exp(rng.uniform(np.log(rr),np.log(0.15),half))
P2[:,:half]=np.array(a)[:,None]+dirv*dist
rad=np.linalg.norm(P2,axis=0); inside=(rad<=1)&(rad>=1-z0)&((P2[0]**2+P2[1]**2)/rad**2<=rho0**2)&(np.linalg.norm(P2-np.array(a)[:,None],axis=0)>=rr)
th=tr_plane(hess_fn(phih)(*P2),n)[inside]
check("(d2) tr Hess phihat < 0 for all sampled planes", th.max()<0, "max %.4f (%d samples), t = %.4f, r = %.2e, beta = %.4f"%(th.max(),inside.sum(),t,rr,beta))
ft=sp.lambdify((x,y,z),phih,'numpy')
val=ft(*P2)
rad=np.linalg.norm(P2,axis=0)
# boundary pieces
al=rng.uniform(0,2*np.pi,20000); r2=rng.uniform(1-z0,1,20000)
B1=np.array([r2*rho0*np.cos(al),r2*rho0*np.sin(al),r2*np.sqrt(1-rho0**2)])
q=rho0*np.sqrt(rng.uniform(0,1,20000)); B2=(1-z0)*np.array([q*np.cos(al),q*np.sin(al),np.sqrt(1-q**2)])
D=rng.normal(size=(3,20000)); D/=np.linalg.norm(D,axis=0)
B3=np.array(a)[:,None]+rr*D; B4=np.array(a)[:,None]+rplus*D
zs=np.linspace(0,t-rplus,2000); B5=np.array([0*zs,0*zs,1-zs])
check("(d3) phihat >= phi_0 on X=rho_0^2, z=z_0, s=r", min(ft(*B1).min(),ft(*B2).min(),ft(*B3).min())>=phi0-1e-12, "phi_0 = %.4f, minima %.4f %.4f %.4f"%(phi0,ft(*B1).min(),ft(*B2).min(),ft(*B3).min()))
check("(d4) phihat < phi_0 on the sphere s=r_+ and on the segment", max(ft(*B4).max(),ft(*B5).max())<phi0, "maxima %.4f %.4f"%(ft(*B4).max(),ft(*B5).max()))

# ---------- (e) Lemma 2.4 ----------
lam=0.01
tg=np.linspace(0,0.125,4001); thv=np.where(tg<0.125,np.exp(-1/np.maximum(1-(tg/0.125)**2,1e-12)),0.0)*400
M=np.concatenate([[0],np.cumsum((thv[1:]*tg[1:]**2+thv[:-1]*tg[:-1]**2)/2*np.diff(tg))])   # int theta t^2
q0=M[-1]; pot=np.concatenate([[0],np.cumsum((thv[1:]*tg[1:]+thv[:-1]*tg[:-1])/2*np.diff(tg))])
def psi0(d): return np.where(d>=0.125,q0/d,np.interp(d,tg,M)/np.maximum(d,1e-9)+pot[-1]-np.interp(d,tg,pot))
def dpsi0(d): return -np.where(d>=0.125,q0,np.interp(d,tg,M))/np.maximum(d,1e-9)**2
Np=400000
R_=np.exp(rng.uniform(np.log(0.01),np.log(1e4),Np)); D=rng.normal(size=(3,Np)); D/=np.linalg.norm(D,axis=0)
cen=rng.integers(0,3,Np)-1; PP=D*R_; PP[2]+=cen
n=rng.normal(size=(3,Np)); n/=np.linalg.norm(n,axis=0)
E=np.array([0,0,1.0])[:,None]; dp=np.linalg.norm(PP-E,axis=0); dm=np.linalg.norm(PP+E,axis=0)
psi=psi0(dp)+psi0(dm); gpsi=dpsi0(dp)*(PP-E)/np.maximum(dp,1e-12)+dpsi0(dm)*(PP+E)/np.maximum(dm,1e-12)
gw=2*lam*gpsi/(1+lam*psi); gphi=np.array([2*PP[0],2*PP[1],-PP[2]])
trq=1+3*n[2]**2+2*np.sum(gw*n,axis=0)*np.sum(gphi*n,axis=0)
check("(e) tr Hess phi_c > 0 for g_lambda", trq.min()>0.5, "lambda = %.3g, q_0 = %.3g, mass = %.3g, min = %.4f"%(lam,q0,4*lam*q0,trq.min()))
print("ALL PASS" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
