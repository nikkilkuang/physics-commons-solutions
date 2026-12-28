"""Domain-decomposed wedge solver (coupling family, M = 4 physical).  Strip coordinate zeta=S+ic, patches in S:
 tip patch(es) S>Sa (T1) and optionally S<-Sb (T2) with a logarithmic map, outer patch containing the apex zeta=0.
 C^1 (and second S-derivative) matching on the interfaces is added to the least-squares system."""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle, numpy as np
from wedge import *
from wedgeM import WedgeM, tipexp
from res3_gen import res3
from scipy.special import eval_jacobi
import warnings; warnings.filterwarnings('ignore',category=RuntimeWarning)
def qrp(A,b,rc=1e-12):
    """column-scaled least squares by pivoted QR (basic solution)"""
    sc=np.sqrt((A**2).sum(0)); sc[sc==0]=1; Q,R,P=sla.qr(A/sc,mode='economic',pivoting=True,check_finite=False,overwrite_a=True); d=np.abs(np.diag(R)); k=int((d>rc*d[0]).sum())
    y=Q.T@b; z=np.zeros((A.shape[1],)+b.shape[1:]); z[P[:k]]=sla.solve_triangular(R[:k,:k],y[:k],check_finite=False); return (z.T/sc).T
def xmap(kind,lo,hi,a,S):
    """x in [-1,1], S'(x), S''(x)"""
    S=np.asarray(S,float)
    if kind=='mid':
        x=(2*S-lo-hi)/(hi-lo); o=np.ones_like(x); return x,o*(hi-lo)/2,0*o
    y=(S-lo) if kind=='up' else (hi-S); t=np.maximum(y,0)*1.0
    for _ in range(80):
        f=t+a*(1-np.exp(-2*t))-y; d=f/(1+2*a*np.exp(-2*t)); t=t-d
        if np.abs(d).max()<1e-14: break
    q=np.exp(-2*t); x=1-2*q; S1=a/2+1/(4*q); S2=1/(8*q*q)
    return (x,S1,S2) if kind=='up' else (-x,S1,-S2)
def smapx(kind,lo,hi,a,x):
    if kind=='mid': return (lo+hi)/2+(hi-lo)/2*x
    q=(1-x)/2 if kind=='up' else (1+x)/2; y=-0.5*np.log(q)+a*(1-q); return lo+y if kind=='up' else hi-y
