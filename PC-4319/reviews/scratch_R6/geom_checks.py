"""Reviewer R6: numerical sanity checks for A.2 (w Lipschitz, 2B(x)), A.3 (|x|>=3D/8 on supp chi_a) and A.4 (upper bound of the metric near p_a).
Metric (5.4), general positions; spatial part = Lam(x)^2 |dx|^2, so the g-Lipschitz constant of w is 1/Lam where |dw|=1."""
import numpy as np
rng=np.random.default_rng(3)
def chi(t):
    t=np.asarray(t,float); o=np.where(t<=1,1.,0.); i=(t>1)&(t<2); a=np.exp(-1/(2-t[i])); b=np.exp(-1/(t[i]-1)); o[i]=a/(a+b); return o
def conf(name):
    if name.startswith('poly'):
        n=int(name[4:]); a=2*np.pi*np.arange(n)/n; return np.c_[np.cos(a),np.sin(a),0*a]
    if name=='octa': return np.r_[np.eye(3),-np.eye(3)]
    if name=='cube': return np.array([[i,j,k] for i in(-1,1) for j in(-1,1) for k in(-1,1)])/np.sqrt(3)
def setup(P,m,s):
    d=np.linalg.norm(P[:,None]-P[None],axis=2); sig=np.sum(1/(2*d[0,1:])); D=(sig*m)**(1/3); R=s*D; c=sig/R; r1=np.sqrt(m)
    mu=m
    for _ in range(200): mu=m*(1-R*R/4)*(1-mu*c)**3/(1+mu*c)
    beta=min(d[d>0])/8
    Phi=1+R*R/4; A=1/((1-mu*c)**2*Phi); N0=(1-R*R/4)/Phi; B=N0*(1-mu*c)/(1+mu*c)
    return dict(P=P,m=m,s=s,D=D,R=R,c=c,r1=r1,mu=mu,beta=beta,A=A,B=B,q=R*P,sig=sig,mup=mu/(1-mu*c),mum=mu/(1+mu*c))
def gtilde(S,x):
    rho=np.linalg.norm(x[:,None]-S['q'][None],axis=2); H=np.sum(1/(2*rho),axis=1); c0=chi(2*np.linalg.norm(x,axis=1)); Phi=1+np.sum(x*x,axis=1)/4
    N0=(1-np.sum(x*x,axis=1)/4)/Phi; psi=1+S['mup']*c0*H; phi=1-S['mum']*c0*H
    so=psi**4/Phi**2; to=N0**2*(phi/psi)**2; ca=chi(rho/S['r1']); Ha=1/(2*rho)
    si=S['A']**2*(1+S['mu']*Ha)**4; ti=S['B']**2*((1-S['mu']*Ha)/(1+S['mu']*Ha))**2
    w=1-ca.sum(1)
    return (ca*si).sum(1)+w*so,(ca*ti).sum(1)+w*to,rho,psi
for name in ('poly3','poly4','poly7','octa','cube'):
    P=conf(name)
    d=np.linalg.norm(P[:,None]-P[None],axis=2); sig=np.sum(1/(2*d[0,1:])); beta=min(d[d>0])/8; mmax=min((beta/4)**6*sig**2,1/32.**2/4)
    for m in (0.9*mmax,1e-3*mmax):
        for s in (0.5,1.0,2.0):
            S=setup(P,m,s)
            ok=[S['mu']<=2*m,16*S['mu']<=S['r1'],4*S['r1']<=S['beta']*S['D']*1.0000001,S['R']+S['beta']*S['D']<=.25,beta<=.25]
            # sample points in all scales around holes and globally
            pts=[]
            for a in range(len(P)):
                u=rng.normal(size=(4000,3)); u/=np.linalg.norm(u,axis=1)[:,None]; rad=np.exp(rng.uniform(np.log(S['mu']/2),np.log(1.9),4000)); pts.append(S['q'][a]+rad[:,None]*u)
            x=np.concatenate(pts); x=x[np.linalg.norm(x,axis=1)<=2]; rho=np.linalg.norm(x[:,None]-S['q'][None],axis=2); x=x[rho.min(1)>=S['mu']/2]
            gs,gt,rho,psi=gtilde(S,x); lam=np.sqrt(gs); mr=rho.min(1); w=np.minimum(1,m+mr)
            lip=(1/lam)[w<1].max()
            on=(rho<2*S['r1']).any(1); lhs=np.linalg.norm(x[on],axis=1).min()
            near=(rho<0.2*S['D']); upper=gs[near.any(1)].max(); psimax=psi[(near&(rho>=S['r1'])).any(1)].max()
            print(f"{name} m={m:.1e} s={s}: conditions {all(ok)}  Lip(w) wrt g <= {lip:.4f}  -> w(x')/w(x) on 2B(x) >= {1-lip/8:.3f}, <= {1+lip/8:.3f};  min|x| on supp chi_a = {lhs/S['D']:.4f} D (claim >= 0.375 D; R-2r1 = {(S['R']-2*S['r1'])/S['D']:.4f} D);  sup g_ij coefficient near p_a = {upper:.3f} (<=16A^2={16*S['A']**2:.3f}), sup psi for rho>=r1: {psimax:.4f}")
