"""c2: one connected minimal surface Sigma (annulus) with ONE boundary curve of type + (price lambda, bottom wall) and ONE of type - (price mu,
top wall), in a random curved axisymmetric metric  e^{2w}(dr^2+dz^2)+b^2 dtheta^2.
 f_hat = 1 inside (towards the axis), 0 outside;  Gamma_0 lies between the walls, so f = 1 inside near the bottom wall (type +) and f = -1 outside near
 the top wall (type -).  P(f) = |Sigma| + lambda*|{r<r0} in bottom| + mu*|{r>r1} in top|.   N = normal to the larger values = towards the axis.
Tests:  (i) first variation = 0 for cos(gamma) = -lambda inside {f>=1}, cos(gamma_-) = -mu inside {f<0};
        (ii) P'' = J(phi) - 1/2 int (R+|A|^2) phi^2 + 1/sin(g) oint_+ H phi^2 + 1/sin(g_-) oint_- H phi^2 , H for the normal INTO X on both walls;
        (iii) d s^+ = -(1/sin g) oint_+ phi ,  d s^- = +(1/sin g_-) oint_- phi   for normal speed phi N;
        (iv) (4.12) with Q(1) instead of q_i, for the critical value G(lambda,mu), when Sigma is stable.
"""
import numpy as np, sympy as sp, sys
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
from numpy.polynomial.legendre import leggauss
import warnings; warnings.filterwarnings('ignore')
R,Z=sp.symbols('R Z')
def build(par):
    a1,a2,a3,a4,h01,h02,h11,h12,L=par
    w=sp.Rational(9,10)*(R-sp.Rational(6,5))**2+a1*sp.sin(sp.Rational(13,10)*R+Z*sp.Rational(4,10))+a2*sp.cos(R*Z/2)
    v=a3*sp.cos(Z*sp.Rational(17,10)+R/3)+a4*sp.sin(R)
    b=R*sp.exp(v)
    F=b*sp.exp(w)
    lb=sp.log(b)
    Kpi=-sp.exp(-2*w)*(sp.diff(w,R,2)+sp.diff(w,Z,2))
    Rg=2*Kpi-2*sp.exp(-2*w)*(sp.diff(b,R,2)+sp.diff(b,Z,2))/b
    h0=h01*R+h02*R**2; h1=L+h11*R+h12*R**2
    f=lambda e: sp.lambdify((R,Z),e,'numpy')
    d=dict(w=f(w),b=f(b),F=f(F),Fr=f(sp.diff(F,R)/F),Fz=f(sp.diff(F,Z)/F),wr=f(sp.diff(w,R)),wz=f(sp.diff(w,Z)),lr=f(sp.diff(lb,R)),lz=f(sp.diff(lb,Z)),Rg=f(Rg))
    for n,h in (('0',h0),('1',h1)):
        d['h'+n]=sp.lambdify(R,h,'numpy'); d['dh'+n]=sp.lambdify(R,sp.diff(h,R),'numpy'); d['ddh'+n]=sp.lambdify(R,sp.diff(h,R,2)+0*R,'numpy')
    return d
def shoot(d,r0,al):
    def rhs(s,y):
        r,z,cr,cz=y; fr,fz=d['Fr'](r,z),d['Fz'](r,z); p=fr*cr+fz*cz
        return [cr,cz,fr-p*cr,fz-p*cz]
    ev=lambda s,y: y[1]-d['h1'](y[0])
    ev.terminal=True; ev.direction=1
    sol=solve_ivp(rhs,(0,20),[r0,d['h0'](r0),np.cos(al),np.sin(al)],method='DOP853',rtol=1e-13,atol=1e-14,events=ev,dense_output=True)
    if len(sol.t_events[0])==0: return None
    return sol,sol.t_events[0][0]
xg,wg=leggauss(48)
D=None
def diffmat(x):
    n=len(x); c=np.array([np.prod(x[i]-np.delete(x,i)) for i in range(n)])
    X=x[:,None]-x[None,:]+np.eye(n); M=(c[:,None]/c[None,:])/X; np.fill_diagonal(M,0); np.fill_diagonal(M,-M.sum(1)); return M
xx=np.concatenate([[-1],xg,[1]]); DM=diffmat(xx)
from scipy.integrate import quad
def wallarea(d,n,r1,r2):
    h,dh=d['h'+n],d['dh'+n]
    x,wq=leggauss(60); r=0.5*(r2-r1)*x+0.5*(r1+r2)
    return 2*np.pi*np.sum(wq*d['F'](r,h(r))*np.sqrt(1+dh(r)**2))*0.5*(r2-r1)
