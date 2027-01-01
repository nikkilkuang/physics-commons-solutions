"""c5: an explicit COMPLETE asymptotically flat spacelike slice t = F(x) of Minkowski space (F = const outside a ball) that contains the closed
surface S of c3, with H_S = |tr_S K| computed from (g,K) of the slice.  This is the step that Remark 4.6.3 leaves out.
Observation: on S the function t depends on z only, t = tau(z), tau(z) = |z| + const on the caps, |tau'| < 1 in between.
 F_1 = tau(z) - eta*Theta(|z|)*(|z| - zeta~(R)),   S = {|z| = zeta(R)} where Theta != 0   =>  F_1 = t on S;
 for |z| >= z_1:  |grad F_1|^2 = (1-eta)^2 + eta^2 zeta~'^2 < 1 for small eta.
 F = smax( smin(F_1, A - lam sqrt(1+r^2)), B ),  smin/smax = exact min/max when the arguments differ by more than dl; the gradient is a convex combination.
"""
import mpmath as mp, numpy as np, sys
mp.mp.dps=24; ok=True
def chk(n,c,e=''):
    global ok; ok&=bool(c); print(f'  {n:86s} {e} {"ok" if c else "FAIL"}')
k=3; u0=mp.mpf('0.7')
co=[mp.binomial(k,j)*(-1)**j/mp.mpf(2*j+1) for j in range(k+1)]; nrm=mp.fsum(co)
Pk=lambda x: mp.fsum(co[j]*x**(2*j+1) for j in range(k+1))/nrm
IP=lambda x: mp.fsum(co[j]*x**(2*j+2)/(2*j+2) for j in range(k+1))/nrm
W=lambda v: -Pk(v/u0); rho=lambda v: mp.exp(-u0*IP(v/u0))
zu=lambda v: rho(v)*(-mp.cosh(v)+W(v)*mp.sinh(v)); tu=lambda v: rho(v)*(mp.sinh(v)-W(v)*mp.cosh(v))
# z(u), t(u): high order Gauss-Legendre on [0,u] (entire integrands)
xs,ws=np.polynomial.legendre.leggauss(40)
import functools
GLn=[(mp.mpf(0),mp.mpf(0))]
def gl_nodes(n):
    out=[]
    for i in range(n):
        x=mp.cos(mp.pi*(i+mp.mpf(3)/4)/(n+mp.mpf(1)/2))
        for _ in range(60):
            p0,p1=mp.mpf(1),x
            for j in range(2,n+1): p0,p1=p1,((2*j-1)*x*p1-(j-1)*p0)/j
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<mp.mpf(10)**(-mp.mp.dps+2): break
        out.append((x,2/((1-x*x)*dp*dp)))
    return out
GL=gl_nodes(30)
def integ(f,v): return v/2*mp.fsum(w*f(v/2*(x+1)) for x,w in GL)
zm=lambda v: integ(zu,v); tm=lambda v: integ(tu,v)
r1=rho(u0); c=r1*mp.exp(u0); z1=zm(-u0); t1=tm(-u0); cT=t1-z1
G=lambda x: mp.fsum(-(-1)**j*mp.binomial(k+1,j)*x**(2*j)/(2*j) for j in range(1,k+2))
zcap=lambda R: z1+c*(G(mp.mpf(1))-G(R/r1))
def newton(f,df,y,x):
    for _ in range(80):
        d=(f(x)-y)/df(x); x-=d
        if abs(d)<mp.mpf(10)**(-mp.mp.dps+3): return x
    return x
u_of_z=lambda z: newton(zm,zu,z,-z/z1*u0)                        # u decreasing in z
def tau(z):
    a=abs(z); return a+cT if a>=z1 else tm(u_of_z(a))
def step(x):       # C^4 polynomial step 0->1 on [0,1]
    if x<=0: return mp.mpf(0)
    if x>=1: return mp.mpf(1)
    return x**5*(126-420*x+540*x**2-315*x**3+70*x**4)
za,zb=mp.mpf('0.1')*z1,mp.mpf('0.7')*z1
Th=lambda a: step((a-za)/(zb-za))
ua=u_of_z(za); Ra=rho(ua); Rb=(1+Ra)/2                            # zeta~ = zeta for R <= Ra , constant za/1 beyond Rb
u_of_R=lambda R: newton(rho,lambda v: rho(v)*W(v),R,-u0+(R-r1)/(1-r1)*u0*mp.mpf('0.8'))
def zet(R):
    if R<=r1: return zcap(R)
    if R<=Ra: return zm(u_of_R(R))
    if R>=Rb: return za*mp.mpf('0.7')
    s=step((R-Ra)/(Rb-Ra)); return (1-s)*zm(u_of_R(R))+s*za*mp.mpf('0.7')
