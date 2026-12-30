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
