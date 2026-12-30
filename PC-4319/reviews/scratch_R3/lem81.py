# Lemma 8.1 for all 28 monomials, random direction p, random Psi (1-form singular at 0), numerically by quadrature
import numpy as np
rng=np.random.default_rng(1)
B=0.83
p=rng.normal(size=3); p/=np.linalg.norm(p)
x,w=np.polynomial.legendre.leggauss(24); ph=2*np.pi*(np.arange(48)+.5)/48
dirs=np.stack([(np.sqrt(1-x**2)[:,None]*np.cos(ph)).ravel(),(np.sqrt(1-x**2)[:,None]*np.sin(ph)).ravel(),(x[:,None]*np.ones(48)).ravel()])
W=(w[:,None]*np.ones(48)*2*np.pi/48).ravel()
xr,wr=np.polynomial.legendre.leggauss(60); R=1+(xr+1)/2; wR=wr/2
Y=(R[None,:,None]*dirs[:,None,:]).reshape(3,-1); vol=((wR*R**2)[:,None]*W[None]).ravel()
rho=np.repeat(R,dirs.shape[1])
# eta: polynomial C^4 cutoff on [1,2]
t=rho-1
c=np.poly1d([1]); base=(np.poly1d([1,0])**4)*(np.poly1d([-1,1])**4); In=base.integ(); I1=In(1)
e0=1-In(t)/I1; e1=-base(t)/I1; e2=-base.deriv()(t)/I1
n_=Y/rho; dl=np.eye(3)[:,:,None]
eg=e1*n_; eh=e2*n_[:,None]*n_[None]+e1/rho*(dl-n_[:,None]*n_[None])
def Dein(k0,kg,kh,t0,tg,th):
    """k_ij (3,3,n), grad kg[l,i,j], hess kh[l,m,i,j]; t: k_tautau"""
    trh=th/B**2+np.einsum('lmiin->lmn',kh)
    lap=np.einsum('llijn->ijn',kh)
    dd=np.einsum('lijln->ijn',kh) # d_l d_i k_jl
    Rij=.5*(-lap-trh+dd+np.swapaxes(dd,0,1))
    Rtt=-.5*np.einsum('lln->n',th)
    DR=-np.einsum('lln->n',trh)+np.einsum('ijijn->n',kh)
    return Rtt-.5*DR*B**2, Rij-.5*DR*dl
N=Y.shape[1]
# hat h = 2/|Y|(-B^2 dtau^2+|dY|^2) ; d_par
dpar=-2*(p@Y)/rho**3
hT=-B**2*dpar; hS=dpar*dl
# Psi: random 1-form  Psi_i = M_i / rho + (Q_ij Y_j)/rho^2 + c exp(-..)
Mv=rng.normal(size=3); Qm=rng.normal(size=(3,3))
def gradPsi():
    # d_l Psi_i
    a=-Mv[None,:,None]*Y[:,None]/rho**3
    b=Qm.T[:,:,None]/rho**2-2*Y[:,None]*np.einsum('ij,jn->in',Qm,Y)[None]/rho**4
    return a+b
gP=gradPsi(); LP=gP+np.swapaxes(gP,0,1)
err=0;errPsi=0
for comp in range(7):
    for mon in range(4):
        a0=np.ones(N) if mon==0 else Y[mon-1]
        ag=np.zeros((3,N)); 
        if mon>0: ag[mon-1]=1
        v=e0*a0; g=eg*a0+e0*ag; h=eh*a0+eg[:,None]*ag[None]+ag[:,None]*eg[None]
        t0=np.zeros(N);tg=np.zeros((3,N));th=np.zeros((3,3,N));k0=np.zeros((3,3,N));kg=np.zeros((3,3,3,N));kh=np.zeros((3,3,3,3,N))
        if comp==0: t0,tg,th=v,g,h
        else:
            i,j=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)][comp-1]
            for (u,q) in {(i,j),(j,i)}: k0[u,q]=v; kg[:,u,q]=g; kh[:,:,u,q]=h
        ET,ES=Dein(k0,kg,kh,t0,tg,th)
        lhs=-np.sum(vol*(ET*hT/B**4+(ES*hS).sum((0,1))))*B
        rhs=-8*np.pi/B*(p[mon-1] if (comp==0 and mon>0) else 0)
        err=max(err,abs(lhs-rhs)); errPsi=max(errPsi,abs(np.sum(vol*(ES*LP).sum((0,1)))*B))
print('Lemma 8.1: max |lhs-rhs| over 28 monomials = %.2e (scale 8pi/B=%.2f); orthogonality to Lie_Psi: %.2e'%(err,8*np.pi/B,errPsi))
