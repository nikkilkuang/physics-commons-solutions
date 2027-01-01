"""o2: Section 4.5.  A. Remark 2: linearized equation and its solution, distance at which the graph leaves S, size of |tr K| r^3.
B. Remark 3: (4.13), (4.14) from scratch, own closed example (own w, chi, parameters), embeddedness, acausality, h null, H>=0, sign of tr_S K, McShane constant L<1.
C. Remark 2, last sentence: for K = lam*g, H = |tr K| = 2|lam| IS an Euler equation (area - 2|lam| volume).
"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import sympy as sp, numpy as np, mpmath as mp
from scipy.integrate import cumulative_trapezoid
ok=True
def chk(n,c,e=''):
    global ok; ok&=bool(c); print(f'  {n:112s} {str(e):>14s} {"ok" if c else "FAIL"}')
# ---- A.  metric dt^2 + e^{2 phi(t)} (dx^2+dy^2): R = -4 phi'' - 6 phi'^2, H(t) = 2 phi'; minimal graph linearized at u = 0
x,y,ep,H,kap,rr=sp.symbols('x y epsilon H_S kappa rho',positive=True); t=sp.symbols('t')
u=sp.Function('u')(x,y)
# area of the graph t = ep*u in dt^2+e^{2 phi}(dx^2+dy^2): integrand e^{2phi} sqrt(1+e^{-2phi} ep^2 |Du|^2)
p1,p2=sp.symbols('p1 p2')                      # phi'(0), phi''(0)
phi=lambda s: p1*s+p2*s**2/2
Lag=sp.exp(2*phi(ep*u))*sp.sqrt(1+sp.exp(-2*phi(ep*u))*ep**2*(u.diff(x)**2+u.diff(y)**2))
Lag2=sp.series(Lag,ep,0,3).removeO().coeff(ep,2); Lag1=sp.diff(Lag,ep).subs(ep,0)
EL=lambda L,f: sp.simplify(sp.diff(L,f)-sum(sp.diff(sp.diff(L,f.diff(v)),v) for v in (x,y)))
first=EL(sp.expand(Lag1.doit()),u); second=EL(sp.expand(Lag2.doit()),u)
R0=-4*p2-6*p1**2                                # scalar curvature at t = 0 (flat leaves)
lin=sp.simplify(first+second)                   # = H_S - Lap u + (1/2)(-R + |A|^2 + H^2 ...) u
target=2*p1-(u.diff(x,2)+u.diff(y,2))+(2*p2+4*p1**2)*u
chk('A  first+second variation of area: H_S - Lap u + (2 phi\'\'+4 phi\'^2) u',sp.simplify(lin-target)==0)
chk("A  2 phi''+4 phi'^2 = -R/2 + phi'^2 = kappa^2/2 + O(H_S^2), so Lap u = H_S + kappa^2 u/2",sp.simplify(2*p2+4*p1**2-(-R0/2+p1**2))==0)
U=2*H/kap**2*(sp.besseli(0,kap*rr/sp.sqrt(2))-1)
lap=sp.diff(U,rr,2)+sp.diff(U,rr)/rr
e=sp.simplify((lap-H-kap**2*U/2).rewrite(sp.besseli)); num=[abs(sp.N(e.subs({H:2,kap:k0,rr:r0}),30)) for k0 in (3,50) for r0 in (sp.Rational(1,7),1)]
chk('A  (2H/kappa^2)(I_0(kappa rho/sqrt2)-1) solves it, u(0)=u\'(0)=0',max(num)<1e-15,max(num))
mp.mp.dps=30; rat=[]
for k0 in (1e3,1e5,1e8,1e12):
    f=lambda q: mp.log(4/mp.mpf(k0)**2)+mp.log(mp.besseli(0,q)-1)      # u = 1 at q = kappa rho/sqrt 2, H_S = 2
    q=mp.findroot(f,(1.5*mp.log(k0),4*mp.log(k0)+5),solver='anderson',tol=1e-15); rat.append(q*mp.sqrt(2)/mp.log(k0))
chk('A  rho(u=1)*kappa/log(kappa) stays bounded and bounded below (kappa = 1e3..1e12)',2<min(rat) and max(rat)<5,[mp.nstr(v,4) for v in rat])
# ---- B.
s=sp.symbols('s'); rh=sp.Function('rho')(s); uu=sp.Function('u')(s); sub={uu.diff(s):1/rh}
rp=rh.diff(s); z1=-sp.cosh(uu)+rp*sp.sinh(uu); t1=sp.sinh(uu)-rp*sp.cosh(uu)
S=lambda q: sp.simplify(sp.expand(sp.simplify(q.subs(sub)).rewrite(sp.exp)))
lam=rh.diff(s,2)-(1-rp**2)/rh
lapl=lambda f1,f0: (rh*f1).diff(s)/rh-(f0 if f0 is not None else 0)      # Laplacian of X on the surface with metric ds^2+rho^2 dphi^2
h=[lapl(rp,1/rh),lapl(z1,None),lapl(t1,None)]
chk('B  (4.13): rho\'^2+z\'^2-t\'^2 = 1',S(rp**2+z1**2-t1**2-1)==0)
chk('B  (4.14): Laplacian of the position vector = [rho\'\'-(1-rho\'^2)/rho](1, sinh u, -cosh u)',all(S(a-b)==0 for a,b in zip(h,(lam,lam*sp.sinh(uu),-lam*sp.cosh(uu)))))
u0,a,b=1.0,1.3,0.8; N=200001
U_=np.linspace(-u0,u0,N); X_=U_/u0
with np.errstate(all='ignore'): w=-np.tanh(a*X_/np.maximum(1-X_**2,1e-300))
w[0],w[-1]=1.0,-1.0
lr=np.concatenate([[0],cumulative_trapezoid(w,U_)]); lr-=lr[N//2]; rho=np.exp(lr); r1=rho[0]
zu=rho*(-np.cosh(U_)+w*np.sinh(U_)); tu=rho*(np.sinh(U_)-w*np.cosh(U_))
z=np.concatenate([[0],cumulative_trapezoid(zu,U_)]); z-=z[N//2]; tt=np.concatenate([[0],cumulative_trapezoid(tu,U_)]); tt-=tt[N//2]
q=np.linspace(0,1,40001)
with np.errstate(all='ignore'): chi=1-np.exp(-b*q**2/np.maximum(1-q**2,1e-300))
chi[-1]=1.0
with np.errstate(all='ignore'): zr=-np.exp(u0)*np.where(q>0,chi/np.maximum(q,1e-300),0.0)
ztop=np.concatenate([[0],cumulative_trapezoid(zr,q*r1)]); ztop=ztop-ztop[-1]+z[0]; ttop=ztop-z[0]+tt[0]
zbot=-ztop[::-1]; zbot=zbot; tbot=-(zbot-z[-1])+tt[-1]
P=np.vstack([np.concatenate([q*r1,rho[1:-1],(q*r1)[::-1]]),np.concatenate([ztop,z[1:-1],zbot]),np.concatenate([ttop,tt[1:-1],tbot])])
chk('B  own example u0=1, a=1.3, b=0.8: profile closed and symmetric (junction mismatch)',abs(zbot[0]-z[-1])+abs(tbot[0]-tt[-1])<1e-9,f'{abs(zbot[0]-z[-1])+abs(tbot[0]-tt[-1]):.1e}')
chk('B  z nonincreasing, t-z nondecreasing, t+z nonincreasing along the whole profile',np.diff(P[1]).max()<1e-13 and np.diff(P[2]-P[1]).min()>-1e-12 and np.diff(P[2]+P[1]).max()<1e-12)
idx=np.unique(np.concatenate([np.linspace(0,P.shape[1]-1,3500).astype(int)])); Q=P[:,idx]
D=[Q[i][:,None]-Q[i][None,:] for i in range(3)]; den=np.sqrt(D[0]**2+D[1]**2); m=den>0
ratio=(np.abs(D[2])[m]/den[m]).max(); chk('B  max |dt|/|dx| over all pairs in one half plane (the worst case, same phi) = L < 1',ratio<1,f'{ratio:.5f}')
c0=w*0; wu=np.gradient(w,U_); rho2=wu/rho-(1-w**2)/rho
chk('B  rho\'\'-(1-rho\'^2)/rho <= 0 on the middle part; (rho z_rho)_rho <= 0 on the top cap',rho2.max()<1e-6 and np.diff(q*r1*zr).max()<1e-13)
# H and tr_S K of S in a slice: normal plane basis; take the future unit normal n = any unit timelike vector normal to S, nu = unit spacelike normal, <n,nu> = 0
rng=np.random.default_rng(5); bad=0; signs={'mid':set(),'top':set(),'bot':set()}
def HK(hv,Xs,ref,boost):
    # normal plane of S inside the (rho,z,t) half plane bundle: vectors orthogonal to Xs (spacelike unit tangent)
    et=np.array([0,0,1.0]); g=np.diag([1,1,-1.0]); n=et-(et@g@Xs)*Xs; n/=np.sqrt(-(n@g@n))
    nu=np.array([-Xs[1],Xs[0],0.0]); nu=nu-(nu@g@Xs)*Xs+(nu@g@n)*n; nu/=np.sqrt(nu@g@nu)
    if nu[:2]@ref<0: nu=-nu
    n2=np.cosh(boost)*n+np.sinh(boost)*nu; nu2=np.cosh(boost)*nu+np.sinh(boost)*n
    return -(hv@g@nu2), (hv@g@n2)*(-1)*(-1)        # H = -<h,nu>, tr_S K = sum <D_e n,e> = -<h,n>  (sign fixed below)
for i in np.linspace(2000,N-2001,400).astype(int):
    Xs=np.array([w[i],-np.cosh(U_[i])+w[i]*np.sinh(U_[i]),np.sinh(U_[i])-w[i]*np.cosh(U_[i])]); hv=rho2[i]*np.array([1,np.sinh(U_[i]),-np.cosh(U_[i])])
    for bst in rng.normal(size=3):
        Hh,Pm=HK(hv,Xs,np.array([-Xs[1],Xs[0]]),bst); Pp=-Pm
        if abs(Hh-abs(Pp))>1e-9*(1+abs(Hh)) or Hh<-1e-9: bad+=1
        if abs(Pp)>1e-6: signs['mid'].add(np.sign(Pp))
for i in range(2000,39000,200):
    q0=q[i]; rz=np.gradient(q*r1*zr,q*r1)[i]/(q0*r1) if i==2000 else (q[i+1]*r1*zr[i+1]-q[i-1]*r1*zr[i-1])/((q[i+1]-q[i-1])*r1)/(q0*r1)
    for sg,name in ((1,'top'),(-1,'bot')):
        zp=zr[i]*sg; hv=(rz*sg)*np.array([0,1.0,sg]); Xs=np.array([1.0,zp,sg*zp]); ref=np.array([-zp,1.0])*sg
        for bst in rng.normal(size=3):
            Hh,Pm=HK(hv,Xs,ref,bst); Pp=-Pm
            if abs(Hh-abs(Pp))>1e-9*(1+abs(Hh)) or Hh<-1e-9: bad+=1
            if abs(Pp)>1e-6: signs[name].add(np.sign(Pp))
chk('B  H = |tr_S K| >= 0 (outward normal) for random spacelike slices through S, middle part and both caps',bad==0,bad)
chk('B  tr_S K has one sign on the middle part and the other one on both caps (it changes sign)',len(signs['mid'])==1 and signs['top']==signs['bot'] and signs['top']!=signs['mid'],signs)
# ---- C.
R=sp.symbols('R',positive=True); l=sp.symbols('lam',positive=True)
chk('C  K = lam g: H = 2 lam is the Euler equation of area - 2 lam volume (spheres: d/dR = 0 iff 2/R = 2 lam)',sp.solve(sp.diff(4*sp.pi*R**2-2*l*sp.Rational(4,3)*sp.pi*R**3,R),R)==[1/l])
print('ALL PASS' if ok else 'FAILURE')
