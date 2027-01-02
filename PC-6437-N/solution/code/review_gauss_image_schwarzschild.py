# Lemma 10 on Schwarzschild (isotropic, ghat = w^2 delta) for a non-umbilic graph Sigma: z = h+F(x,y) over a disc; S = graph with the same boundary.
# exact identity tested: LHS := oint d_n l - int_D K_gamma  ==  -(solid angle of N) + oint <a e1,e2>  (mod 2 pi) up to a common sign
import numpy as np
def run(m,h,a,R,bulge,eps,nphi=1440,nr=1000,seed=0):
    mu=m/2; rng=np.random.default_rng(seed); co=rng.normal(size=5)*eps
    def F(x,y): return co[0]*x*y+co[1]*(x**2-y**2)+co[2]*(x**2+y**2)+co[3]*x**3+co[4]*np.sin(2*y)
    def dF(x,y): return np.stack([co[0]*y+2*co[1]*x+2*co[2]*x+3*co[3]*x**2, co[0]*x-2*co[1]*y+2*co[2]*y+2*co[4]*np.cos(2*y)],-1)
    def d2F(x,y):
        return 2*co[1]+2*co[2]+6*co[3]*x, co[0]+0*x, -2*co[1]+2*co[2]-4*co[4]*np.sin(2*y)
    def gradf(X):
        r2=np.sum(X**2,-1); return (2*mu**2/r2**2/(1-mu**2/r2))[...,None]*X
    def gradl(X):
        r=np.sqrt(np.sum(X**2,-1)); d=mu/r**2/(1-mu/r)+mu/r**2/(1+mu/r); return (d/r)[...,None]*X
    ph=(np.arange(nphi))*2*np.pi/nphi; dph=2*np.pi/nphi
    x=a+R*np.cos(ph); y=R*np.sin(ph); X=np.stack([x,y,h+F(x,y)],-1)
    dx=-R*np.sin(ph); dy=R*np.cos(ph); g=dF(x,y); t=np.stack([dx,dy,g[:,0]*dx+g[:,1]*dy],-1); sp=np.linalg.norm(t,axis=1); th=t/sp[:,None]
    W=np.sqrt(1+np.sum(g**2,-1)); nu=np.stack([-g[:,0],-g[:,1],1+0*W],-1)/W[:,None]
    n=np.cross(th,nu)                      # conormal; check it is outward
    assert np.all(n[:,0]*np.cos(ph)+n[:,1]*np.sin(ph)>0)
    rho=(np.arange(nr)+.5)/nr*R; dr=R/nr; P,RR=np.meshgrid(ph,rho,indexing='ij')
    xx=a+RR*np.cos(P); yy=RR*np.sin(P); fxx,fxy,fyy=d2F(xx,yy); G2=dF(xx,yy); WW=1+np.sum(G2**2,-1)
    Ke=np.sum((fxx*fyy-fxy**2)/WW**1.5*RR)*dr*dph
    lhs=np.sum(np.sum(gradf(X)*n,-1)*sp)*dph-Ke
    # |Ahat(t,.)| dl_hat = | A_e(t,.) + d_nu log w t | dl_e
    fx,fy,fz=d2F(x,y); 
    Att=(-(fx*dx**2+2*fy*dx*dy+fz*dy**2)/W)/sp**2*1.0
    # A(X,Y)=<D_X nu,Y>: compute D_t nu numerically
    nup=(np.roll(nu,-1,0)-np.roll(nu,1,0))/(2*dph)/sp[:,None]
    A=nup+np.sum(gradf(X)*nu,-1)[:,None]*th
    lA=np.sum(np.linalg.norm(A,axis=1)*sp)*dph
    Y=np.stack([xx,yy,h+F(xx,yy)+bulge*(1-RR**2/R**2)],-1)
    sz=G2+(-2*bulge/R**2)*np.stack([RR*np.cos(P),RR*np.sin(P)],-1)
    area=RR*np.sqrt(1+np.sum(sz**2,-1))*dr*dph
    en=np.sum(np.sum(gradl(Y)**2,-1)*area)
    T=np.stack([np.cos(P),np.sin(P),sz[...,0]*np.cos(P)+sz[...,1]*np.sin(P)],-1)*dr
    G=gradf(Y); E=np.tile(np.eye(3),(nphi,1,1)); I=np.eye(3)[None]
    for k in range(nr):
        om=T[:,k,:,None]*G[:,k,None,:]-G[:,k,:,None]*T[:,k,None,:]
        E=np.linalg.solve(I+om/2,(I-om/2)@E)
    N=np.einsum('kij,ki->kj',E,nu); N1=np.roll(N,-1,0); lenN=np.sum(np.linalg.norm(N1-N,axis=1))
    N0=N.mean(0); N0/=np.linalg.norm(N0)
    sol=2*np.sum(np.arctan2(np.einsum('i,ki->k',N0,np.cross(N,N1)),1+N@N0+N1@N0+np.sum(N*N1,1)))
    dX=np.roll(X,-1,0)-X; Xm=(np.roll(X,-1,0)+X)/2; gm=gradf(Xm)
    om=dX[:,:,None]*gm[:,None,:]-gm[:,:,None]*dX[:,None,:]
    Ep=np.roll(E,-1,0); Em=(Ep+E)/2
    af=np.einsum('kji,kjl->kil',Em,Ep-E+om@Em); af=(af-np.swapaxes(af,1,2))/2
    anorm=np.sum(np.sqrt(np.sum(af**2,(1,2))/2))
    Nm=(N+N1); Nm/=np.linalg.norm(Nm,axis=1)[:,None]
    ax=np.stack([af[:,2,1],af[:,0,2],af[:,1,0]],-1); beta=np.sum(ax*Nm)
    return lhs,lA,en,lenN,sol,anorm,beta
print(' m    h    a    R   bul  eps | LHS       int|Ahat|  energy   len(N)   solid    oint|a|   beta   | LHS+sol-beta (mod 2pi) | dist<=len^2/2+|a| ? len<=int|Ahat|+|a| ? |a|<=energy?')
tp=2*np.pi
md=lambda v: v-tp*np.round(v/tp)
for p in [(1,.9,.3,.5,.4,.3,1),(1,1.2,.2,.8,.6,.4,2),(1,1.0,-.4,.6,.8,.5,3),(.5,1.5,1.,1.,.7,.2,4),(1,.8,.2,.4,.2,.1,5),(1,1.,0.,.9,1.2,.25,6)]:
    lhs,lA,en,ln,so,an,be=run(*p[:6],seed=p[6])
    print(('%4.2f '*6)%p[:6]+'| '+' '.join('%8.5f'%v for v in (lhs,lA,en,ln,so,an,be))+' | %9.2e | '%(md(lhs+so-be),),abs(md(lhs))<=ln**2/2+an,ln<=lA+an+1e-6,an<=en)
