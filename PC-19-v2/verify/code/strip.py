"""Strip solver: K=1 disk in conformal strip coordinates zeta=s+i c, s in R, c in [0,pi/2] (reflection-symmetric sector),
c=pi/2 is the S^k axis (N=0), c=0 the mirror line; the points s=+-infinity are the two axis points on the mirror line.
Basis T_n(x) cos(2 j c), s=atanh(x)+kap*x (+ kap2*(x^2-1)... asymmetric option)."""
import numpy as np, scipy.linalg as sla
from res2_gen import res2, NAMES
class Strip:
    def __init__(s,nx=40,nc=8,kap=0.0,skew=0.0,mx=None,mc=None,tri=True,xs=None):
        s.nx,s.nc,s.kap,s.skew=nx,nc,kap,skew
        s.modes=[(j,n) for j in range(nc) for n in range(nx if not tri else max(4,int(round(nx*(1-0.6*j/nc)))))]
        s.nb=len(s.modes)
        mx=mx or int(1.35*nx)+4; mc=mc or int(1.4*nc)+3
        x=np.cos(np.pi*(np.arange(mx)+0.5)/mx)[::-1]; c=(np.arange(mc)+0.5)*np.pi/2/mc
        s.x,s.c=x,c; s.mx,s.mc=mx,mc
        s.M,s.G=s.mats(x,c)
        s.XX=np.repeat(x,mc); s.CC=np.tile(c,mx)
        # row weights: the rows carry e^{2 omega}=sech^2 s ; use weight ~ local scale so that rows are O(1) in the neck
        s1=1/(1-s.XX**2)+s.kap+2*s.skew*s.XX
        s.w=np.sqrt(s1/ (mx*mc))*np.sqrt(np.sqrt(1-s.XX**2)*np.pi/2)
    def smap(s,x):
        S=np.arctanh(x)+s.kap*x+s.skew*(x*x-1); S1=1/(1-x*x)+s.kap+2*s.skew*x; S2=2*x/(1-x*x)**2+2*s.skew
        return S,S1,S2
    def mats(s,x,c):
        x=np.asarray(x,float); c=np.asarray(c,float)
        S,S1,S2=s.smap(x)
        th=np.arccos(np.clip(x,-1,1)); n=np.arange(s.nx)
        T=np.cos(np.outer(th,n)); sth=np.sin(th)
        T1=n*np.sin(np.outer(th,n))/sth[:,None]
        # T'' = (x T' - n^2 T)/(1-x^2)
        T2=(x[:,None]*T1-n**2*T)/(1-x*x)[:,None]
        Ts=T1/S1[:,None]; Tss=T2/S1[:,None]**2-T1*(S2/S1**3)[:,None]
        nr,nq=len(x),len(c); M=np.zeros((6,nr,nq,s.nb))
        for q,(j,nn) in enumerate(s.modes):
            co=np.cos(2*j*c); si=np.sin(2*j*c)
            M[0,:,:,q]=np.outer(T[:,nn],co); M[1,:,:,q]=np.outer(Ts[:,nn],co); M[2,:,:,q]=np.outer(T[:,nn],-2*j*si)
            M[3,:,:,q]=np.outer(Tss[:,nn],co); M[4,:,:,q]=np.outer(Ts[:,nn],-2*j*si); M[5,:,:,q]=np.outer(T[:,nn],-4*j*j*co)
        SS=np.repeat(S,nq); CC=np.tile(c,nr)
        se=1/np.cosh(SS); ta=np.tanh(SS); cc=np.cos(CC); sc=np.sin(CC)
        Z=se*cc; G=(Z,-ta*Z,-se*sc,-ta,-np.tan(CC),se**2,-ta,0*CC)
        return M.reshape(6,nr*nq,s.nb),G
    def fields(s,c,M=None):
        M=s.M if M is None else M; c=c.reshape(3,s.nb)
        return [M[d]@c[f] for f in range(3) for d in range(6)]
    def residual(s,c,k,m,lam,split=False):
        F,_=res2(s.fields(c),s.G,k,m,lam)
        R=[s.w*np.broadcast_to(f,s.w.shape) for f in F]
        return R if split else np.concatenate(R)
    def jac(s,c,k,m,lam):
        F,J=res2(s.fields(c),s.G,k,m,lam); npt=len(s.w)
        r=np.concatenate([s.w*np.broadcast_to(f,s.w.shape) for f in F])
        Jm=np.zeros((5*npt,3*s.nb+3))
        for (i,v),val in J.items():
            val=np.broadcast_to(val,s.w.shape)*s.w
            if v>=18: Jm[i*npt:(i+1)*npt,3*s.nb+v-18]=val
            else:
                f,d=divmod(v,6); Jm[i*npt:(i+1)*npt,f*s.nb:(f+1)*s.nb]+=val[:,None]*s.M[d]
        return r,Jm
    def fit(s,fA,fC,fE=None):
        """fields as functions of (S,c) arrays -> coefficients (B,C,E)"""
        S=s.smap(s.XX)[0]; Q,R=np.linalg.qr(s.M[0])
        f=lambda v: np.linalg.solve(R,Q.T@v)
        A=fA(S,s.CC); C=fC(S,s.CC); E=fE(S,s.CC) if fE else 0*A
        Z=s.G[0]
        return np.concatenate([f(A-Z**2*E),f(C),f(E)])
    def ev(s,c,S0,c0,f):
        """value of field f (0=B,1=C,2=E) at strip points"""
        from scipy.optimize import brentq
        xx=[brentq(lambda x:s.smap(np.array([x]))[0][0]-S,-1+1e-15,1-1e-15) if np.isfinite(S) else np.sign(S)*(1-1e-15) for S in np.atleast_1d(S0)]
        M,_=s.mats(np.array(xx),np.atleast_1d(c0)); return M[0]@c.reshape(3,s.nb)[f]
def solve_ls(Jm,rhs,rcond=1e-13):
    sc=np.sqrt((Jm**2).sum(0)); sc[sc==0]=1
    Q=Jm/sc; G=Q.T@Q
    w,U=sla.eigh(G,overwrite_a=True,check_finite=False,driver='evd')
    keep=w>rcond*w[-1]
    return (U[:,keep]@((U[:,keep].T@(Q.T@rhs))/w[keep]))/sc,w
def newton(D,c,k,m,lam,tol=1e-11,maxit=25,verbose=False,rcond=1e-13,maxstep=None,damp=True):
    hist=[]
    for it in range(maxit):
        r,Jm=D.jac(c,k,m,lam); nr=np.linalg.norm(r); hist.append(nr)
        if verbose: print(it,nr)
        if not np.isfinite(nr): return c,hist,False
        if nr<tol: return c,hist,True
        dx,w=solve_ls(Jm[:,:3*D.nb],-r,rcond)
        mx=max(np.abs(D.M[0]@dx[f*D.nb:(f+1)*D.nb]).max() for f in range(3))
        t=1.0 if maxstep is None else min(1.0,maxstep/mx)
        if damp:
            for _ in range(14):
                rn=np.linalg.norm(D.residual(c+t*dx,k,m,lam))
                if np.isfinite(rn) and rn<(1-1e-4*t)*nr: break
                t*=0.5
            else: return c,hist,nr<1e-7
        c=c+t*dx
        if t==1.0 and mx<1e-10: return c,hist,hist[-1]<1e-5
    return c,hist,hist[-1]<1e-7
