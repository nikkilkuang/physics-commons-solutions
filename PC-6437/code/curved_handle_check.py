#!/usr/bin/env python3
"""Checks for the curved handles and the round ends in Sections 4.7, 4.9, 4.11 of solution.md.

A  (sympy)   the metric |dx|^2 + (m(t)-k(t).x)^2 dt^2 is flat; the leaves {t=const} are totally geodesic
             (D^2 t vanishes on their tangent vectors); the derivative of <N,n> along a normal is a multiple of <N,n>.
B  (numeric) formula (4.8') for the mean curvature of a wall close to a cylinder in a curved tube: size of the error term.
C  (numeric) round ends in a curved tube: exit and entrance eta(t): monotone, contain K, positive mean curvature, last cross-section.
D  (numeric) the function t on the edge of N_0 over a curved handle with growing cross-section: tr_Pi Hess t >= 0 for Pi = ker dt,
             computed from the induced metric only, and compared with -nu_0(t) tr_Pi A.
E  (numeric) zeta_2: formula and lower bound (4.6').
Everything is floating point or computer algebra; this is a check, not a part of the proof.
"""
import numpy as np, sympy as sp, sys, time
T0=time.time(); ok=True
def report(name,cond,info=''):
    global ok
    ok&=bool(cond); print(('PASS ' if cond else 'FAIL ')+name+('  '+info if info else ''),flush=True)

# ---------- A
x1,x2,t=sp.symbols('x1 x2 t',real=True)
m,k1,k2=[sp.Function(n)(t) for n in ('m','k1','k2')]
ell=m-k1*x1-k2*x2
X=[x1,x2,t]; g=sp.diag(1,1,ell**2); gi=g.inv()
Gam=[[[sp.simplify(sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(3))/2) for k in range(3)] for j in range(3)] for i in range(3)]
def Riem(i,j,k,l):
    e=sp.diff(Gam[i][j][l],X[k])-sp.diff(Gam[i][j][k],X[l])
    e+=sum(Gam[i][k][s]*Gam[s][j][l]-Gam[i][l][s]*Gam[s][j][k] for s in range(3))
    return sp.simplify(e)
report('A1 metric flat',all(Riem(i,j,k,l)==0 for i in range(3) for j in range(3) for k in range(3) for l in range(k)))
hess_t=[[-Gam[2][i][j] for j in range(3)] for i in range(3)]
report('A2 D^2 t = 0 on the leaves',all(sp.simplify(hess_t[i][j])==0 for i in range(2) for j in range(2)))
# N = d_t/ell ; D_N N and D_{horizontal} N
Nv=[0,0,1/ell]
def cov(V,W): # D_V W
    return [sp.simplify(sum(V[j]*sp.diff(W[i],X[j]) for j in range(3))+sum(Gam[i][j][l]*V[j]*W[l] for j in range(3) for l in range(3))) for i in range(3)]
report('A3 D_{d_xi} N = 0',cov([1,0,0],Nv)==[0,0,0] and cov([0,1,0],Nv)==[0,0,0])
print('   D_N N =',cov(Nv,Nv))

# ---------- numerical helpers: a curved tube in R^3, frame by RK4 on a fine grid with cubic Hermite interpolation
from scipy.integrate import solve_ivp
class Tube:
    def __init__(s,k,m=None,t0=-1.0,t1=6.0):
        s.k=k; s.m=m or (lambda t:1.0)
        def rhs(t,y):
            c,N,E1,E2=y[0:3],y[3:6],y[6:9],y[9:12]; kk=k(t)
            return np.concatenate([s.m(t)*N,kk[0]*E1+kk[1]*E2,-kk[0]*N,-kk[1]*N])
        y0=np.array([0,0,0, 0,0,1, 1,0,0, 0,1,0],float)
        s.sol=solve_ivp(rhs,(t0,t1),y0,rtol=1e-12,atol=1e-13,dense_output=True,method='DOP853').sol
    def frame(s,t):
        y=s.sol(t); return y[0:3],y[3:6],y[6:9],y[9:12]
    def Psi(s,x,t):
        c,N,E1,E2=s.frame(t); return c+x[0]*E1+x[1]*E2
    def ell(s,x,t):
        kk=s.k(t); return s.m(t)-kk[0]*x[0]-kk[1]*x[1]