def data(d,r0,al):
    q=shoot(d,r0,al)
    if q is None: return None
    sol,L=q
    s=0.5*L*(xx+1); y=sol.sol(s); c=y[:2]; t=y[2:]/np.hypot(*y[2:])
    r1=c[0,-1]
    t0=np.array([1,d['dh0'](r0)]); t0=t0/np.hypot(*t0); t1=np.array([1,d['dh1'](r1)]); t1=t1/np.hypot(*t1)
    lam=float(t[:,0]@t0); mu=float(t[:,-1]@t1)          # cos gamma = -lam inside {f>=1};  cos gamma_- = -mu inside {f<0}
    area=2*np.pi*np.sum(wg*d['F'](*c[:,1:-1]))*L/2
    return dict(s=s,L=L,c=c,t=t,r0=r0,r1=r1,lam=lam,mu=mu,t0=t0,t1=t1,area=area)
Rmax=3.0
def Pval(d,D0,lam,mu):
    return D0['area']+lam*wallarea(d,'0',0,D0['r0'])+mu*wallarea(d,'1',D0['r1'],Rmax)
def quadform(d,S):
    """matrix of the bilinear form Q on the nodal values and list of ingredients"""
    L=S['L']; c=S['c']; t=S['t']; r,z=c; w=d['w'](r,z); b=d['b'](r,z); ew=np.exp(w)
    N0=np.array([-t[1],t[0]])        # rotate by +90: for an upward curve this points to smaller r = towards the axis
    ds=np.concatenate([[0],wg,[0]])*L/2
    Ds=DM*2/L
    bl=(Ds@b)/ew; bll=(Ds@bl)/ew
    KV=-bll/b
    dNlb=(d['lr'](r,z)*N0[0]+d['lz'](r,z)*N0[1])/ew
    A2=2*dNlb**2; Rg=d['Rg'](r,z)
    W=2*np.pi*b*ew*ds
    M=(Ds/ew[:,None]).T@np.diag(W)@(Ds/ew[:,None])+np.diag(W*(KV-0.5*(Rg+A2)))
    sg0=np.sqrt(1-S['lam']**2); sg1=np.sqrt(1-S['mu']**2)
    def HS(n,rr,up):
        h,dh,ddh=d['h'+n](rr),d['dh'+n](rr),d['ddh'+n](rr); q=np.sqrt(1+dh*dh); nu=np.array([-dh,1])/q
        return up*np.exp(-d['w'](rr,h))*(-ddh/q**3+nu[0]*(d['wr'](rr,h)+d['lr'](rr,h))+nu[1]*(d['wz'](rr,h)+d['lz'](rr,h)))
    H0,H1=HS('0',S['r0'],1),HS('1',S['r1'],-1)
    kg0,kg1=-bl[0]/b[0],bl[-1]/b[-1]
    l0,l1=2*np.pi*b[0],2*np.pi*b[-1]
    M[0,0]+=l0*(kg0+H0/sg0); M[-1,-1]+=l1*(kg1+H1/sg1)
    return M,dict(l0=l0,l1=l1,sg0=sg0,sg1=sg1,H0=H0,H1=H1,N0=N0,ew=ew)
def vary(d,S,ing,phi,tau):
    L=S['L']; c=S['c']; t=S['t']; s=S['s']; N0=ing['N0']; ew=ing['ew']
    X=phi/ew*N0
    # tangential correction so that X is tangent to the walls at the ends
    def tang(i,tw): 
        n=np.array([-tw[1],tw[0]]); return -(X[:,i]@n)/(t[:,i]@n)
    T=tang(0,S['t0'])*(1-s/L)+tang(-1,S['t1'])*(s/L)
    X=X+T*t
    P0=np.array([S['r0']+tau*X[0,0],d['h0'](S['r0']+tau*X[0,0])]); P1=np.array([S['r1']+tau*X[0,-1],d['h1'](S['r1']+tau*X[0,-1])])
    ct=c+tau*X; e0=P0-ct[:,0]; e1=P1-ct[:,-1]
    ct=ct+np.outer(e0,(1-s/L)**2)+np.outer(e1,(s/L)**2)
    dc=ct@(DM*2/L).T
    area=2*np.pi*np.sum(wg*(d['F'](*ct)*np.hypot(*dc))[1:-1])*L/2
    sp_=wallarea(d,'0',0,P0[0]); sm=wallarea(d,'1',P1[0],Rmax)
    return area+S['lam']*sp_+S['mu']*sm, sp_, sm
rng=np.random.default_rng(777); ok=True; ntest=0; nst=0; worst=[0,0,0]; minratio=[9,9]; both=0
def solve_for(d,lam,mu,guess):
    def fun(p):
        S=data(d,p[0],p[1]); 
        return [9,9] if S is None else [S['lam']-lam,S['mu']-mu]
    p,inf,ier,_=fsolve(fun,guess,xtol=1e-13,full_output=True)
    return p if np.max(np.abs(inf['fvec']))<1e-10 else None
