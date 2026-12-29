# Fixed point iteration for (S1)-(S3) on the test orbit surface of geom.py (P1 finite elements).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
import geom as G
class Dom:
    def __init__(s,fn):
        d=np.load(fn); s.p=d['p']; s.t=d['t']; p,t=s.p,s.t; s.n=len(p)
        x=p[t]; s.c=x.mean(1)
        D=np.stack([x[:,1]-x[:,0],x[:,2]-x[:,0]],axis=2); det=D[:,0,0]*D[:,1,1]-D[:,0,1]*D[:,1,0]; s.a=det/2
        inv=np.empty_like(D); inv[:,0,0]=D[:,1,1]; inv[:,1,1]=D[:,0,0]; inv[:,0,1]=-D[:,0,1]; inv[:,1,0]=-D[:,1,0]; inv/=det[:,None,None]
        g=np.array([[-1,-1],[1,0],[0,1]],float); s.B=np.einsum('ik,ekj->eij',g,inv)   # grad of basis fct i
        # mid-edge quadrature (3 points) for weights
        s.q=np.stack([(x[:,0]+x[:,1])/2,(x[:,1]+x[:,2])/2,(x[:,2]+x[:,0])/2],axis=1)
        s.ph=np.array([[.5,.5,0],[0,.5,.5],[.5,0,.5]])   # basis values at quadrature points
        qq=s.q.reshape(-1,2)
        s.bq=G.b(qq).reshape(-1,3); s.e2q=np.exp(2*G.mu(qq)).reshape(-1,3); s.bn=G.b(p)
        s.e2c=np.exp(2*G.mu(s.c)); s.bc=G.b(s.c)
        h=1e-6; tol=1e-7
        s.gamma=(p[:,0]<tol)|(np.abs(G.dc(p))<tol)
        s.sig=(np.abs(G.d1(p))<tol)|(np.abs(G.d2(p))<tol)
        s.rn=G.rr(p); s.out=s.rn>G.ROUT-1e-6; s.inn=s.rn<=G.R+1e-6; s.bR=np.abs(s.rn-G.R)<1e-6
        s.tin=G.rr(s.c)<G.R
        s.I=np.repeat(t,3,axis=1).ravel(); s.J=np.tile(t,(1,3)).ravel()
        # outer boundary edges
        ed=np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1); u,cn=np.unique(ed,axis=0,return_counts=True); be=u[cn==1]
        s.be=be; s.obe=be[s.out[be].all(1)]
    def grad(s,u): return np.einsum('eij,ei->ej',s.B,u[s.t])
    def mat(s,K): return sp.csr_matrix((K.ravel(),(s.I,s.J)),shape=(s.n,s.n))
def dir_solve(A,F,mask,val):
    u=np.zeros(A.shape[0]); u[mask]=val[mask] if np.ndim(val) else val; fr=~mask
    u[fr]=sla.splu(A[fr][:,fr].tocsc()).solve((F-A@u)[fr]); return u
def Amat(s,f,Nc):
    g=s.grad(f); g[~s.tin]=0; S2=Nc**2/s.e2c*(g**2).sum(1); CS=np.sqrt(1+S2)
    A=np.zeros((len(g),2,2)); A[:,0,0]=A[:,1,1]=CS
    A-= (Nc**2/s.e2c/CS)[:,None,None]*np.einsum('ei,ej->eij',g,g)
    return A,g,S2,CS
def rhobar(s,A):
    K=np.einsum('eik,ekl,ejl,e->eij',s.B,A,s.B,s.a); M=s.mat(K).tolil(); F=np.zeros(s.n)
    p=s.p; e=s.obe; L=np.hypot(*(p[e[:,0]]-p[e[:,1]]).T); R=G.ROUT
    M=M.tocsr()+sp.csr_matrix((np.r_[L/3,L/3,L/6,L/6]/R,(np.r_[e[:,0],e[:,1],e[:,0],e[:,1]],np.r_[e[:,0],e[:,1],e[:,1],e[:,0]])),shape=(s.n,s.n))
    sn=2*p[:,0]/R; np.add.at(F,e[:,0],L*(sn[e[:,0]]/3+sn[e[:,1]]/6)); np.add.at(F,e[:,1],L*(sn[e[:,1]]/3+sn[e[:,0]]/6))
    return dir_solve(M,F,s.gamma,0.0)