def hO(th):   # support function of the convex domain O (not round), with derivatives
    return 0.5+0.03*np.cos(2*th)+0.01*np.sin(3*th)
def dhO(th): return -0.06*np.sin(2*th)+0.03*np.cos(3*th)
def ddhO(th): return -0.12*np.cos(2*th)-0.09*np.sin(3*th)
def qn(th):
    nn=np.array([np.cos(th),np.sin(th)]); tt=np.array([-np.sin(th),np.cos(th)])
    return hO(th)*nn+dhO(th)*tt, nn
thg=np.linspace(0,2*np.pi,721)
kapO=1/(hO(thg)+ddhO(thg)); assert kapO.min()>0

def kfun(t):
    return np.array([0.45*np.cos(0.9*t)+0.1*np.sin(2*t), 0.5*np.sin(1.3*t)])
tube=Tube(kfun)
# (4.4)
mn=1e9
for tt in np.linspace(-0.9,5.9,200):
    for th in thg[::12]:
        q,nn=qn(th); l=tube.ell(q,tt); kap=1/(hO(th)+ddhO(th)); mn=min(mn,kap-(kfun(tt)@nn)/l); assert l>0
report('(4.4) holds for the test tube',mn>0,'min of kappa-k.n/ell = %.3f'%mn)
c4=mn/2

def meancurv(a,th,t,h=2e-3,tb=tube):
    """mean curvature of the wall (q-a n, t), from the immersion into R^3, by 4th order differences"""
    def P(u,v):
        q,nn=qn(u); return tb.Psi(q-a(u,v)*nn,v)
    w=[(-2,1/12),(-1,-8/12),(1,8/12),(2,-1/12)]; w2=[(-2,-1/12),(-1,16/12),(0,-30/12),(1,16/12),(2,-1/12)]
    Pu=sum(c*P(th+i*h,t) for i,c in w)/h; Pv=sum(c*P(th,t+i*h) for i,c in w)/h
    Puu=sum(c*P(th+i*h,t) for i,c in w2)/h**2; Pvv=sum(c*P(th,t+i*h) for i,c in w2)/h**2
    Puv=sum(c*d*P(th+i*h,t+j*h) for i,c in w for j,d in w)/h**2
    nu=np.cross(Pu,Pv); nu/=np.linalg.norm(nu)
    E,F,G=Pu@Pu,Pu@Pv,Pv@Pv; L,M,Nn=Puu@nu,Puv@nu,Pvv@nu
    H=-(E*Nn-2*F*M+G*L)/(E*G-F*F)   # sign fixed below
    # outward: nu.(P - axis) > 0
    q,nn=qn(th); c,N,E1,E2=tb.frame(t); outn=nn[0]*E1+nn[1]*E2
    return H if nu@outn>0 else -H

# ---------- B
rng=np.random.default_rng(1)
worst=0
for trial in range(60):
    eps=10**rng.uniform(-3,-1.3); w1,w2_=rng.integers(1,4),rng.uniform(1,8); ph=rng.uniform(0,6)
    a=lambda u,v:eps*(1+0.3*np.cos(w1*u+ph))*np.sin(w2_*v+ph)
    th,tt=rng.uniform(0,2*np.pi),rng.uniform(0,5)
    q,nn=qn(th); rad=hO(th)+ddhO(th); l=tube.ell(q,tt)
    h=1e-3
    au=(a(th+h,tt)-a(th-h,tt))/(2*h)/rad; av=(a(th,tt+h)-a(th,tt-h))/(2*h); avv=(a(th,tt+h)-2*a(th,tt)+a(th,tt-h))/h**2
    auu=(a(th+h,tt)-2*a(th,tt)+a(th-h,tt))/h**2/rad**2; auv=(a(th+h,tt+h)-a(th-h,tt+h)-a(th+h,tt-h)+a(th-h,tt-h))/(4*h*h)/rad
    H=meancurv(a,th,tt); main=1/rad-(kfun(tt)@nn)/l+avv/l**2
    bound=(abs(a(th,tt))+abs(au)+abs(av))*(1+abs(avv))+abs(auu)+abs(auv)
    worst=max(worst,abs(H-main)/bound)
report('B formula (4.8\')',worst<60,'max |error|/(...) = %.2f (a constant C)'%worst)