eta=mp.mpf('0.01')
def F1(R,z):
    a=abs(z); th=Th(a); return tau(z)-(eta*th*(a-zet(R)) if th!=0 else 0)
dl=mp.mpf('0.5')
def habs(x):       # smooth convex, = |x| for |x|>=dl  (C^4: integrate a polynomial sign function)
    if abs(x)>=dl: return abs(x)
    y=x/dl      # h' = odd polynomial with h'(1)=1 flat to 4th order: h' = P_4(y)
    q=[mp.mpf(315)/128,-mp.mpf(420)/128,mp.mpf(378)/128,-mp.mpf(180)/128,mp.mpf(35)/128]
    I=lambda y: mp.fsum(q[j]*y**(2*j+2)/(2*j+2) for j in range(5))
    return dl*(I(y)-I(mp.mpf(1))+1)
smin=lambda a,b:(a+b)/2-habs(a-b)/2; smax=lambda a,b:(a+b)/2+habs(a-b)/2
A,lam,B=mp.mpf(6),mp.mpf('0.9'),mp.mpf(-1)
def F(R,z): return smax(smin(F1(R,z),A-lam*mp.sqrt(1+R*R+z*z)),B)
print('data: r1=%s z1=%s pole z=%s  Ra=%s Rb=%s eta=%s'%tuple(mp.nstr(q,6) for q in (r1,z1,zcap(mp.mpf(0)),Ra,Rb,eta)))
# 1. F = t on S
err=0; pts=[]
for j in range(-9,10): v=u0*j/10; err=max(err,abs(F(rho(v),zm(v))-tm(v)))
for j in range(0,10): R=r1*j/9; err=max(err,abs(F(R,zcap(R))-(zcap(R)+cT)),abs(F(R,-zcap(R))-(zcap(R)+cT)))
chk('F = t on S (29 rings)',err<1e-18,mp.nstr(err,2))
# 2. |grad F| < 1 everywhere: dense vectorised evaluation of the EXACT gradient formula (splines only for tau', zeta~), 3 grids, plus analytic bound
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
f=float; u0f,r1f,z1f,etaf,zaf,zbf,Raf,Rbf,cTf=map(f,(u0,r1,z1,eta,za,zb,Ra,Rb,cT)); cof=[f(q) for q in co]; nf=f(nrm); cf=f(c)
Pn=lambda x: sum(cof[j]*x**(2*j+1) for j in range(k+1))/nf; In=lambda x: sum(cof[j]*x**(2*j+2)/(2*j+2) for j in range(k+1))/nf
U=np.linspace(-u0f,0,40001); wU=-Pn(U/u0f); rU=np.exp(-u0f*In(U/u0f)); zuU=rU*(-np.cosh(U)+wU*np.sinh(U)); tuU=rU*(np.sinh(U)-wU*np.cosh(U))
zU=cumulative_simpson(zuU,x=U,initial=0); zU-=zU[-1]; tU=cumulative_simpson(tuU,x=U,initial=0); tU-=tU[-1]
taus=CubicSpline(zU[::-1],tU[::-1]); taup=CubicSpline(zU[::-1],(tuU/zuU)[::-1]); zR=CubicSpline(rU[:-1],zU[:-1])
from math import comb
Gn=lambda x: sum(-(-1)**j*comb(k+1,j)*x**(2*j)/(2*j) for j in range(1,k+2))
st=lambda x: np.where(x<=0,0,np.where(x>=1,1,x**5*(126-420*x+540*x**2-315*x**3+70*x**4))); stp=lambda x: np.where((x<=0)|(x>=1),0,630*x**4*(1-x)**4)
def zetn(R):
    low=0.7*zaf; q=(R-Raf)/(Rbf-Raf); s_=st(q); sp_=stp(q)/(Rbf-Raf); Rc=np.clip(R,r1f,Rbf); m=zR(Rc); mp_=zR(Rc,1)
    cap=z1f+cf*(Gn(1.0)-Gn(np.minimum(R,r1f)/r1f)); capp=-(cf/R)*(1-(1-(np.minimum(R,r1f)/r1f)**2)**(k+1))
    return np.where(R<=r1f,cap,np.where(R>=Rbf,low,(1-s_)*m+s_*low)), np.where(R<=r1f,capp,np.where(R>=Rbf,0,(1-s_)*mp_+sp_*(low-m)))
