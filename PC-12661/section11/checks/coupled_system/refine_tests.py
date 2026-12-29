import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
import geom as G, solve as S
def refine(p,t,us):
    ed=np.sort(np.stack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],axis=1).reshape(-1,2),axis=1); u,inv,cn=np.unique(ed,axis=0,return_inverse=True,return_counts=True); inv=inv.reshape(-1,3)
    m=(p[u[:,0]]+p[u[:,1]])/2; bd=cn==1; tol=1e-6
    for f,cen,rad in ((G.d1,np.array([0,G.Z1]),G.A1),(G.d2,np.array([0,G.Z2]),G.A2),(G.dc,G.CC,G.C0)):
        a=np.abs(f(p))<tol; k=bd&a[u[:,0]]&a[u[:,1]]; w=m[k]-cen; m[k]=cen+rad*w/np.hypot(w[:,0],w[:,1])[:,None]
    r=G.rr(p)
    for rad in (G.R,G.ROUT):
        a=np.abs(r-rad)<1e-6; k=a[u[:,0]]&a[u[:,1]]; m[k]*= (rad/G.rr(m[k]))[:,None]
    n=len(p); a,b,c=t.T; ab,bc,ca=(inv+n).T
    T=np.vstack([np.c_[a,ab,ca],np.c_[ab,b,bc],np.c_[ca,bc,c],np.c_[ab,bc,ca]])
    return np.vstack([p,m]),T,[np.r_[v,(v[u[:,0]]+v[u[:,1]])/2] for v in us]
def poincare(s,f=None):
    # smallest eigenvalue of  -Delta u = lam e^{2mu} u on O cap B_R, u=0 on Gamma, natural on sigma and r=R
    m=s.tin[:,None,None]; K=s.mat(np.einsum('eik,ejk,e->eij',s.B,s.B,s.a)*m); Mm=s.mat(np.einsum('qi,qj,eq->eij',s.ph,s.ph,s.e2q*s.a[:,None]/3)*m)
    us=np.zeros(s.n,bool); us[s.t[s.tin]]=True; fr=us&~s.gamma
    return sla.eigsh(K[fr][:,fr].tocsc(),k=1,M=Mm[fr][:,fr].tocsc(),sigma=0)[0][0]
def nodal_grad(s,u,side=None):
    """area averaged gradient at the nodes (elements inside r<R only)"""
    g=s.grad(u); w=np.zeros(s.n); gg=np.zeros((s.n,2)); ok=s.tin
    for i in range(3): np.add.at(w,s.t[ok,i],s.a[ok]); np.add.at(gg,s.t[ok,i],g[ok]*s.a[ok,None])
    return gg/np.maximum(w,1e-300)[:,None]
if __name__=='__main__':
    t0=time.time(); s=S.Dom(sys.argv[1]); T=float(sys.argv[2]); par=S.params(T=T); d=np.load(sys.argv[3]); f,rho=d['f'],d['rho']; nref=int(sys.argv[4])
    p,t=s.p,s.t
    for k in range(nref): p,t,(f,rho)=refine(p,t,[f,rho])
    if nref: np.savez(sys.argv[5]+'_mesh.npz',p=p,t=t); s=S.Dom(sys.argv[5]+'_mesh.npz')
    f[s.sig]=T; Ep=0.0; A=S.Amat(s,f,np.full(len(s.t),par.delta))[0]
    for it in range(int(sys.argv[6])):
        fn,rn,logN,ww,A,S2=S.step(s,par,f,rho,Ep,T,0.0); df=np.abs(fn-f).max(); dr=np.abs(rn-rho)[s.inn].max(); f+=0.6*(fn-f); rho+=0.6*(rn-rho); Ep=S.Eprime(s,par,rho,A)
        if df+dr<1e-8 or time.time()-t0>40: break
    N=np.exp(logN); i=np.argmin(G.de(s.p)); lam=poincare(s)
    Da=(s.bn[s.t].min(1)>=0.5*np.exp(-2*par.ja))&(G.rr(s.c)<=G.R/2)
    print('T=%g nodes=%d it=%d df=%.1e drho=%.1e | max S=%.4f max rho/R(B_R)=%.4f f in [%.2e,%.4f] N in [%.4f,%.4f] | e: Y=%.4f N=%.4f f=%.4f S(near e)=%.3f | E\'=%.2f | Poincare: lambda_1=%.5f, C_R=%.2f, R^2=%.1f | t=%.0f'%(T,s.n,it+1,df,dr,np.sqrt(S2[s.tin].max()),rho[s.inn].max()/G.R,f[s.inn].min(),f.max(),N.min(),N.max(),rho[i]/s.bn[i],N[i],f[i],np.sqrt(S2[(s.t==i).any(1)]).max(),Ep,lam,1/lam,G.R**2,time.time()-t0),flush=True)
    np.savez(sys.argv[5]+'_sol.npz',f=f,rho=rho,logN=logN,ww=ww)
