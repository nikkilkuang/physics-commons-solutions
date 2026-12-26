"""Section 7: nothing of the constraint on the axis values is lost when the slit closes.
(a) Lemma 7.1 on random arcs (every fourth one with e^u chi_s proportional to e^{-u}: equality in Cauchy-Schwarz).
(b) F(R) = minimum of I(Psi), (1.6), over all maps on R^3 minus the disc D_R = {z=0, rho<=R} that have the axis values
    (1.4) on the axis outside the disc and are completely free on the disc (they may jump across it).
    The limit in Section 7 needs liminf F(R) >= m0 for R -> 0.  F(R) <= I(Psi_0) = m0 is clear (Psi_0 is admissible).
    Computed: F(R) increases to m0 for R -> 0, and (m0-F(R))/R -> pi/4 for all J,Q.
    Why pi/4: for r -> 0 the map U_0-log(rho),v_0,chi_0,psi_0 is a unit speed geodesic gamma(s) of the target, s=artanh(cos(theta)).
    gamma(artanh X), with the spheroidal X defined below, is harmonic too and free on the disc.  With w = |artanh X|-|s|
    = log(1+R^2/z^2)/2 on the axis, Green's formula and |U-log(rho)-|s|| -> const at the axis, the energies differ by
    (1/8 pi)(2 pi - 2*2 pi) * (integral of w dz over the axis) = -(1/4) * pi R.   (Verified below for the integral and by F(R).)
Method for (b): oblate spheroidal coordinates rho = R cosh(mu) sin(theta), z = R sinh(mu) cos(theta), X = cos(theta).  The
minimizer is unique, so U,psi are even and v,chi odd in z; hence 0<=X<=1 with v=chi=0 on X=0, and the natural boundary
condition on mu=0 (the disc).  chi=-Q X+X(1-X)Y, psi=(1-X)P, v=-2J+2J(1-X)^2+Q X(1-X)P+X(1-X)^2 W, U=-log(1+m0/(R cosh mu))+u:
every discrete map is admissible, so (up to quadrature errors) the discrete minimum is an upper bound of F(R).
Spectral elements (degree p), Newton's method with the exact Hessian.
usage: python3 check_slit_limit.py [p]        (default p=6)"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, sys
from multiprocessing import Pool
from numpy.polynomial import legendre as L

def lemma71(seed=1,n=4000):
    """largest quotient left-hand side/right-hand side of the four inequalities of Lemma 7.1 (must be <=1)"""
    rng=np.random.default_rng(seed); s=np.linspace(0,30,6001); h=s[1]-s[0]; worst=np.zeros(4)
    ci=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)])*h            # integral from 0
    tail=lambda f:ci(f)[-1]-ci(f)                                              # integral from s to infinity
    for k in range(n):
        E=10**rng.uniform(-2,1.3); part=rng.dirichlet(np.ones(4)*rng.choice([.3,1,3]))
        def shape():
            a=rng.uniform(0,6); w=10**rng.uniform(-.7,1); return np.exp(-np.abs(s-a)/w)*(1+rng.uniform(-1,1)*np.cos(rng.uniform(0,3)*s))
        def norm(f,e): return f*np.sqrt(e/tail(f*f)[0])
        Us=norm(shape(),E*part[0])*rng.choice([-1,1]); u=rng.uniform(-2,2)+ci(Us)+np.log(np.cosh(s))
        c=norm(shape(),E*part[1])*rng.choice([-1,1]); p=norm(shape(),E*part[2])*rng.choice([-1,1]); o=norm(shape(),E*part[3])*rng.choice([-1,1])
        if k%4==0:                                                             # nearly extremal: e^u chi_s proportional to e^{-u}
            c=norm(np.exp(-(u-u[0])),E*part[1])
        chs=np.exp(-u)*c; pss=np.exp(-u)*p; oms=np.exp(-2*u)*o
        chp=-tail(chs); psp=-tail(pss); vp=-tail(oms-chp*pss+psp*chs)          # chi-chi_+, psi-psi_+, v^+
        Es=tail(Us**2+c**2+p**2+o**2); E=Es[0]; m=(s<20)&(Es>1e-9*E)
        r=[np.exp(u)*np.abs(chp)/(2*np.exp(E/2)*np.sqrt(Es+1e-300)), np.exp(u)*np.abs(psp)/(2*np.exp(E/2)*np.sqrt(Es+1e-300)),
           np.exp(2*u)*np.abs(vp)/(12*np.exp(2*E)*(np.sqrt(Es)+Es+1e-300)), np.exp(-u)/(2*np.exp(-u[0]-s+np.sqrt(E*s)))]
        worst=np.maximum(worst,[x[m].max() for x in r])
    return worst

def gll(p):
    c=np.zeros(p+1); c[p]=1; x=np.concatenate([[-1],np.sort(L.legroots(L.legder(c)).real),[1]]); return x
def lag(x,t):
    """values and derivatives at t of the Lagrange basis with the nodes x"""
    V=L.legvander(x,len(x)-1); A=np.linalg.inv(V); T=L.legvander(t,len(x)-1)
    dT=np.stack([L.legval(t,L.legder(np.eye(len(x))[k])) if k else 0*t for k in range(len(x))],1); return T @ A,dT @ A

def solve(J,Q,R,p=6,h=.7,verbose=False):
    """returns F(R), m0, number of Newton steps, norm of the last step"""
    m0=np.sqrt((Q*Q+np.sqrt(Q**4+4*J*J))/2); mumax=np.log(2e9*m0/R); nm=int(np.ceil(mumax/h)); mg=np.linspace(0,mumax,nm+1); xg=np.array([0,.5,1.]); nx=2
    xn=gll(p); g,w=L.leggauss(p+3); N1,D1=lag(xn,g); nb=(p+1)**2; nq=len(g)**2
    NN=np.einsum('ai,bj->abij',N1,N1).reshape(nq,nb); NM=np.einsum('ai,bj->abij',D1,N1).reshape(nq,nb); NX=np.einsum('ai,bj->abij',N1,D1).reshape(nq,nb)
    nM=nm*p+1; nXn=nx*p+1; n=nM*nXn; els=[]
    for i in range(nm):
        for j in range(nx):
            hm=(mg[i+1]-mg[i])/2; hx=(xg[j+1]-xg[j])/2
            mu=np.repeat(mg[i]+hm*(1+g),len(g)); X=np.tile(xg[j]+hx*(1+g),len(g)); omX=np.tile((1-xg[j])-hx*(1+g),len(g)); wq=np.outer(w,w).ravel()*hm*hx
            N=NN; M=NM/hm; Z=NX/hx; O=np.zeros((nq,nb)); c=lambda a:a[:,None]
            q=X*omX; d=X*omX**2
            B=np.stack([np.hstack([N,O,O,O]),np.hstack([M,O,O,O]),np.hstack([Z,O,O,O]),
                np.hstack([O,c(q)*N,O,O]),np.hstack([O,c(q)*M,O,O]),np.hstack([O,c(1-2*X)*N+c(q)*Z,O,O]),
                np.hstack([O,O,c(omX)*N,O]),np.hstack([O,O,c(omX)*M,O]),np.hstack([O,O,-N+c(omX)*Z,O]),
                np.hstack([O,O,Q*c(q)*M,c(d)*M]),np.hstack([O,O,Q*(c(1-2*X)*N+c(q)*Z),c(omX*(1-3*X))*N+c(d)*Z])],1)
            ch=np.cosh(mu); a=m0/(R*ch); q0=np.zeros((nq,11)); q0[:,0]=-np.log1p(a); q0[:,1]=a*np.tanh(mu)/(1+a); q0[:,3]=-Q*X; q0[:,5]=-Q; q0[:,10]=-4*J*omX
            sX=omX*(1+X); rho2=(R*ch)**2*sX; nod=((i*p+np.arange(p+1))[:,None]*nXn+(j*p+np.arange(p+1))[None,:]).ravel()
            dof=np.concatenate([nod+k*n for k in range(4)]); els.append((B,q0,sX,rho2,wq*R*ch/2,dof))
    fixed=np.zeros(4*n,bool); fixed[(nM-1)*nXn:nM*nXn]=True; free=np.flatnonzero(~fixed)
    def energy(z,der=True,gn=False):
        E=0.; G=np.zeros(4*n); rows=[];cols=[];vals=[]
        for B,q0,sX,rho2,wq,dof in els:
            q=q0+np.einsum('aki,i->ak',B,z[dof]); U,Um,Ux,c,cm,cx,s,sm,sx,vm,vx=q.T
            a=np.exp(4*U)/rho2**2; b=np.exp(2*U)/rho2; om=vm+c*sm-s*cm; ox=vx+c*sx-s*cx
            e=Um**2+sX*Ux**2+a*(om**2+sX*ox**2)+b*(cm**2+sm**2+sX*(cx**2+sx**2)); E+=wq @ e
            if not der: continue
            g1=np.zeros_like(q); H=np.zeros((len(q),11,11)); g1[:,1]=2*Um; g1[:,2]=2*sX*Ux; H[:,1,1]=2; H[:,2,2]=2*sX
            for (o,wt,ic,ip,iv,cd,sd) in ((om,a,4,7,9,cm,sm),(ox,a*sX,5,8,10,cx,sx)):
                do=np.zeros_like(q); do[:,3]=sd; do[:,6]=-cd; do[:,ic]=-s; do[:,ip]=c; do[:,iv]=1
                g1[:,0]+=4*wt*o*o; g1+=(2*wt*o)[:,None]*do
                H+=(2*wt)[:,None,None]*do[:,:,None]*do[:,None,:]; t=(8 if not gn else 4)*wt*o; H[:,0,:]+=t[:,None]*do; H[:,:,0]+=t[:,None]*do; H[:,0,0]+=(16 if not gn else 8)*wt*o*o
                if not gn: H[:,3,ip]+=2*wt*o; H[:,ip,3]+=2*wt*o; H[:,6,ic]-=2*wt*o; H[:,ic,6]-=2*wt*o
            for (f,wt,k) in ((cm,b,4),(sm,b,7),(cx,b*sX,5),(sx,b*sX,8)):
                g1[:,0]+=2*wt*f*f; g1[:,k]+=2*wt*f; H[:,0,0]+=(4 if not gn else 2)*wt*f*f; t=(4 if not gn else 2)*wt*f; H[:,0,k]+=t; H[:,k,0]+=t; H[:,k,k]+=2*wt
            np.add.at(G,dof,np.einsum('aki,ak->i',B,g1*wq[:,None])); HB=np.einsum('akl,ali->aki',H*wq[:,None,None],B,optimize=True); nl=len(dof)
            Hl=B.reshape(-1,nl).T @ HB.reshape(-1,nl); rows.append(np.repeat(dof,nl)); cols.append(np.tile(dof,nl)); vals.append(Hl.ravel())
        if not der: return E
        return E,G,sp.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(4*n,4*n))
    z=np.zeros(4*n); steps=0; last=1.
    for it in range(60):
        done=False
        for gn in ((True,False) if last>.05 and it<8 else (False,True)):
            E,G,H=energy(z,gn=gn); Hf=H[free][:,free]; dg=np.abs(Hf.diagonal()); sc=1/np.sqrt(dg+1e-300); S=sp.diags(sc)
            st=-sc*spl.splu((S @ Hf @ S+1e-13*sp.identity(len(free))).tocsc()).solve(sc*G[free]); dec=-(G[free] @ st)
            if not (dec>0 and np.isfinite(dec)): continue
            t=1.
            while t>1e-4:
                z2=z.copy(); z2[free]+=t*st; E2=energy(z2,False)
                if np.isfinite(E2) and E2<=E-1e-4*t*dec+1e-13*E: done=True; break
                t/=2
            if done: break
        if not done: break
        z=z2; steps+=1; last=np.sqrt(dec/E)
        if verbose: print(it,gn,E2,t,last,flush=True)
        if last<1e-7: break
    return E2,m0,steps,last

def job(a): return solve(*a)
if __name__=="__main__":
    p=int(sys.argv[1]) if len(sys.argv)>1 else 6; ok=True
    w=lemma71(); print("(a) Lemma 7.1, 4000 random arcs: largest quotients left/right side:",*["%.3f"%x for x in w]); ok&=bool(np.all(w<=1))
    cases=[(1.,0.),(.6,.8),(.2,1.),(0.,1.)]; Rs=[1.,.3,.1,.03,.01,.001,.0001]
    jobs=[(J,Q,R*np.sqrt((Q*Q+np.sqrt(Q**4+4*J*J))/2),p) for J,Q in cases for R in Rs]
    with Pool(4) as P: res=P.map(job,jobs,chunksize=1)
    from scipy.integrate import quad
    I=2*(quad(lambda z:.5*np.log1p(1/z**2),0,1)[0]+quad(lambda t:.5*np.log1p(t*t)/t**2,0,1)[0]); ok&=abs(I-np.pi)<1e-8
    print("(b) minimal energy F(R) of maps that are free on a disc of radius R;  pi/4=%.5f, (1/4)*integral of w: %.5f R"%(np.pi/4,I/4))
    for k,(J,Q) in enumerate(cases):
        print("J=%.1f Q=%.1f"%(J,Q)); prev=0; ratios=[]
        for R,(F,m0,st,last) in zip(Rs,res[k*len(Rs):(k+1)*len(Rs)]):
            q=(1-F/m0)/R; ratios.append(q); print("   R/m0=%7.4f  F/m0=%.8f  (m0-F)/R=%.5f   Newton steps %d, last step %.0e"%(R,F/m0,q,st,last))
            ok&=(prev<F<=m0*(1+1e-7)) and last<1e-5; prev=F
        ok&=abs(ratios[-1]-np.pi/4)<1e-3 and all(q<np.pi/4*(1+1e-3) for q in ratios)
    print("ALL PASSED" if ok else "FAILED")
