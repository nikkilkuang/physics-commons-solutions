# Search for a polycycle through three saddles of a quadratic field with residues l_i>0 that is NOT a straight triangle.
# lines normalised to l1=x, l2=y, l3=x+y ; unknown: shape of the triangle (3 parameters)
import numpy as np, sys, time
seed=int(sys.argv[1]); rng=np.random.default_rng(seed); t0=time.time()
def J(g): return np.array([g[1],-g[0]])
def Qbar(l):
    L=[np.array([1.,0.]),np.array([0.,1.]),np.array([1.,1.])]
    def f(X,Y):
        v=[X,Y,X+Y]; P=0;Q=0
        for i in range(3):
            j,k=[a for a in range(3) if a!=i]; w=l[i]*v[j]*v[k]; g=J(L[i]); P=P+w*g[0]; Q=Q+w*g[1]
        return P,Q
    return f
def setup(par,l):
    ph,u,v=par.T
    A=np.stack([np.zeros((len(ph),2)),np.stack([np.cos(ph),np.sin(ph)],1),np.stack([u,v],1)],1) # N,3,2
    q=Qbar(l)
    q2=np.stack(q(A[:,1,0],A[:,1,1]),1); q3=np.stack(q(A[:,2,0],A[:,2,1]),1)
    M=np.stack([A[:,1],A[:,2]],2)  # columns
    R=np.stack([-q2,-q3],2)
    Lin=R @ np.linalg.inv(M)
    return A,Lin,q
def F(z,Lin,q):  # z N,k,2
    P,Q=q(z[...,0],z[...,1]); lin=np.einsum('nij,nkj->nki',Lin,z)
    return lin+np.stack([P,Q],-1)
def jac(A,Lin,q):
    h=1e-6; out=np.zeros((A.shape[0],3,2,2))
    for d in range(2):
        e=np.zeros(2);e[d]=h
        out[...,d]=(F(A+e,Lin,q)-F(A-e,Lin,q))/(2*h)
    return out
def gaps(par,l,steps=420,ds=0.025):
    A,Lin,q=setup(par,l); N=len(par)
    Jm=jac(A,Lin,q); det=np.linalg.det(Jm); sad=(det<0).all(1)
    tr=Jm[...,0,0]+Jm[...,1,1]; disc=np.sqrt(np.maximum(tr**2-4*det,1e-300))
    lp=(tr+disc)/2; lm=(tr-disc)/2
    def ev(lam):
        a=np.stack([Jm[...,0,1],lam-Jm[...,0,0]],-1); b=np.stack([lam-Jm[...,1,1],Jm[...,1,0]],-1)
        w=np.where((np.linalg.norm(a,axis=-1)>np.linalg.norm(b,axis=-1))[...,None],a,b)
        return w/np.linalg.norm(w,axis=-1,keepdims=True)
    eu,es=ev(lp),ev(lm)
    g=np.full((N,3),np.nan)
    B=np.roll(A,-1,axis=1); dirv=B-A; mid=(A+B)/2
    nrm=dirv/np.linalg.norm(dirv,axis=-1,keepdims=True); tang=np.stack([-nrm[...,1],nrm[...,0]],-1)
    eu=eu*np.sign((eu*dirv).sum(-1,keepdims=True)); es2=np.roll(es,-1,axis=1); es2=-es2*np.sign((es2*dirv).sum(-1,keepdims=True))
    res=[]
    for start,e,sg in ((A,eu,1.),(B,es2,-1.)):
        z=start+1e-5*e; val=np.full((N,3),np.nan); s_old=((z-mid)*nrm).sum(-1)
        for k in range(steps):
            def G(w):
                f=F(w,Lin,q); return sg*f/np.maximum(np.linalg.norm(f,axis=-1,keepdims=True),1e-14)
            d=np.linalg.norm(z-start,axis=-1)
            h=np.minimum(ds,0.25*d+1e-7)[...,None]
            k1=G(z);k2=G(z+h/2*k1);k3=G(z+h/2*k2);k4=G(z+h*k3); zn=z+h/6*(k1+2*k2+2*k3+k4)
            s=((zn-mid)*nrm).sum(-1); c=np.isnan(val)&(s*s_old<=0)
            if c.any():
                i=np.where(c); z0=z[i];z1=zn[i];hh=h[i];d0=k1[i]*hh;
                d1=(G(zn)[i])*hh
                def H(th):
                    th=th[:,None]; return (2*th**3-3*th**2+1)*z0+(th**3-2*th**2+th)*d0+(-2*th**3+3*th**2)*z1+(th**3-th**2)*d1
                mi=mid[i];ni=nrm[i];ti=tang[i]; lo=np.zeros(len(z0));hi=np.ones(len(z0)); so=s_old[i]
                for _ in range(45):
                    m=(lo+hi)/2; sm=((H(m)-mi)*ni).sum(-1); neg=sm*so>0; lo=np.where(neg,m,lo); hi=np.where(neg,hi,m)
                val[i]=((H((lo+hi)/2)-mi)*ti).sum(-1)
            z=zn; s_old=s
            if not np.isnan(val).any(): break
        res.append(val)
    g=res[0]-res[1]
    g[~sad]=np.nan
    strt=np.abs((F(mid,Lin,q)*tang).sum(-1))/np.linalg.norm(F(mid,Lin,q),axis=-1)
    return g,strt
tot=0;straight=0;curved=0
while time.time()-t0<48:
    l=np.exp(rng.uniform(-1.2,1.2,3)); N=160
    par=np.stack([rng.uniform(0,2*np.pi,N),rng.normal(size=N)*0.9,rng.normal(size=N)*0.9],1)
    g,_=gaps(par,l); ok=~np.isnan(g).any(1); par=par[ok]; g=g[ok]
    for it in range(10):
        if len(par)==0 or time.time()-t0>50: break
        Jn=np.zeros((len(par),3,3)); h=1e-6; good=np.ones(len(par),bool)
        for d in range(3):
            p2=par.copy();p2[:,d]+=h; g2,_=gaps(p2,l); Jn[:,:,d]=(g2-g)/h
        good&=~np.isnan(Jn).any((1,2)); par,g,Jn=par[good],g[good],Jn[good]
        if len(par)==0: break
        step=np.array([np.linalg.lstsq(Jn[i],-g[i],rcond=1e-9)[0] for i in range(len(par))])
        nr=np.linalg.norm(step,axis=1,keepdims=True); step=step*np.minimum(1,0.3/np.maximum(nr,1e-12))
        par=par+step; g,strt=gaps(par,l); ok=~np.isnan(g).any(1); par,g,strt=par[ok],g[ok],strt[ok]
    if len(par):
        conv=np.abs(g).max(1)<1e-6
        tot+=conv.sum()
        s=strt[conv].max(1); straight+=(s<1e-3).sum(); curved+=(s>=1e-3).sum()
        for a,b,c in zip(par[conv],strt[conv],g[conv]):
            if b.max()>=1e-3: print('CURVED? l',np.round(l,3),'par',np.round(a,4),'straightness',np.round(b,5),'gap',c)
print('seed',seed,'converged',tot,'straight',straight,'curved',curved)