class DD(WedgeM):
    def __init__(s,K,base=(24,10),apex=(7,12,0),tip1=(18,8,0.9,0.5),tip2=None,na=(9,12),tri=0.5,wm=3.0):
        """tipX = (nx,nc,S0,a) patch |S|>S0 with stretching a; base=(nx,nc[,a])"""
        s.K=float(K); s.apex=apex; s.spec=dict(K=float(K),base=base,apex=apex,tip1=tip1,tip2=tip2,na=na,tri=tri,wm=wm); s.wm=wm; P=[]
        hi=tip1[2] if tip1 else np.inf; lo=-tip2[2] if tip2 else -np.inf; ab=base[2] if len(base)>2 else 0.6
        if tip1 and tip2: P.append(('mid',lo,hi,0.,base[0],base[1],True))
        elif tip1: P.append(('down',lo,hi,ab,base[0],base[1],True))
        elif tip2: P.append(('up',lo,hi,ab,base[0],base[1],True))
        else: raise ValueError('need a tip patch')
        if tip1: P.append(('up',tip1[2],np.inf,tip1[3],tip1[0],tip1[1],False))
        if tip2: P.append(('down',-np.inf,-tip2[2],tip2[3],tip2[0],tip2[1],False))
        s.P=P; J,N,I=apex; s.am=[(j,n,i) for i in range(I+1) for j in range(J) for n in range(N) if (j+2*i+n)<=max(J,N) and not (i==0 and j==0 and n==0)]
        s.sms=[[(j,n) for j in range(p[5]) for n in range(max(4,int(round(p[4]*(1-tri*j/p[5])))))] for p in P]
        s.nbs=[len(q)+(len(s.am) if p[6] else 0) for p,q in zip(P,s.sms)]; s.off=np.concatenate([[0],np.cumsum(s.nbs)]); s.nb=int(s.off[-1])
        SS,CC,WW,s.idx=[],[],[],[]; n0=0
        for p in P:
            mx=int(1.35*p[4])+4; mc=int(1.35*p[5])+3; x=np.cos(np.pi*(np.arange(mx)+0.5)/mx)[::-1]; c=(np.arange(mc)+0.5)*np.pi/2/mc
            X=np.repeat(x,mc); C=np.tile(c,mx); S=smapx(p[0],p[1],p[2],p[3],X); s1=xmap(p[0],p[1],p[2],p[3],S)[1]
            w=np.sqrt(s1*np.sqrt(1-X**2)/(mx*mc))*np.pi/2/np.sqrt(np.pi)
            if p[6]:
                nr,na_=na; q=(np.arange(nr)+0.5)/nr; rm=min(0.8,0.95*abs(p[2]),0.95*abs(p[1])); rho=rm*q**max(1.0,s.K); al=(np.arange(na_)+0.5)*np.pi/na_
                Rr=np.repeat(rho,na_); Al=np.tile(al,nr); S=np.concatenate([S,Rr*np.cos(Al)]); C=np.concatenate([C,Rr*np.sin(Al)])
                w=np.concatenate([w,np.sqrt(Rr*rm*max(1.0,s.K)*(np.repeat(q,na_))**(max(1.0,s.K)-1)/(nr*na_))])
            SS.append(S); CC.append(C); WW.append(w); s.idx.append((n0,n0+len(S))); n0+=len(S)
        s.S,s.C,s.w=map(np.concatenate,(SS,CC,WW)); s.sm=s.sms[0]; s.setup(); s.match()
    def pb(s,i,S,C,K=None):
        """basis of patch i (6,npt,nbs[i])"""
        K=s.K if K is None else K; p=s.P[i]; S=np.asarray(S,float); C=np.asarray(C,float); x,S1,S2=xmap(p[0],p[1],p[2],p[3],S); nx=p[4]
        th=np.arccos(np.clip(x,-1,1)); n=np.arange(nx); T=np.cos(np.outer(th,n)); sth=np.maximum(np.sin(th),1e-150)
        T1=n*np.sin(np.outer(th,n))/sth[:,None]; e=np.abs(1-x*x)<1e-13
        T2=(x[:,None]*T1-n**2*T)/np.maximum(1-x*x,1e-300)[:,None]
        if e.any(): sg=np.sign(x[e])[:,None]; T1[e]=sg**(n+1)*n**2; T2[e]=sg**n*n**2*(n**2-1)/3.
        Ts=T1/S1[:,None]; Tss=T2/S1[:,None]**2-T1*(S2/S1**3)[:,None]; M=np.zeros((6,len(S),s.nbs[i])); q=0
        jn=np.array(s.sms[i]); j,nn=jn[:,0],jn[:,1]; co=np.cos(2*np.outer(C,j)); si=np.sin(2*np.outer(C,j)); m=len(jn)
        M[0,:,:m]=T[:,nn]*co; M[1,:,:m]=Ts[:,nn]*co; M[2,:,:m]=-2*j*T[:,nn]*si; M[3,:,:m]=Tss[:,nn]*co; M[4,:,:m]=-2*j*Ts[:,nn]*si; M[5,:,:m]=-4*j*j*T[:,nn]*co
        if p[6]:
            G,(L,psi,g,dg,r)=s.geom(S,C,K); Z=G[0]; rL=(r*Z)[:,None]; rLL=(r*(1-2*r*r))[:,None]; a=np.array(s.am); j,nn,ii=a[:,0],a[:,1],a[:,2]
            al=(j+2*ii)*K; r=r[:,None]; g=g[:,None]; dg=dg[:,None]; X=2*r*r-1; P=eval_jacobi(nn,0,al,X); P1=np.where(nn>0,(nn+al+1)/2*eval_jacobi(np.maximum(nn-1,0),1,al+1,X),0.); P2=np.where(nn>1,(nn+al+1)*(nn+al+2)/4*eval_jacobi(np.maximum(nn-2,0),2,al+2,X),0.)
            ra=r**al; R=ra*P; Rr=al*r**(al-1)*P+ra*4*r*P1; Rrr=al*(al-1)*r**(al-2)*P+8*al*ra*P1+ra*(16*r*r*P2+4*P1); FL=Rr*rL; FLL=Rrr*rL**2+Rr*rLL
            co=np.cos(np.outer(psi,j)); si=np.sin(np.outer(psi,j)); Fl=FL*co; Fp=-j*K*R*si; Fll=FLL*co; Flp=-j*K*FL*si; Fpp=-(j*K)**2*R*co
            Fe=(Fl-1j*Fp)/2; Fee=(Fll-Fpp-2j*Flp)/4; Feb=(Fll+Fpp)/4; Fz=g*Fe; Fzz=g*g*Fee+g*dg*Fe; Fzb=np.abs(g)**2*Feb
            M[0,:,m:]=R*co; M[1,:,m:]=2*Fz.real; M[2,:,m:]=-2*Fz.imag; M[3,:,m:]=2*Fzz.real+2*Fzb; M[5,:,m:]=-2*Fzz.real+2*Fzb; M[4,:,m:]=-2*Fzz.imag
        return M
    def basis(s,S,C,K=None):
        G,_=s.geom(S,C,K); M=np.zeros((6,len(S),s.nb))
        for i,(a,b) in enumerate(s.idx): M[:,a:b,s.off[i]:s.off[i+1]]=s.pb(i,S[a:b],C[a:b],K)
        return M,G
    def match(s,K=None):
        R=[]; 
        for i in range(1,len(s.P)):
            p=s.P[i]; S0=p[1] if p[0]=='up' else p[2]; nc=max(p[5],s.P[0][5])+4; c=(np.arange(nc)+0.5)*np.pi/2/nc; S=np.full(nc,S0)
            a=s.pb(0,S,c,K); b=s.pb(i,S,c,K); w=s.wm/np.sqrt(nc)
            for d,f in ((0,2.0),(1,1.0),(3,0.3)):
                q=np.zeros((nc,s.nb)); q[:,:s.off[1]]=a[d]; q[:,s.off[i]:s.off[i+1]]=-b[d]; R.append(w*f*q)
        R=np.vstack(R); s.MR=np.kron(np.eye(3),R); return s.MR
    def _res(s,c,M,G,k,m,lam): return np.concatenate([WedgeM._res(s,c,M,G,k,m,lam),s.MR@c])
    def jac(s,c,k,m,lam):
        r,J=WedgeM.jac(s,c,k,m,lam); return np.concatenate([r,s.MR@c]),np.vstack([J,np.hstack([s.MR,np.zeros((len(s.MR),3))])])
    def dK(s,c,k,m,lam,h=1e-5):
        o=[]
        for sg in (1,-1): d=s.like(s.K+sg*h); o.append(d.residual(c,k,m,lam))
        return (o[0]-o[1])/(2*h)
    def like(s,K):
        d=DD.__new__(DD); d.__dict__.update(s.__dict__); d.K=float(K); d.spec=dict(s.spec,K=float(K)); d.M,d.G=d.basis(d.S,d.C); d.match(); return d
    def which(s,S):
        o=np.zeros(len(S),int)
        for i in range(1,len(s.P)): o[(S>=s.P[i][1])&(S<=s.P[i][2])]=i
        return o
    def at(s,c,S,C):
        """(3 fields, 6 derivatives, npt)"""
        S=np.asarray(S,float); C=np.asarray(C,float); c=c.reshape(3,s.nb); w=s.which(S); o=np.zeros((3,6,len(S)))
        for i in range(len(s.P)):
            q=w==i
            if q.any(): M=s.pb(i,S[q],C[q]); o[:,:,q]=np.einsum('dpb,fb->fdp',M,c[:,s.off[i]:s.off[i+1]])
        return o
    def row(s,S0,C0,f):
        v=np.zeros(3*s.nb); S0=float(np.clip(S0,-300,300)); i=int(s.which(np.array([S0]))[0]); b=s.pb(i,np.array([S0]),np.array([float(C0)]))[0,0]
        v[f*s.nb+s.off[i]:f*s.nb+s.off[i+1]]=b; return v
    def refit(s,ev,ders=True):
        """least-squares transfer from ev(S,C)->(3,6,npt), values and first derivatives"""
        o=ev(s.S,s.C); w=s.w[:,None]; c=np.zeros((3,s.nb))
        for i,(a,b) in enumerate(s.idx):
            u,v=s.off[i],s.off[i+1]; L=[s.M[d][a:b,u:v]*w[a:b]*f for d,f in ((0,3.),(1,1.),(2,1.),(3,.3),(5,.3))]; Rh=[np.stack([o[q][d][a:b]*w[a:b,0]*f for q in range(3)],1) for d,f in ((0,3.),(1,1.),(2,1.),(3,.3),(5,.3))]
            if not ders: L,Rh=L[:1],Rh[:1]
            c[:,u:v]=qrp(np.vstack(L),np.vstack(Rh),1e-11).T
        return c.ravel()