# ---------- C
# all quantities as functions of u = |t-t_s|, with exact derivatives of eta (u may be as small as e^{-N} u_1)
ts=2.0; tau=0.35
def aend(th,v):    # round end: a(q,t_s+v) = A(th,v) v^2 with A > 0
    return (1.0+0.4*np.cos(th+1)+0.3*np.sin(2*th)*v+0.5*v)*v**2
def aend1(th,v): B0=1.0+0.4*np.cos(th+1); B1=0.3*np.sin(2*th)+0.5; return 2*B0*v+3*B1*v**2
def aend2(th,v): B0=1.0+0.4*np.cos(th+1); B1=0.3*np.sin(2*th)+0.5; return 2*B0+6*B1*v
w0=lambda x:np.where(x<=0,0.,np.where(x>=1,1.,x**4*(35-84*x+70*x**2-20*x**3)))
w0p=lambda x:np.where((x<=0)|(x>=1),0.,140*x**3*(1-x)**3)
w0pp=lambda x:np.where((x<=0)|(x>=1),0.,420*x**2*(1-x)**2*(1-2*x))
def om(u,N,u1):
    x=1+np.log(u/u1)/N; return w0(x),w0p(x)/(N*u),(w0pp(x)/N**2-w0p(x)/N)/u**2
def eta_exit(u,N,u1):        # t = t_s-u : returns eta-t_s, eta', eta''
    o,o1,o2=om(u,N,u1); return -u*o,o+u*o1,-(2*o1+u*o2)
from scipy.integrate import quad
def eta_entr(u,N,u1):        # t = t_s+u
    o,o1,_=om(u,N,u1)
    # int_0^u (1-omega) = u(1-omega(u)) + int_0^u s omega'(s) ds ; s omega'(s) ds = u_1 w0'(x) e^{N(x-1)} dx
    x=min(1+np.log(u/u1)/N,1.0); xs=np.linspace(max(0,x-40/N),x,2001) if x>0 else None
    I=0.0
    if xs is not None:
        f=w0p(xs)*np.exp(N*(xs-1)); I=u1*float(np.sum((f[1:]+f[:-1])/2*np.diff(xs)))
    v=(u*(1-o) if u<u1 else 0.0)+I
    return v,1-o,-o1
def H_from_jet(th,t_,v,e1,e2):
    """mean curvature of the wall with a~(q,t) = a(q,eta(t)); the 2-jet in t is exact, including the mixed derivative"""
    A0=lambda x:aend(x,v); A1=lambda x:aend1(x,v)*e1; A2=lambda x:aend2(x,v)*e1**2+aend1(x,v)*e2
    return meancurv(lambda x,s:A0(x)+A1(x)*(s-t_)+A2(x)*(s-t_)**2/2,th,t_,h=1.5e-3)
for N,u1 in ((12,0.06),(40,0.05)):
    us=np.concatenate([u1*np.exp(np.linspace(-N-1,0,45)),np.linspace(1.02*u1,tau,6)])
    lo=1e9; prod=0; mono=True; order=True
    for u in us:
        v,e1,e2=eta_exit(u,N,u1); prod=max(prod,abs(v*e2)) if u<=u1 else prod
        mono&=0<=e1<=2; order&=(-u-1e-15<=v<=0)
        for th in thg[:-1:72]: lo=min(lo,H_from_jet(th,ts-u,float(v),float(e1),float(e2)))
    report('C1 round end, exit (N=%d, u_1=%.2f)'%(N,u1),lo>0 and mono and order,'min H = %.3f (min for the cylinder %.3f), max |eta-t_s||eta\'\'| = %.3f, 0<=eta\'<=2: %s, t<=eta<=t_s: %s'%(lo,2*c4,prod,mono,order))
    lo=1e9; prod=0; mono=True; order=True; vinf=eta_entr(2*u1,N,u1)[0]
    for u in np.concatenate([u1*np.exp(np.linspace(-N-1,0,45)),np.linspace(1.02*u1,2.5,8)]):
        v,e1,e2=eta_entr(u,N,u1); prod=max(prod,abs(v*e2)); mono&=0<=e1<=1; order&=(0<=v<=u*(1+1e-3))
        for th in thg[:-1:72]: lo=min(lo,H_from_jet(th,ts+u,float(v),float(e1),float(e2)))
    # compare the integral with quad at one value
    chk=abs(eta_entr(0.5*u1,N,u1)[0]-quad(lambda s:1-float(om(s,N,u1)[0]),0,0.5*u1,limit=400,points=[u1*np.exp(-k) for k in range(1,min(N,30))])[0])/u1
    report('C2 round end, entrance (N=%d, u_1=%.2f)'%(N,u1),lo>0 and mono and order and chk<1e-4 and vinf<=u1,'min H = %.3f, max |eta-t_s||eta\'\'| = %.3f, eta_inf-t_s = %.4f <= u_1, loss a(.,eta_inf) <= %.1e'%(lo,prod,vinf,max(aend(th,vinf) for th in thg)))