class Par: pass
def chi0(t): return G.smooth(t-1)
def coupling(s,par,Y,Ep,shift=0.0):
    """log N at the nodes from (4.3)"""
    ga=par.gamma; M=par.M; dl=par.delta; l1=par.l1
    be=-np.log(np.maximum(s.bn,1e-300))
    lam=l1*chi0(be/par.ja)+l1*chi0(1+G.EPS2*np.log(np.maximum(s.rn,1e-9)/G.R3))+l1*chi0(np.array([Ep/par.E1]))[0]+shift*l1
    Yp=np.maximum(Y,1e-300)
    # tilde c: y for y<=M, smooth concave, constant for y>=2M ; here the C^1 version y-(y-M)^2/(2M)
    y=np.minimum(Yp,2*M); ct=np.where(y<=M,y,y-(y-M)**2/(2*M))
    # log G_gamma: closed form for Y<=M, quadrature beyond
    lg=ga*np.log(np.minimum(Yp,M)); big=Yp>M
    if big.any():
        yy=Yp[big]; xs,wt=np.polynomial.legendre.leggauss(20)
        top=np.minimum(yy,2*M); 
        def inte(a,bb):
            m=(a+bb)/2; hh=(bb-a)/2; v=m[:,None]+hh[:,None]*xs[None]; c=np.where(v<=M,v,np.where(v>=2*M,1.5*M,v-(v-M)**2/(2*M)))
            return (np.exp((ga-1)*np.log(c/M))*wt).sum(1)*hh
        J=sum(inte(M+(top-M)*k/8,M+(top-M)*(k+1)/8) for k in range(8))+np.maximum(yy-2*M,0)*1.5**(ga-1)
        lg[big]=ga*np.log(M)+np.log1p(ga*J/M)
    lG=-ga*np.log(dl)-ga*lam+lg
    w=np.exp(np.minimum(lG,600))-1      # calG-1
    varpi=np.where(w<=0,0,np.where(w>=1,w-.5,w**2/2)); 
    logN=np.log(dl)+np.where(lG>500,lG,np.log1p(np.where(lG>500,0,varpi)))/ga
    dv=np.where(w<=0,0,np.where(w>=1,1,w)); ww=dv*np.where(lG>500,1,np.exp(np.minimum(lG,500)))/(1+np.where(lG>500,0,varpi)); ww=np.where(lG>500,1,ww)
    logN=np.where(s.bn<=np.exp(-2*par.ja),np.log(dl),logN); ww=np.where(s.bn<=np.exp(-2*par.ja),0,ww)
    return logN,ww
def K11(s,par,g):
    n=np.hypot(g[:,0],g[:,1])+1e-300; o=np.zeros(len(g))
    for z,a in ((G.Z1,G.A1),(G.Z2,G.A2)):
        v=s.c-np.array([0,z]); r=np.hypot(v[:,0],v[:,1]); d=r-a
        psi=(1/a+par.eps1/2)*(1-G.smooth((d-0.1)/0.4)); cs=(g*v).sum(1)/n/r; o+=psi*(3*cs**2-1)
    return o
def fsolve(s,par,f,logN,T):
    N=np.exp(logN[s.t].mean(1)); g=s.grad(f); S2=N**2/s.e2c*(g**2).sum(1); CS=np.sqrt(1+S2); W=np.sqrt(1+S2/par.c); k=1/W**2; gl=s.grad(logN)
    bb=s.bq.mean(1); Kst=np.einsum('eik,ejk,e->eij',s.B,s.B,s.a*bb*N/W)
    wq=s.a[:,None]/3
    phb=np.einsum('qi,eq->ei',s.ph,s.bq*wq)                       # int b phi_i
    adv=np.einsum('ejk,ek->ej',s.B,gl)*(k*N/W)[:,None]            # grad phi_j . grad logN
    Kad=-np.einsum('ei,ej->eij',phb,adv)
    Mm=np.einsum('qi,qj,eq->eij',s.ph,s.ph,s.bq*s.e2q*wq)*(CS/W*par.kappa)[:,None,None]
    rhs=np.einsum('qi,eq->ei',s.ph,s.bq*s.e2q*wq)*((CS/W)*(1-k)*K11(s,par,g))[:,None]
    m=s.tin[:,None,None]; A=s.mat((Kst+Kad+Mm)*m); F=np.zeros(s.n); np.add.at(F,s.t,rhs*s.tin[:,None])
    mask=s.sig|(s.rn>=G.R-1e-6); val=np.where(s.sig,T,0.0)
    used=np.zeros(s.n,bool); used[s.t[s.tin]]=True; mask=mask|~used
    return dir_solve(A,F,mask,val)