def evold(D,c):
    """evaluator for old single-patch Wedge objects"""
    def ev(S,C): M,_=D.basis(S,C); return np.einsum('dpb,fb->fdp',M,c.reshape(3,D.nb))
    return ev

def newtonD(D,c,M,rows,targets,free='lam',maxit=8,tol=1e-9,rc=1e-12,verbose=False,Wt=30.,k=1.,m=2.,cap=None):
    """Gauss-Newton with pivoted QR; free: 'lam' (coupling M), 'K' (wedge order) or None. returns D,c,M,history,ok"""
    n=3*D.nb; H=[]
    for it in range(maxit):
        r,J=D.jac(c,k,m,M); H.append(np.linalg.norm(r))
        if verbose: print(it,H[-1],D.K,M,flush=True)
        if not np.isfinite(H[-1]) or H[-1]>1e6: return D,c,M,H,False
        cols=[J[:,:n]]
        if free=='lam': cols.append(J[:,n+2:n+3])
        elif free=='K': cols.append(D.dK(c,k,m,M)[:,None])
        Q=np.hstack(cols); ex=np.zeros((len(rows),Q.shape[1])); 
        for i,a in enumerate(rows): ex[i,:n]=Wt*a
        g=np.array([a@c-t for a,t in zip(rows,targets)]); dx=qrp(np.vstack([Q,ex]),-np.concatenate([r,Wt*g]),rc)
        mx=max(np.abs(D.M[0]@dx[f*D.nb:(f+1)*D.nb]).max() for f in range(2)); t=1. if cap is None else min(1.,cap/max(mx,1e-300)); c=c+t*dx[:n]
        if free=='lam': M=M+t*dx[n]
        elif free=='K':
            if not 0.2<D.K+t*dx[n]<30: return D,c,M,H,False
            D=D.like(D.K+t*dx[n])
        if t==1. and (mx<tol or (it>2 and mx<1e-5 and H[-1]>0.9*H[-2])): break
    H.append(np.linalg.norm(D.residual(c,k,m,M))); return D,c,M,H,bool(mx<1e-4 and H[-1]<1e-2)
