"""Wedge solver with real order K in the strip coordinate zeta = log((1+w)/(1-w)), w=z^K, z the disk coordinate.
Corners: T1 (s=+inf, psi=0), T2 (s=-inf, psi=pi) on the axis N=0; apex O at zeta=0 (cone angle 2pi/K before unfolding).
Smooth solutions on S^{k+2} with D_q symmetry <-> K=q integer.  Basis: T_n(x) cos(2jc) plus apex functions
r^{jK+2iK+2n} cos(j psi)."""
import numpy as np, scipy.linalg as sla
from res2_gen import res2
from strip import solve_ls
class Wedge:
    def __init__(s,K=1.0,nx=30,nc=8,kap=0.0,skew=0.0,apex=(5,4,1),mx=None,mc=None,tri=0.6,na=(9,12)):
        s.K=float(K); s.nx,s.nc,s.kap,s.skew,s.apex,s.tri=nx,nc,kap,skew,apex,tri; s.na=na
        s.sm=[(j,n) for j in range(nc) for n in range(max(4,int(round(nx*(1-tri*j/nc)))))]
        J,N,I=apex
        s.am=[(j,n,i) for i in range(I+1) for j in range(J) for n in range(N) if (j+2*i+n)<=max(J,N) and not (i==0 and j==0 and n==0)]
        s.nb=len(s.sm)+len(s.am)
        mx=mx or int(1.3*nx)+4; mc=mc or int(1.35*nc)+3; s.mx,s.mc=mx,mc
        x=np.cos(np.pi*(np.arange(mx)+0.5)/mx)[::-1]; c=(np.arange(mc)+0.5)*np.pi/2/mc
        XX=np.repeat(x,mc); CC=np.tile(c,mx); SS=s.smap(XX)[0]
        s1=s.smap(XX)[1]; w=np.sqrt(s1*np.sqrt(1-XX**2)/(mx*mc))*np.pi/2/np.sqrt(np.pi)
        # apex points: |w| = tanh-ish small, polar in zeta upper half plane
        nr,na_=na
        q=(np.arange(nr)+0.5)/nr; rho=0.8*q**max(1.0,s.K)      # clusters like |z|
        al=(np.arange(na_)+0.5)*np.pi/na_
        Rr=np.repeat(rho,na_); Al=np.tile(al,nr)
        SS=np.concatenate([SS,Rr*np.cos(Al)]); CC=np.concatenate([CC,Rr*np.sin(Al)])
        wa=np.sqrt(Rr*0.8*max(1.0,s.K)*(np.repeat(q,na_))**(max(1.0,s.K)-1)/(nr*na_))
        s.S,s.C=SS,CC; s.w=np.concatenate([w,wa]); s.setup()
    def smap(s,x):
        S=np.arctanh(x)+s.kap*x+s.skew*(x*x-1); S1=1/(1-x*x)+s.kap+2*s.skew*x; S2=2*x/(1-x*x)**2+2*s.skew
        return S,S1,S2
    def xinv(s,S):
        S=np.asarray(S,float); x=np.clip(np.tanh(S/(1+s.kap)),-1+1e-15,1-1e-15)
        for _ in range(60):
            f,f1,_2=s.smap(x); d=(f-S)/f1; x=np.clip(x-d,-1+1e-15,1-1e-15)
            if np.abs(d).max()<1e-15: break
        return x
    def geom(s,S,C,K=None):
        K=s.K if K is None else K
        ze=S+1j*C; y=np.cos(C)/np.cosh(S)
        L=-np.arctanh(np.minimum(y,1-1e-16))/K; psi=np.angle(np.tanh(ze/2)); psi=np.abs(psi)
        g=1/(K*np.sinh(ze)); dg=-1/np.tanh(ze)     # g'/g
        Z=-np.tanh(L); r=1/np.cosh(L)
        W=r*r*np.abs(g)**2
        # d/dL ln Z = -r^2/Z ; F_s = F_L Re g + F_phi Im g ; F_c = -F_L Im g + F_phi Re g
        lsL=-r*r/Z; Zs=-r*r*g.real; Zc=r*r*g.imag; ls=lsL*g.real; lc=-lsL*g.imag
        om=(g*Z+dg)/2                       # d_zeta omega
        os,oc=2*om.real,-2*om.imag
        return (Z,Zs,Zc,ls,lc,W,os,oc),(L,psi,g,dg,r)
    def basis(s,S,C,K=None):
        K=s.K if K is None else K
        G,(L,psi,g,dg,r)=s.geom(S,C,K); Z=G[0]
        x=s.xinv(S); _,S1,S2=s.smap(x)
        th=np.arccos(np.clip(x,-1,1)); n=np.arange(s.nx)
        T=np.cos(np.outer(th,n)); sth=np.maximum(np.sin(th),1e-150)
        T1=n*np.sin(np.outer(th,n))/sth[:,None]; T2=(x[:,None]*T1-n**2*T)/np.maximum(1-x*x,1e-300)[:,None]
        Ts=T1/S1[:,None]; Tss=T2/S1[:,None]**2-T1*(S2/S1**3)[:,None]
        M=np.zeros((6,len(S),s.nb)); q=0
        for (j,nn) in s.sm:
            co=np.cos(2*j*C); si=np.sin(2*j*C)
            M[0,:,q]=T[:,nn]*co; M[1,:,q]=Ts[:,nn]*co; M[2,:,q]=-2*j*T[:,nn]*si
            M[3,:,q]=Tss[:,nn]*co; M[4,:,q]=-2*j*Ts[:,nn]*si; M[5,:,q]=-4*j*j*T[:,nn]*co; q+=1
        rL=r*Z; rLL=r*(1-2*r*r)
        for (j,nn,i) in s.am:
            be=(j+2*i)*K+2*nn
            R=r**be; Rr=be*r**(be-1); Rrr=be*(be-1)*r**(be-2)
            FL=Rr*rL; FLL=Rrr*rL**2+Rr*rLL
            co=np.cos(j*psi); si=np.sin(j*psi)
            F=R*co; Fl=FL*co; Fp=-j*K*R*si; Fll=FLL*co; Flp=-j*K*FL*si; Fpp=-(j*K)**2*R*co
            Fe=(Fl-1j*Fp)/2; Fee=(Fll-Fpp-2j*Flp)/4; Feb=(Fll+Fpp)/4
            Fz=g*Fe; Fzz=g*g*Fee+g*dg*Fe; Fzb=np.abs(g)**2*Feb
            M[0,:,q]=F; M[1,:,q]=2*Fz.real; M[2,:,q]=-2*Fz.imag
            M[3,:,q]=2*Fzz.real+2*Fzb; M[5,:,q]=-2*Fzz.real+2*Fzb; M[4,:,q]=-2*Fzz.imag; q+=1
        return M,G
    def setup(s):
        s.M,s.G=s.basis(s.S,s.C)
        W=s.G[5]; s.rw=s.w/np.sqrt(1+W)     # tame the apex growth of e^{2 omega} for K>1
    def fields(s,c,M=None):
        M=s.M if M is None else M; c=c.reshape(3,s.nb)
        return [M[d]@c[f] for f in range(3) for d in range(6)]
    def _res(s,c,M,G,k,m,lam):
        F,_=res2(s.fields(c,M),G,k,m,lam); return np.concatenate([s.rw*np.broadcast_to(f,s.rw.shape) for f in F])
    def residual(s,c,k,m,lam): return s._res(c,s.M,s.G,k,m,lam)
    def jac(s,c,k,m,lam):
        F,J=res2(s.fields(c),s.G,k,m,lam); npt=len(s.rw)
        r=np.concatenate([s.rw*np.broadcast_to(f,s.rw.shape) for f in F])
        Jm=np.zeros((5*npt,3*s.nb+3))
        for (i,v),val in J.items():
            val=np.broadcast_to(val,s.rw.shape)*s.rw
            if v>=18: Jm[i*npt:(i+1)*npt,3*s.nb+v-18]=val
            else:
                f,d=divmod(v,6); Jm[i*npt:(i+1)*npt,f*s.nb:(f+1)*s.nb]+=val[:,None]*s.M[d]
        return r,Jm
    def dK(s,c,k,m,lam,h=1e-5):
        o=[]
        for sg in (1,-1):
            M,G=s.basis(s.S,s.C,s.K+sg*h); o.append(s._res(c,M,G,k,m,lam))
        return (o[0]-o[1])/(2*h)
    def like(s,K): 
        d=Wedge.__new__(Wedge); d.__dict__.update({k:v for k,v in s.__dict__.items()}); d.K=float(K); d.M,d.G=d.basis(d.S,d.C); return d
    def row(s,S0,C0,f):
        """linear functional: field f (0 B,1 C,2 E) at strip point; S0=+-inf allowed"""
        v=np.zeros(3*s.nb)
        if np.isinf(S0):
            sg=1.0 if S0>0 else -1.0
            v[f*s.nb:(f+1)*s.nb]=[sg**n*np.cos(2*j*C0) for j,n in s.sm]+[(1.0 if sg>0 else np.cos(j*np.pi)) for j,n,i in s.am]
            return v
        M,_=s.basis(np.array([float(S0)]),np.array([float(C0)])); v[f*s.nb:(f+1)*s.nb]=M[0,0]; return v
    def fit(s,fA,fC,fE=None):
        w=s.w[:,None]; f=lambda v: np.linalg.lstsq(s.M[0]*w,v*s.w,rcond=1e-11)[0]
        A=fA(s.S,s.C); C=fC(s.S,s.C); E=fE(s.S,s.C) if fE else 0*A
        return np.concatenate([f(A-s.G[0]**2*E),f(C),f(E) if fE else np.zeros(s.nb)])