# ---------- D : edge of N_0 over a curved handle with growing cross-section
def hT(th,t): return hO(th)+0.02*(1+np.tanh(1.5*(t-2.5)))*(1+0.3*np.cos(th))   # growing in t
tube2=Tube(kfun,m=lambda t:1.1+0.1*np.sin(t))
def wallpt(th,t,h=1e-4):
    nn=np.array([np.cos(th),np.sin(th)]); tg=np.array([-np.sin(th),np.cos(th)])
    dh=(hT(th-2*h,t)-8*hT(th-h,t)+8*hT(th+h,t)-hT(th+2*h,t))/(12*h)
    return hT(th,t)*nn+dh*tg
def normal(th,t):
    # outward normal in R^3: (n - (h_t/ell) N)/|.| for the wall given by the support function
    nn=np.array([np.cos(th),np.sin(th)]); q=wallpt(th,t); l=tube2.ell(q,t); h=1e-4
    ht=(hT(th,t-2*h)-8*hT(th,t-h)+8*hT(th,t+h)-hT(th,t+2*h))/(12*h)
    c,N,E1,E2=tube2.frame(t); v=nn[0]*E1+nn[1]*E2-(ht/l)*N
    return v/np.linalg.norm(v),ht/l
def tcoord(y,t0):
    # solve <y-c(t),N(t)> = 0 near t0 (Newton)
    s=t0
    for _ in range(30):
        c,N,E1,E2=tube2.frame(s); d=y-c; F=d@N; x=np.array([d@E1,d@E2]); dF=-tube2.ell(x,s)
        ds=-F/dF; s+=ds
        if abs(ds)<1e-14: break
    return s
delta=0.05
th_,tt_=0,0
def thetas(s,C0=12.0):
    y=C0*(s-delta/2)-1/s+1/(delta-s); return 2*np.arctan(np.exp(np.clip(y,-700,700)))
sg=np.linspace(1e-9,delta-1e-9,40001); ths=thetas(sg)
rho=np.concatenate([[0],np.cumsum((np.cos(ths[1:])+np.cos(ths[:-1]))/2*np.diff(sg))]); zz=np.concatenate([[0],np.cumsum((np.sin(ths[1:])+np.sin(ths[:-1]))/2*np.diff(sg))])
from scipy.interpolate import CubicSpline
rhoS,zS=CubicSpline(sg,rho),CubicSpline(sg,zz)
def Xpt(u):
    th,t,s=u; nr,_=normal(th,t); y=tube2.Psi(wallpt(th,t),t)+float(rhoS(s))*nr
    return np.append(y,-float(zS(s)))