trial=0
while ntest<14 and trial<4000:
    trial+=1
    par=np.concatenate([rng.uniform(-.35,.35,4),rng.uniform(-.5,.5,1),rng.uniform(-.25,.25,1),rng.uniform(-.5,.5,1),rng.uniform(-.25,.25,1),rng.uniform(.6,1.8,1)])
    d=build([sp.Float(p) for p in par]); r0=rng.uniform(.8,1.7); al=rng.uniform(.3,1.7)
    try: S=data(d,r0,al)
    except Exception: continue
    if S is None or not(0.05<S['lam']<.97 and .05<S['mu']<.97) or S['r1']>2.8 or S['c'][0].min()<.15 or S['L']>6: continue
    if np.any(S['c'][1][1:-1]<d['h0'](S['c'][0][1:-1])): continue
    M,ing=quadform(d,S)
    ntest+=1
    s=S['s']/S['L']
    for phi in (np.ones_like(s), 0.7+0.5*np.sin(2.1*s+rng.uniform(0,6))+0.3*s*s):
        h=4e-4; v={k:vary(d,S,ing,phi,k*h) for k in (-2,-1,0,1,2)}
        P=lambda k:v[k][0]
        d1=(8*(P(1)-P(-1))-(P(2)-P(-2)))/(12*h); d2=(-P(2)+16*P(1)-30*P(0)+16*P(-1)-P(-2))/(12*h*h)
        dsp=(8*(v[1][1]-v[-1][1])-(v[2][1]-v[-2][1]))/(12*h); dsm=(8*(v[1][2]-v[-1][2])-(v[2][2]-v[-2][2]))/(12*h)
        Qf=phi@M@phi; e1=abs(d1); e2=abs(d2-Qf)/max(1,abs(Qf)); 
        e3=max(abs(dsp+ing['l0']*phi[0]/ing['sg0']),abs(dsm-ing['l1']*phi[-1]/ing['sg1']))/max(1,ing['l0']/ing['sg0'],ing['l1']/ing['sg1'])
        worst=[max(worst[0],e1),max(worst[1],e2),max(worst[2],e3)]
        if e1>1e-5*max(1,abs(Qf)) or e2>1e-4 or e3>1e-6: ok=False; print('MISMATCH',par,r0,al,d1,d2,Qf,dsp,dsm)
    # stability: generalized eigenvalues w.r.t. L2(boundary+interior)
    ev=np.linalg.eigvalsh(0.5*(M+M.T)).min()
    # use a coarse low-degree polynomial basis for a clean stability decision
    V=np.polynomial.legendre.legvander(xx,10); Mr=V.T@M@V; G=V.T@V; import scipy.linalg as sl
    lam_min=sl.eigh(0.5*(Mr+Mr.T),G,eigvals_only=True).min()
    if lam_min>1e-3:
        nst+=1; Q1=np.ones(len(xx))@M@np.ones(len(xx)); dl=2e-5
        def spm(l,m):
            p=solve_for(d,l,m,(r0,al))
            if p is None: return None
            return wallarea(d,'0',0,p[0]), wallarea(d,'1',data(d,*p)['r1'],Rmax)
        A=spm(S['lam']+dl,S['mu']),spm(S['lam']-dl,S['mu']),spm(S['lam'],S['mu']+dl),spm(S['lam'],S['mu']-dl)
        if any(a is None for a in A): continue
        gll=-(A[0][0]-A[1][0])/(2*dl); gmm=-(A[2][1]-A[3][1])/(2*dl)
        up=(ing['l0']/ing['sg0'])**2/Q1; um=(ing['l1']/ing['sg1'])**2/Q1
        # exact value = L Q^{-1} L over the full space
        Lp=np.zeros(len(xx)); Lp[0]=ing['l0']/ing['sg0']; Lm=np.zeros(len(xx)); Lm[-1]=ing['l1']/ing['sg1']
        W=V@np.linalg.solve(Mr,V.T); ex_p=Lp@W@Lp; ex_m=Lm@W@Lm
        minratio=[min(minratio[0],gll/up),min(minratio[1],gmm/um)]
        good=gll>=up*(1-1e-4) and gmm>=um*(1-1e-4) and abs(gll-ex_p)<2e-2*abs(gll)+1e-6 and abs(gmm-ex_m)<2e-2*abs(gmm)+1e-6
        ok&=good
        print(f"lam={S['lam']:.3f} mu={S['mu']:.3f} -g_ll={gll:10.5f} (exact form {ex_p:10.5f}) >= u+^2/Q1={up:10.5f} | -g_mm={gmm:10.5f} ({ex_m:10.5f}) >= u-^2/Q1={um:10.5f} {'ok' if good else 'FAIL'}")
print('tests:',ntest,'trials',trial,'stable:',nst,' max errors (first var, second var rel, ds rel):',worst,' min ratios in (4.12):',minratio)
print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
