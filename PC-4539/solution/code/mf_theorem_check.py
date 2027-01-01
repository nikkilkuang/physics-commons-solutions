"""Numerical checks for Theorem 5 (solution.md, Section 5.9): mean-field version with synchronous updates (step h in units T/r0) and stresses confined to [-K,K] by reflection.
 One-site step  T_{v,lam} = (S + Gamma E_lam) G_{J2 v},  S = 1-h w,  Gamma(sigma,dy) = (h/rho)(1+w/T) c_K e^{-(1-y)} dy on [-K,1], E_lam = e^{-lam (|sigma|-y)^2}, G_V = heat kernel (variance V) with reflecting ends.
 value(v) = min_lam [ln r(T_{v,lam}) + lam v]/h ;  norm(v) = min_lam [ln ||T_{v,lam}||_{L2} + lam v]/h.
 (1) S0, S1 with a second discretisation (finite differences + Richardson), independent of meanfield.py;
 (2) value(v) > 0 for some v at rho = rho_loc;   (3) norm(v) < 0 for small v at rho > rho_loc, compared with the scaling law 1.5 eps F(rho), eps=(J2 v/3h)^{1/3};
 (4) rho* of the discrete model.      usage: mf_theorem_check.py [consts|value|norm|star]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, meanfield as mf
from scipy.linalg import eigh,eigh_tridiagonal
from scipy.optimize import minimize_scalar,brentq
J2=.22028
def fd_consts(n,L=70.):
    """even ground state of d2-|x|+b K_kap on [0,L], midpoint grid"""
    d=L/n; x=(np.arange(n)+.5)*d; A=np.zeros((n,n)); i=np.arange(n); A[i,i]=-2/d**2; A[i[:-1],i[1:]]=A[i[1:],i[:-1]]=1/d**2; A[0,0]=-1/d**2; A-=np.diag(x); X=x[:,None]; U=x[None]
    def top(b,k,vec=False):
        M=A+b*d*(np.exp(-k*(X-U)**2)+np.exp(-k*(X+U)**2)); 
        if vec: return eigh(M,subset_by_index=[n-1,n-1])
        return eigh(M,eigvals_only=True,subset_by_index=[n-1,n-1])[0]
    F=lambda b:minimize_scalar(lambda k:top(b,k)+2*k/J2,bounds=(.005,.06),method='bounded',options=dict(xatol=1e-7))
    b=brentq(lambda q:F(q).fun,.14,.18,xtol=1e-9); k=F(b).x; e,f=top(b,k,True); f=f[:,0]; f=f*np.sign(f.sum()); f/=np.sqrt(2*(f**2).sum()*d); Ep=np.exp(-k*(X-U)**2); Em=np.exp(-k*(X+U)**2)
    x2=2*(f**2*x**2).sum()*d; y1=2*b*(f@((Ep-Em)*x)@f)*d*d; xe=2*b*((f*x)@(Ep+Em)@f)*d*d; g2=2*(np.diff(f)**2).sum()/d; f2=(x-e[0])*0+x*f+e[0]*f-b*d*((Ep+Em)@f); q2=2*(f2**2).sum()*d      # f2=phi''=(|x|+E)phi-b K phi
    return np.array([b,k,.25*x2+y1,-.75*x2+1.5*xe,x2,y1,xe,g2,f[0]**2,q2])
def ref(b,pts):                                                             # insert points into a mesh
    return np.unique(np.concatenate([b,pts]))
class M:
    def __init__(s,v,T,h,K=3.):
        s.v,s.T,s.h,s.K=v,T,h,K; eps=(J2*v/(3*h))**(1/3); g=[0.]; q=eps
        while q<.3: g.append(q); q*=1.7
        g=np.unique(np.array(g+[.3,.65,1.,1.5,2.,2.5,K])); g=g[np.concatenate([[True],np.diff(g)>1e-9])]; s.x,s.w,s.wl,A=mf.mesh(g); c=1/(1-np.exp(-(1+K))); u=1-np.clip(1-s.x,0,None)**1.5
        s.pot=u if T is None else T*np.expm1(u/T); s.R=np.ones_like(u) if T is None else np.exp(u/T); s.c=c; q=np.sqrt(s.w); H=A/q[:,None]/q[None]; l,Q=np.linalg.eigh(.5*(H+H.T)); s.q=q; s.G=(Q*np.exp(-.5*J2*v*l))@Q.T; s.S=1-h*s.pot; s.eps=eps; assert s.S.min()>0
    def mat(s,rho,lam):                                                     # in the L2-orthonormal basis sqrt(w)*delta
        X=s.x[:,None]; U=s.x[None]; ga=s.h/rho*s.c*s.R[:,None]*(np.exp(-np.clip(1-U,0,None)-lam*(X-U)**2)*(s.wl/s.w)[None]+np.exp(-(1+U)-lam*(X+U)**2)); return (np.diag(s.S)+s.q[:,None]*ga*s.q[None])@s.G
    def val(s,rho,kind='r'):
        def f(l):
            Mx=s.mat(rho,np.exp(l)); return (np.log(np.linalg.eigvals(Mx).real.max()) if kind=='r' else np.log(np.linalg.norm(Mx,2)))+np.exp(l)*s.v
        a=np.log(.0195/s.eps**2); m=minimize_scalar(f,bounds=(a-4,a+3),method='bounded',options=dict(xatol=1e-5)); return m.fun/s.h,np.exp(m.x)
def star(T,h,K=3.):
    """threshold: ln(e^{s*}/T) where max_v value(v) = 0; the grid in v is refined twice around its maximum"""
    rl=np.log(mf.loc(J2)[0]*1/(1-np.exp(-(1+K)))); vs=np.geomspace(1e-5,8.,28)*h; lo,hi=rl-.05,rl+1.6
    for lev in range(3):
        ms=[M(v,T,h,K) for v in vs]
        def top(q): L=[m.val(np.exp(q))[0] for m in ms]; i=int(np.argmax(L)); return max(L),i
        q=brentq(lambda q:top(q)[0]-1e-9,lo,hi,xtol=1e-5); i=top(q-1e-5)[1]; v=vs[i]; r_=vs[1]/vs[0]; vs=np.geomspace(v/r_,min(v*r_,8*h),9); lo,hi=q-.02,q+.02
    return rl,q,v
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'consts'; r,b,k=mf.loc(J2); sl=mf.loc_slope(J2)
    if w=='consts':
        print('spectral elements: b=%.7f kappa=%.6f S0=%.6f S1=%.6f'%(b,k,sl['S0'],sl['S1'])); a=fd_consts(700); c=fd_consts(1400); e=(4*c-a)/3
        print('finite differences (Richardson): b=%.7f kappa=%.6f S0=%.6f S1=%.6f'%tuple(e[:4])); print('identities: int phi^2=1; int phi\'^2=%.6f against 2 kappa/J2=%.6f;  b<|x|>_K=%.6f against <x^2>+int|x|phi\'^2-phi(0)^2 (see text)'%(e[7],2*e[1]/J2,e[6]))
        print('second order in h: int phi^(2)^2=%.6f, gamma=(3/4)(int phi^(2)^2-P^2)=%.6f (P=int phi^(1)^2)'%(e[9],.75*(e[9]-e[7]**2)))
    if w=='value':
        for T in (None,3.,1.,.3,.15):
            for h in ((.2,.05,.01) if T is None or T>=1 else (.02,.005) if T==.3 else (5e-5,)):
                if T is not None and h*T*np.expm1(1/T)>=1: continue
                rl=r/(1-np.exp(-4.)); L=[(v,)+M(v,T,h).val(rl) for v in np.geomspace(1e-8,.02,13)*h]; i=int(np.argmax([q[1] for q in L])); v0=L[0]; eps=(J2*v0[0]/(3*h))**(1/3)
                print('T=%s h=%g: at rho_loc value/(1.5 eps^2)=%.3f (S0+S1/T=%.3f) at eps=%.1e;  max value=%.4f at v/h=%.2e'%(T,h,v0[1]/(1.5*eps**2),sl['S0']+(0 if T is None else sl['S1']/T),eps,L[i][1],L[i][0]/h),flush=True)
    if w=='norm':
        F=lambda b_:minimize_scalar(lambda kk:E(kk,b_)+2*kk/J2,bounds=(0,60),method='bounded',options=dict(xatol=1e-7)).fun
        x,wq,wl,A=mf.mesh(mf.LOCED); S=-A/wq[:,None]-np.diag(x); X=x[:,None]; U=x[None]; E=lambda kap,b_: np.linalg.eigvals(S+b_*(np.exp(-kap*(X-U)**2)+np.exp(-kap*(X+U)**2))*wq).real.max()
        for T in (None,1.,.3):
            for h in ((.2,.02) if T!=.3 else (.02,)):
                q=np.log(r/(1-np.exp(-4.)))+.05; Fv=F(b*np.exp(-.05)); print('T=%s h=%g ln rho=ln rho_loc+0.05, F=%.4f: '%(T,h,Fv),'  '.join('eps=%.1e: %.4f'%((J2*v/(3*h))**(1/3),M(v,T,h).val(np.exp(q),'n')[0]/(1.5*(J2*v/(3*h))**(1/3))) for v in np.geomspace(1e-9,1e-3,6)*h),flush=True)
    if w=='star':
        for T,h in ((None,.2),(None,.05),(1.,.1),(1.,.02),(.3,.02)) if len(sys.argv)<3 else ((float(sys.argv[2]),float(sys.argv[3])),):
            rl,q,v=star(T,h); print('T=%s h=%g K=3: ln rho_loc=%.4f  ln rho*=%.4f  v*/h=%.4f'%(T,h,rl,q,v/h),flush=True)