def newton_K(D,c,p,rows,targets,free='K',maxit=20,verbose=False,rcond=1e-13,dtol=1e-8,maxstep=None):
    """solve residual=0, rows.c=targets with unknown (c, p[free]) ; returns D,c,p,hist,ok"""
    hist=[]; n=3*D.nb; rows=[np.asarray(r) for r in rows]
    for it in range(maxit):
        r,Jm=D.jac(c,p['k'],p['m'],p['lam']); nr=np.linalg.norm(r)
        g=np.array([a@c-t for a,t in zip(rows,targets)]); hist.append(nr)
        if verbose: print(it,nr,np.abs(g).max() if len(g) else 0,D.K,p)
        if not np.isfinite(nr) or nr>1e6: return D,c,p,hist,False
        cols=[Jm[:,:n]]
        if free=='K': cols.append(D.dK(c,p['k'],p['m'],p['lam'])[:,None])
        elif free: cols.append(Jm[:,n+'k m lam'.split().index(free)][:,None])
        Q=np.concatenate(cols,1); extra=np.zeros((len(rows),Q.shape[1])); W=30.0
        for i,a in enumerate(rows): extra[i,:n]=W*a
        dx,w=solve_ls(np.vstack([Q,extra]),-np.concatenate([r,W*g]),rcond)
        mx=max(np.abs(D.M[0]@dx[f*D.nb:(f+1)*D.nb]).max() for f in range(2)); t=1.0 if maxstep is None else min(1.0,maxstep/max(mx,1e-300))
        if free and maxstep is not None: t=min(t,0.3/max(abs(dx[n]),1e-300))
        c=c+t*dx[:n]
        if free=='K': 
            if not (0.2<D.K+t*dx[n]<20): return D,c,p,hist,False
            D=D.like(D.K+t*dx[n])
        elif free: p=dict(p); p[free]+=t*dx[n]
        if t==1.0 and mx<dtol: return D,c,p,hist,True
    return D,c,p,hist,False
