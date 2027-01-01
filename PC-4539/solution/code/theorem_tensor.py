"""Constants of the uniform freezing bound for the tensorial model (solution.md, Theorem 3), by direct quadrature of the four Young-Schur integrals
 with the true jump density p, over random and adversarial states (all scales, all angles of the spectator site b1=(1,0)).
 X=(sigma_j,tau) in R^3, kick X -> X + D v(theta), v=(-n, kappa), kappa=w.n(theta), w=G(b1) n(theta_b1);  V=max(|p|,|tau|), l(V)=min(V,1), [u]=min(u,1).
 H_near = l(V_y)^-eta [|X_y|]^-b l(V_x) [d]^e3,  H_far = l(V_y)^-eta,  eta=1/(q-1), b=1-eta+e3, d=dist(0, X+R v(theta)).
 The supremum of W1_near/l(V_x) is approached only for |X| -> 0, slowly like |X|^e3; there the integral is known in closed form (kernel density e^-1, w.n(theta)=0):
  sup W1_near = e^-1 B(1/2,e3/2) B((1-eta)/2,1/2)/pi   (second reviewer); the script uses the larger of this and the sampled maximum.
usage: theorem_tensor.py L q e3 Scap nsample seed"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
L=int(sys.argv[1]); q=float(sys.argv[2]); e3=float(sys.argv[3]); S=float(sys.argv[4]); ns=int(sys.argv[5]); rng=np.random.default_rng(int(sys.argv[6])); eta=1/(q-1); b=1-eta+e3
a_,b_,c_=tens.kernel(L,'cs1','comp5'); G1=np.array([[a_[1,0],b_[1,0]],[b_[1,0],c_[1,0]]]); nv=lambda t:np.stack([-np.sin(t),np.cos(t)])
print('L=%d on-site block [[%.4f,%.4f],[.,%.4f]]; G(1,0) singular values %s; max eigenvalue of -Ghat %.3f'%(L,a_[0,0],b_[0,0],c_[0,0],np.round(np.linalg.svd(G1)[1],4),max(np.linalg.eigvalsh(-np.moveaxis(np.array([[np.fft.fft2(a_).real,np.fft.fft2(b_).real],[np.fft.fft2(b_).real,np.fft.fft2(c_).real]]),(0,1),(2,3))).max(),0)))
l=lambda v:np.minimum(v,1.0)
xg=np.concatenate([[0],np.geomspace(1e-9,np.pi/2,400)]); xm=.5*(xg[1:]+xg[:-1]); dx=np.diff(xg)*4/(2*np.pi)
def J(a,c): return (l(np.maximum(a[...,None]*np.sin(xm),c[...,None]))**-eta*dx).sum(-1)             # angular average over theta'
lg=np.concatenate([[0],np.geomspace(1e-10,60,700)]); lm=.5*(lg[1:]+lg[:-1]); ld=np.diff(lg)
def pden(D,p): z=D*(1 if p>=0 else -1)+1-min(abs(p),S); return np.where(z>0,np.exp(-np.clip(z,0,700)),0)
def W1(sig,tau,th,w,far):
    n=nv(th); p=n@sig; k=w@n; v=np.array([-n[0],-n[1],k]); X=np.array([sig[0],sig[1],tau]); D0=-(X@v)/(v@v); d=np.linalg.norm(X+D0*v)
    cen=sorted([D0,-tau/k if abs(k)>1e-12 else D0,(min(abs(p),S)-1)*(1 if p>=0 else -1)]); tot=0                       # integrate dD piecewise between centres on log grids
    for i,c0 in enumerate(cen):
        for sg in (1,-1):
            nb=(cen[i+1] if i+1<3 else np.inf) if sg==1 else (cen[i-1] if i>0 else -np.inf); lim=abs(nb-c0)/2 if np.isfinite(nb) else np.inf
            r=lm; dr=ld; ok=r<=lim; D=c0+sg*r[ok]; Y=X[:,None]+D*v[:,None]; f=J(np.hypot(Y[0],Y[1]),np.abs(Y[2]))
            if not far: f=f*l(np.sqrt((Y**2).sum(0)))**-b
            tot+=(pden(D,p)*f*dr[ok]).sum()
    return tot*(1 if far else l(d)**e3)
def W2(sig,tau,w,far,nt=6000):
    X2=np.sqrt(sig@sig+tau*tau); g=np.concatenate([np.linspace(0,2*np.pi,nt+1)[:-1]+rng.random()*2*np.pi/nt]); wt=np.full(nt,1/nt)
    # refine around minima of |T| and delta
    n=nv(g); s=sig@n; k=w@n; T=tau+s*k; dl=np.sqrt(np.maximum(1-((-s+tau*k)**2)/((1+k*k)*X2*X2),0)); add=[]; aw=[]
    for F in (np.abs(T)/X2,dl):
        for i in np.where((F<np.roll(F,1))&(F<=np.roll(F,-1))&(F<.3))[0]: add.append((g[i],))
    if add:
        r=np.concatenate([[0],np.geomspace(1e-9,2*np.pi/nt*3,60)]); rm=.5*(r[1:]+r[:-1]); rd=np.diff(r)
        cs=np.array([x[0] for x in add]); keep=np.ones(nt,bool)
        for c0 in cs: keep&=np.abs((g-c0+np.pi)%(2*np.pi)-np.pi)>2*np.pi/nt*3
        tm=np.linspace(0,2*np.pi,nt,endpoint=False); g=np.concatenate([g[keep]]+[c0+sg*rm for c0 in cs for sg in (1,-1)]); wt=np.concatenate([np.full(keep.sum(),(2*np.pi-6*2*np.pi/nt*len(cs))/max(keep.sum(),1)/(2*np.pi))]+[rd/(2*np.pi)]*(2*len(cs)))
        n=nv(g); s=sig@n; k=w@n; T=tau+s*k; dl=np.sqrt(np.maximum(1-((-s+tau*k)**2)/((1+k*k)*X2*X2),1e-30))
    if far:                                                       # 2<|p(x)|<=S: z=1-sgn*s; |p(x)|>S: z=1-S+|D| with p(x)=s+D
        tot=0
        for sg in (1,-1):
            z=1-sg*s; tot=tot+np.where(z>0,np.exp(-np.clip(z,0,700)),0)*(S-2); z0=1-S+(S-sg*s); tot=tot+np.exp(-np.maximum(z0,0))     # second: |D|>=S-sg*s
        return (tot*wt).sum()
    ug=np.concatenate([[0],np.geomspace(1e-9,2,160)]); um=.5*(ug[1:]+ug[:-1]); ud=np.diff(ug); tot=0
    for sg in (1,-1): z=1-sg*s; pz=np.where(z>0,np.exp(-np.clip(z,0,700)),0); V=np.maximum(um[:,None],np.abs(T[None,:]-sg*um[:,None]*k[None,:])); tot=tot+pz*(l(V)**-(q-1)*ud[:,None]).sum(0)
    return (tot*l(X2*dl)**(-e3*(q-1))*wt).sum()*l(X2)**(b*(q-1))
m=np.zeros(4); 
for it in range(ns):
    w=G1@nv(rng.random()*2*np.pi); th=rng.random()*2*np.pi; sc=10**rng.uniform(-5,2.5); X=rng.normal(size=3); X/=np.linalg.norm(X); kind=it%5
    if kind==1: n=nv(th); X=np.array([-n[0],-n[1],w@n])*rng.choice([-1,1])                                   # line through the origin
    if kind==2: X=np.array([X[0],X[1],0]); X/=np.linalg.norm(X)
    if kind==3: X=np.array([0,0,1.0])
    if kind==4: s0=rng.normal(size=2); s0/=np.linalg.norm(s0); lam=.5*(s0@w+rng.choice([-1,1])*np.linalg.norm(w)); X=np.array([s0[0],s0[1],-lam]); X/=np.linalg.norm(X)   # double zero of T(theta)
    X=X*sc; p=nv(th)@X[:2]; far=abs(p)>2
    r=[0,0,W1(X[:2],X[2],th,w,far)]; m[1 if far else 0]=max(m[1 if far else 0],r[2]); m[2]=max(m[2],W2(X[:2],X[2],w,False)); m[3]=max(m[3],W2(X[:2],X[2],w,True))
from scipy.special import beta
ms=m[0]; m[0]=max(m[0],np.exp(-1)*beta(.5,e3/2)*beta((1-eta)/2,.5)/np.pi)
qp=q/(q-1); Cn=m[0]**(1/qp)*m[2]**(1/q); Cf=m[1]**(1/qp)*m[3]**(1/q)
print('L=%d q=%.2f e3=%.2f cap S=%g, %d states: sup W1/l(V_x): near %.2f far %.2f ; sup W2/l(V_y): near %.2f far %.1f ; C=%.1f+%.1f, ln(2C+1)=%.2f (sampled near maximum %.2f)'%(L,q,e3,S,ns,*m,Cn,Cf,np.log(2*(Cn+Cf)+1),ms))