mincheck=1e9; maxdiff=0; cnt=0
rng=np.random.default_rng(3)
hs=np.array([4e-3,4e-3,delta/150])
for trial in range(40):
    u0=np.array([rng.uniform(0,2*np.pi),rng.uniform(1,4),rng.uniform(0.3,0.7)*delta])
    # chart of N_0; metric and function from the embedding into R^4; Hessian by the formula Hess f_ij = f_ij - Gamma^k_ij f_k
    def F(u): return tcoord(Xpt(u)[:3],u[1])
    pts={}
    def P(i,j,k):
        key=(i,j,k)
        if key not in pts:
            u=u0+hs*np.array(key); X_=Xpt(u); pts[key]=(X_,tcoord(X_[:3],u[1]))
        return pts[key]
    e=np.eye(3,dtype=int)
    def val(v): return P(*v)
    w=[(-2,1/12),(-1,-8/12),(1,8/12),(2,-1/12)]; w2=[(-2,-1/12),(-1,16/12),(0,-30/12),(1,16/12),(2,-1/12)]
    X1=[sum(c*val(i*e[a])[0] for i,c in w)/hs[a] for a in range(3)]; f1=np.array([sum(c*val(i*e[a])[1] for i,c in w)/hs[a] for a in range(3)])
    X2=np.zeros((3,3,4)); f2=np.zeros((3,3))
    for a in range(3):
        for b in range(a,3):
            if a==b:
                X2[a,a]=sum(c*val(i*e[a])[0] for i,c in w2)/hs[a]**2; f2[a,a]=sum(c*val(i*e[a])[1] for i,c in w2)/hs[a]**2
            else:
                X2[a,b]=X2[b,a]=sum(c*d*val(i*e[a]+j*e[b])[0] for i,c in w for j,d in w)/(hs[a]*hs[b])
                f2[a,b]=f2[b,a]=sum(c*d*val(i*e[a]+j*e[b])[1] for i,c in w for j,d in w)/(hs[a]*hs[b])
    G=np.array([[X1[a]@X1[b] for b in range(3)] for a in range(3)]); Gi=np.linalg.inv(G)
    Gamma=np.array([[[sum(Gi[k,l]*(X2[a,b]@X1[l]) for l in range(3)) for b in range(3)] for a in range(3)] for k in range(3)])
    Hs=f2-np.einsum('kab,k->ab',Gamma,f1)
    grad=Gi@f1; n2=f1@grad
    tr=np.einsum('ab,ab',Gi,Hs)-(grad@Hs@grad)/n2      # trace over the kernel of dt
    # prediction -nu_0(t) tr_Pi A
    M_=np.array(X1); nu=np.linalg.svd(M_)[2][-1]
    nr,sl=normal(u0[0],u0[1]); 
    if nu[:3]@nr<0: nu=-nu
    A=-np.einsum('abm,m->ab',X2,nu)
    trA=np.einsum('ab,ab',Gi,A)-(grad@A@grad)/n2
    y=Xpt(u0)[:3]; tt=tcoord(y,u0[1]); c,N,E1,E2=tube2.frame(tt); x=np.array([(y-c)@E1,(y-c)@E2]); nut=(nu[:3]@N)/tube2.ell(x,tt)
    mincheck=min(mincheck,tr); maxdiff=max(maxdiff,abs(tr+nut*trA)); cnt+=1
report('D t on the edge of a curved growing handle',mincheck>-1e-3 and maxdiff<5e-2*max(1,1),'min tr_Pi Hess t = %.4f, max |difference to -nu_0(t) tr_Pi A| = %.1e (%d points)'%(mincheck,maxdiff,cnt))

# ---------- E : cross-sections that grow with t (radius R_(t)); q_0 = minimum of ell over O_L x [L-l,L], as in 4.9
kk=lambda t:np.array([0.6*np.cos(t),0.5*np.sin(2*t)]); tb=Tube(kk,m=lambda t:1+0.2*np.cos(t)); L=5.0; supk=0.8; l=1/(2*supk); tm=L-5*l/16
R_=lambda t:0.2+0.5/(1+np.exp(-12*(t-L+0.12)))
c0,Nm,_,_=tb.frame(tm); mi=1e9; md=0; RL=R_(L); leaves=0
q0=min(tb.ell(np.array([RL*np.cos(p),RL*np.sin(p)]),s) for p in np.linspace(0,6.28,60) for s in np.linspace(L-l,L,60)); assert q0>0
for p in np.linspace(0,6.2,16):
    for s in np.linspace(L-l,L,25):
        if abs(s-tm)<1e-6: continue
        for fr in (0,0.5,1):
            x=fr*R_(s)*np.array([np.cos(p),np.sin(p)])
            if np.linalg.norm(x)>R_(min(s,tm))+1e-12: leaves+=1
            z=(tb.Psi(x,s)-c0)@Nm
            g_=np.linspace(tm,s,201); v=np.array([tb.ell(x,q)*(tb.frame(q)[1]@Nm) for q in g_]); I=float(np.sum((v[1:]+v[:-1])/2*np.diff(g_)))
            md=max(md,abs(I-z)); mi=min(mi,z/(s-tm))
report('E zeta_2, growing cross-sections',md<1e-4 and mi>=q0/2 and leaves>0,'min zeta_2/(t-t_m) = %.3f >= q_0/2 = %.3f, max difference of the two formulas %.1e, %d test points whose segment leaves the handle'%(mi,q0/2,md,leaves))
print('ALL PASS' if ok else 'SOME CHECK FAILED','  (%.1f s)'%(time.time()-T0)); sys.exit(0 if ok else 1)