def info(D,c,p):
    """invariants: u range, 5-volume, corner radii, LCF defect"""
    M=D.M; B=M[0]@c[:D.nb]; C=M[0]@c[D.nb:2*D.nb]; E=M[0]@c[2*D.nb:]
    u=np.exp(C); return dict(K=D.K,umin=u.min(),umax=u.max(),uT1=float(np.exp(D.row(np.inf,0,1)@c)),uT2=float(np.exp(D.row(-np.inf,0,1)@c)),uO=float(np.exp(D.row(1e-9,1e-9,1)@c)),Z2E=np.abs(D.G[0]**2*E).max())

def lm_K(D,c,p,rows,targets,free='K',maxit=60,rcond=1e-13,dtol=1e-7,ftol=1e-10,verbose=False,Kw=1.0,cap=0.6,tmax=None):
    """Levenberg-Marquardt version of newton_K with residual decrease enforced (globalised)."""
    import time
    t0=time.time(); n=3*D.nb; rows=[np.asarray(r) for r in rows]; Wc=10.0; hist=[]
    def full(D,c,p):
        r=D.residual(c,p['k'],p['m'],p['lam']); g=np.array([a@c-t for a,t in zip(rows,targets)]); return np.concatenate([r,Wc*g])
    f=full(D,c,p); nf=np.linalg.norm(f); mu=1e-3
    # field-value metric for the damping term
    H=D.M[0]*D.w[:,None]
    for it in range(maxit):
        hist.append(nf)
        if tmax and time.time()-t0>tmax: break
        if verbose: print(it,nf,D.K,mu)
        if not np.isfinite(nf): return D,c,p,hist,False
        if nf<ftol: return D,c,p,hist,True
        r,Jm=D.jac(c,p['k'],p['m'],p['lam']); cols=[Jm[:,:n]]
        if free=='K': cols.append(D.dK(c,p['k'],p['m'],p['lam'])[:,None])
        elif free: cols.append(Jm[:,n+'k m lam'.split().index(free)][:,None])
        Q=np.concatenate(cols,1); ex=np.zeros((len(rows),Q.shape[1]))
        for i,a in enumerate(rows): ex[i,:n]=Wc*a
        Q=np.vstack([Q,ex]); rhs=-np.concatenate([r,Wc*np.array([a@c-t for a,t in zip(rows,targets)])])
        sc=np.sqrt((Q**2).sum(0)); sc[sc==0]=1; Qs=Q/sc; Gm=Qs.T@Qs; gr=Qs.T@rhs
        w,U=sla.eigh(Gm,check_finite=False,driver='evd'); w=np.maximum(w,0); gu=U.T@gr
        acc=False
        for tr in range(8):
            dn=w+mu*w[-1]*1e-3+rcond*w[-1]
            dx=(U@(np.where(w>rcond*w[-1],gu,0)/dn))/sc
            mx=max(np.abs(D.M[0]@dx[q*D.nb:(q+1)*D.nb]).max() for q in range(2)); t=min(1.0,cap/max(mx,1e-300))
            if free: t=min(t,0.25*max(D.K,0.5)/max(abs(dx[n]),1e-300))
            cn=c+t*dx[:n]; Dn=D; pn=p
            if free=='K':
                Kn=D.K+t*dx[n]
                if not(0.25<Kn<15): mu*=10; continue
                Dn=D.like(Kn)
            elif free: pn=dict(p); pn[free]+=t*dx[n]
            fn=full(Dn,cn,pn); nn=np.linalg.norm(fn)
            if np.isfinite(nn) and nn<nf*(1-1e-4*t): acc=True; break
            mu=max(mu*10,1e-6)
        if not acc: return D,c,p,hist,nf<1e-3
        D,c,p,nf=Dn,cn,pn,nn; mu=mu/6 if t==1.0 else mu
        if mu<1e-9: mu=0.0
        if t==1.0 and mx<dtol: return D,c,p,hist,True
    return D,c,p,hist,nf<1e-3