def habsn(x):
    y=np.clip(x/0.5,-1,1); q=[315/128,-420/128,378/128,-180/128,35/128]; I=lambda y: sum(q[j]*y**(2*j+2)/(2*j+2) for j in range(5))
    return np.where(np.abs(x)>=.5,np.abs(x),.5*(I(y)-I(1.0)+1)),np.where(np.abs(x)>=.5,np.sign(x),sum(q[j]*y**(2*j+1) for j in range(5)))
def gradF(R,Z):
    a=Z; ze,zep=zetn(R); T=st((a-zaf)/(zbf-zaf)); Tp=stp((a-zaf)/(zbf-zaf))/(zbf-zaf); inn=a<z1f
    t_=np.where(inn,taus(np.minimum(a,z1f)),a+cTf); tp=np.where(inn,taup(np.minimum(a,z1f)),1.0)
    f1=t_-etaf*T*(a-ze); f1z=tp-etaf*(Tp*(a-ze)+T); f1R=etaf*T*zep
    g_=np.sqrt(1+R*R+Z*Z); f2=6-.9*g_; f2z=-.9*Z/g_; f2R=-.9*R/g_
    h,hp=habsn(f1-f2); m=(f1+f2)/2-h/2; mz=(f1z+f2z)/2-hp*(f1z-f2z)/2; mR=(f1R+f2R)/2-hp*(f1R-f2R)/2
    h,hp=habsn(m+1); return (m-1)/2+h/2,(mz)/2+hp*mz/2,(mR)/2+hp*mR/2
mx=0
for Rm,Zm in ((10,10),(1.5,1.5),(1.1,2.3)):
    RR,ZZ=np.meshgrid(np.linspace(1e-4,Rm,2500),np.linspace(0,Zm,2500)); v,a_,b_=gradF(RR,ZZ); g_=np.hypot(a_,b_); i=np.unravel_index(g_.argmax(),g_.shape); mx=max(mx,g_.max())
    print(f'     box R<={Rm}, z<={Zm}: max |grad F| = {g_.max():.5f} at (R,z)=({RR[i]:.3f},{ZZ[i]:.3f})')
chk('sup |grad F| < 1 on 3 grids of 6.25 million points (z -> -z symmetric)',mx<1,f'{mx:.5f}')
rng=np.random.default_rng(0); er=0
for _ in range(12):       # the vectorised gradient is the gradient of the function F used in step 3
    R,Z=rng.uniform(.05,2),rng.uniform(.02,2.5); h_=mp.mpf('1e-7'); q=gradF(np.array([R]),np.array([Z])); R,Z=mp.mpf(R),mp.mpf(Z)
    er=max(er,abs(f((F(R,Z+h_)-F(R,Z-h_))/(2*h_))-q[1][0]),abs(f((F(R+h_,Z)-F(R-h_,Z))/(2*h_))-q[2][0]))