def step(s,par,f,rho_old,Ep,T,shift,full=False):
    Y=np.where(s.bn>1e-12,rho_old/np.maximum(s.bn,1e-12),0); logN,ww=coupling(s,par,Y,Ep,shift); Nc=np.exp(logN[s.t].mean(1))
    A,g,S2,CS=Amat(s,f,Nc); rho=rhobar(s,A); Y=np.where(s.bn>1e-12,rho/np.maximum(s.bn,1e-12),0); logN,ww=coupling(s,par,Y,Ep,shift)
    fn=fsolve(s,par,f,logN,T)
    return fn,rho,logN,ww,A,S2
def Eprime(s,par,rho,A):
    # int over D_a, Y>=delta/2 , of |grad U|^2 dx = 2 pi int rho grad U . A grad U
    U=np.log(np.maximum(rho,1e-12)/np.maximum(s.bn,1e-12)); gU=s.grad(U); ok=(s.bn[s.t].min(1)>=0.5*np.exp(-2*par.ja))&(G.rr(s.c)<G.R/2)&(rho[s.t].mean(1)/np.maximum(s.bc,1e-12)>par.delta/2)
    return 2*np.pi*(rho[s.t].mean(1)*np.einsum('ei,eij,ej->e',gU,A,gU)*s.a)[ok].sum()
def params(T=2.0,delta=0.25,M=3.0,ja=1.0,gamma=55.0,eps1=0.2):
    par=Par(); par.T=T; par.delta=delta; par.M=M; par.ja=ja; par.gamma=gamma; par.c=1+1/gamma; par.eps1=eps1; par.kappa=eps1/2/T; par.l1=np.log(2*M/delta)+1; par.E1=1000.0
    par.Ymax=8*G.R*np.exp(2*ja); par.g0ok=(4*gamma*par.Ymax/M)**(1/gamma)<=1.25; return par
def solve(s,par,verbose=True,nit=400,omega=0.6,tol=1e-9):
    f=np.zeros(s.n); A=np.tile(np.eye(2),(len(s.t),1,1)); rho=rhobar(s,A); Ep=0.0; hist=[]
    for sg in (0.25,0.5,0.6,0.7,0.8,0.9,1.0):
        T=min(1,2*sg)*par.T; shift=min(1,2-2*sg)
        for it in range(nit):
            fn,rn,logN,ww,A,S2=step(s,par,f,rho,Ep,T,shift); df=np.abs(fn-f).max(); dr=np.abs(rn-rho)[s.inn].max()
            f=f+omega*(fn-f); rho=rho+omega*(rn-rho); Ep=Eprime(s,par,rho,A)
            if df+dr<tol: break
        hist.append((sg,it+1,df,dr,np.sqrt(S2.max()),rho[s.inn].max(),Ep))
        if verbose: print('sigma=%.2f it=%d df=%.1e drho=%.1e  max S=%.4f  max rho on B_R/R=%.4f  E\'=%.3f'%(sg,it+1,df,dr,np.sqrt(S2[s.tin].max()),rho[s.inn].max()/G.R,Ep),flush=True)
    return f,rho,logN,ww,A,S2,Ep,hist
if __name__=='__main__':
    t0=time.time(); s=Dom(sys.argv[1]); par=params(T=float(sys.argv[2])); print('nodes',s.n,'gamma',par.gamma,'c',par.c,'gamma>=gamma_0:',par.g0ok,'Ymax',par.Ymax,'lambda1',par.l1,'R',G.R)
    out=solve(s,par,nit=int(sys.argv[3])); f,rho,logN,ww,A,S2,Ep,hist=out
    np.savez(sys.argv[4],f=f,rho=rho,logN=logN,ww=ww,S2=S2)
    N=np.exp(logN); print('f in [%.3e, %.6f]'%(f.min(),f.max()),' rho>=0:',rho.min(),' N in [%.4f, %.4f]'%(N.min(),N.max()))
    i=np.argmin(G.de(s.p)); print('at e: b=%.4f Y=%.4f N=%.4f w=%.4f f=%.4f'%(s.bn[i],rho[i]/s.bn[i],N[i],ww[i],f[i]))
    j=np.argmax(np.where(s.tin,S2,0)); print('max S=%.4f at'%np.sqrt(S2[j]),s.c[j]); print('coupled nodes (w>0):',(ww>0).sum(),' time',time.time()-t0)