chk('vectorised gradient agrees with difference quotients of F at 12 random points',er<1e-6,f'{er:.1e}')
Rs=np.linspace(1e-4,3,200001); zps=np.abs(zetn(Rs)[1]).max()
chk("analytic bound for |z|>=z_1: sqrt((1-eta)^2+eta^2 sup zeta~'^2) < 1",np.sqrt((1-etaf)**2+etaf**2*zps**2)<1,f'{np.sqrt((1-etaf)**2+etaf**2*zps**2):.6f}')
chk('F = const = -1 for r >= 9 (slice is a flat hyperplane there; E = |P| = 0)',all(abs(F(mp.mpf(9*np.sin(a)),mp.mpf(9*np.cos(a)))+1)<1e-14 for a in np.linspace(0,np.pi,9)))
# 3. H and tr_S K from (g,K) only, 3D formulas in Cartesian coordinates
mp.mp.dps=24
def HK(R,z,ph,DD):
    """DD(x,y,z): defining function of S, DD>0 outside"""
    x0=(R*mp.cos(ph),R*mp.sin(ph),z); h=mp.mpf('1e-5')
    f=lambda x: F(mp.sqrt(x[0]**2+x[1]**2),x[2])
    def d12(fun):
        e=lambda i,a: tuple(a if m==i else 0 for m in range(3)); add=lambda p,*q: tuple(p[m]+sum(w[m] for w in q) for m in range(3))
        c1={-2:mp.mpf(1)/12,-1:-mp.mpf(2)/3,1:mp.mpf(2)/3,2:-mp.mpf(1)/12}; c2={-2:-mp.mpf(1)/12,-1:mp.mpf(4)/3,0:-mp.mpf(5)/2,1:mp.mpf(4)/3,2:-mp.mpf(1)/12}
        g=[mp.fsum(c1[a]*fun(add(x0,e(i,a*h))) for a in c1)/h for i in range(3)]; Hs=mp.matrix(3,3)
        for i in range(3):
            Hs[i,i]=mp.fsum(c2[a]*fun(add(x0,e(i,a*h))) for a in c2)/h**2
            for j in range(i): Hs[i,j]=Hs[j,i]=(fun(add(x0,e(i,h),e(j,h)))-fun(add(x0,e(i,h),e(j,-h)))-fun(add(x0,e(i,-h),e(j,h)))+fun(add(x0,e(i,-h),e(j,-h))))/(4*h*h)
        return g,Hs
    f1,f2=d12(f); d1,d2=d12(DD); v2=sum(a*a for a in f1); w2=1-v2
    gi=mp.matrix(3,3)
    for i in range(3):
        for j in range(3): gi[i,j]=(1 if i==j else 0)+f1[i]*f1[j]/w2
    fd=sum(f1[i]*d1[i] for i in range(3))
    HD=d2+f2*(fd/w2)                       # Hess_g D = D_ij - Gam^k_ij D_k , Gam^k_ij = -f_k f_ij/w2
    nD2=sum(gi[i,j]*d1[i]*d1[j] for i in range(3) for j in range(3)); nu=[sum(gi[i,j]*d1[j] for j in range(3))/mp.sqrt(nD2) for i in range(3)]
    PS=mp.matrix(3,3)
    for i in range(3):
        for j in range(3): PS[i,j]=gi[i,j]-nu[i]*nu[j]
    tr=lambda T: sum(PS[i,j]*T[i,j] for i in range(3) for j in range(3))
    return tr(HD)/mp.sqrt(nD2),tr(f2)/mp.sqrt(w2),v2
capD=lambda sg: (lambda x: sg*x[2]-zcap(mp.sqrt(x[0]**2+x[1]**2)))
midD=lambda x: mp.sqrt(x[0]**2+x[1]**2)-rho(u_of_z(x[2]) if x[2]>=0 else -u_of_z(-x[2]))
worst=0; P_s=set(); Hmin=mp.inf; print('     location              |grad F|^2      H (from g)      tr_S K (from g,K)')
for nm,R,z,D in [('top cap 0.2',mp.mpf('0.2')*r1,None,capD(1)),('top cap 0.5',mp.mpf('0.5')*r1,None,capD(1)),('top cap 0.85',mp.mpf('0.85')*r1,None,capD(1)),
                 ('middle -0.9',-mp.mpf('0.9')*u0,'m',midD),('middle -0.6',-mp.mpf('0.6')*u0,'m',midD),('middle -0.3',-mp.mpf('0.3')*u0,'m',midD),('middle 0.05',mp.mpf('0.05')*u0,'m',midD),('middle 0.5',mp.mpf('0.5')*u0,'m',midD),
                 ('bottom cap 0.6',mp.mpf('0.6')*r1,'b',capD(-1))]:
    if z is None: RR,ZZ=R,zcap(R)
    elif z=='b': RR,ZZ=R,-zcap(R)
    else: RR,ZZ=rho(R),zm(R)
    H,P,v2=HK(RR,ZZ,mp.mpf('0.7'),D); worst=max(worst,abs(H-abs(P))/(1+abs(H))); Hmin=min(Hmin,H); P_s.add(int(mp.sign(P)))
    print(f'     {nm:18s} {float(v2):12.6f}  {float(H):+15.10f}  {float(P):+15.10f}')
chk('H = |tr_S K| from the slice data alone, outward normal; H > 0',worst<1e-7 and Hmin>0,mp.nstr(worst,2)); chk('tr_S K takes both signs on S',P_s=={1,-1})
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
