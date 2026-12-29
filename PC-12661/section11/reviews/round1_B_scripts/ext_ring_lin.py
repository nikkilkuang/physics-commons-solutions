# Independent check of Step 2 of Prop. B.6 on the ring 1<|Z|, Z=exp(s+i phi), half ring phi in [-pi/2,pi/2].
# q = exp(2 lam)|dZ|^2, qbar = q + tau^2 df_m^2.  u=log|Upsilon| and v=arg Upsilon are solved SEPARATELY
# (u: u=0 at s=0, unit flux at the far end, natural at the axis;  v: v=+-pi/2 on the axis, natural at s=0).
# energy(u-problem) and energy(v-problem) give two sided bounds for the modulus.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
def smoothstep(x):
    x=np.clip(x,0,1)
    with np.errstate(divide='ignore',over='ignore'):
        a=np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0); b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-300)),0)
    return a/(a+b)
def dsmooth(x,h=1e-5):
    return (smoothstep(x+h)-smoothstep(x-h))/(2*h)
def solve(m,R0,R,tau,lamfun,nper=24,ns=(6,90,70),verbose=False):
    # radial grid: [0,log R0],[log R0,log R],[log R, log(60R)]
    a,b,c=0.0,np.log(R0),np.log(R)
    g1=np.linspace(a,b,ns[0]+1)
    t=np.linspace(0,1,ns[1]+1); t=0.5*(1-np.cos(np.pi*t))        # clustered at both ends
    g2=b+(c-b)*t; g2=np.concatenate([g2,[np.log(R0+0.125*(R-R0))]])
    # outside: fine near R at scale 1/m, then growing
    g3=[c]; h=0.15/m
    while g3[-1]<c+np.log(60.): g3.append(g3[-1]+h); h=min(h*1.18,0.08)
    s=np.unique(np.concatenate([g1,g2,np.array(g3)]))
    # angular grid: period pi/m in theta=pi/2-phi; cluster nodes at zeros of sin 2 m theta
    x=np.linspace(-1,1,nper//2+1); gam=3.0
    cl=0.5*(1+np.tanh(gam*x)/np.tanh(gam))   # clusters at both ends of a half period
    half=np.pi/(2*m)
    phi=np.concatenate([half*(j+cl[:-1]) for j in range(2*m)]+[np.array([np.pi])])-np.pi/2
    Ns,Np=len(s),len(phi)
    gp=np.array([-np.sqrt(3/5),0,np.sqrt(3/5)]); gw=np.array([5/9,8/9,5/9])
    hs=np.diff(s); hp=np.diff(phi)
    I,J=np.meshgrid(np.arange(Ns-1),np.arange(Np-1),indexing='ij')
    Ke=np.zeros((4,4)+I.shape)
    LB=0.0
    for a1,w1 in zip(gp,gw):
        S=s[I]+hs[I]*(1+a1)/2; r=np.exp(S)
        inside=(r<R)
        X=(r-R0)/(R-R0)
        # xi: 1 on r<=R0, decreasing to 0 at R ;  eta0: 0 for r<=R0 then 1
        xi=np.clip(1-X,0,1); dxi=np.where((X>0)&(X<1),-1.0,0.0)/(R-R0)
        # make xi vanish linearly-ish at R: mix to get xi>0 on [0,R)
        eta=np.clip(8*X,0,1); deta=np.where((X>0)&(X<0.125),8.0,0.0)/(R-R0)
        for a2,w2 in zip(gp,gw):
            P=phi[J]+hp[J]*(1+a2)/2; th=np.pi/2-P
            cs=np.cos(2*m*th); sn=np.sin(2*m*th)
            br=1-0.5*eta*(1-cs)
            fs=np.where(inside,tau*r*(dxi*br-0.5*xi*deta*(1-cs)),0.0)
            fp=np.where(inside,tau*xi*eta*m*sn,0.0)   # d/dphi = - d/dtheta ; f_theta=-xi*eta*m*sin(2m th)
            lam=lamfun(r,th); e=np.exp(-2*lam)/r**2
            CS=np.sqrt(1+e*(fs**2+fp**2))
            Ass=(1+e*fp**2)/CS; App=(1+e*fs**2)/CS; Asp=-e*fs*fp/CS
            wt=w1*w2*hs[I]*hp[J]/4
            LB+=np.sum(wt*np.where(r<R*(1+1/m),(1+e*fs**2)/CS,0))
            N=[(1-a1)*(1-a2)/4,(1+a1)*(1-a2)/4,(1-a1)*(1+a2)/4,(1+a1)*(1+a2)/4]
            dN=[(-(1-a2)/2/hs[I],-(1-a1)/2/hp[J]),((1-a2)/2/hs[I],-(1+a1)/2/hp[J]),
                (-(1+a2)/2/hs[I],(1-a1)/2/hp[J]),((1+a2)/2/hs[I],(1+a1)/2/hp[J])]
            for i in range(4):
                for j in range(i,4):
                    val=wt*(Ass*dN[i][0]*dN[j][0]+App*dN[i][1]*dN[j][1]+Asp*(dN[i][0]*dN[j][1]+dN[i][1]*dN[j][0]))
                    Ke[i,j]+=val
                    if i!=j: Ke[j,i]+=val
    idx=lambda i,j:i*Np+j
    nod=[idx(I,J),idx(I+1,J),idx(I,J+1),idx(I+1,J+1)]
    rows=np.concatenate([nod[i].ravel() for i in range(4) for j in range(4)])
    cols=np.concatenate([nod[j].ravel() for i in range(4) for j in range(4)])
    vals=np.concatenate([Ke[i,j].ravel() for i in range(4) for j in range(4)])
    K=sp.csr_matrix((vals,(rows,cols)),shape=(Ns*Np,Ns*Np))
    # u
    n=Ns*Np; rhs=np.zeros(n)
    lp=np.zeros(Np); lp[:-1]+=hp/2; lp[1:]+=hp/2
    rhs[idx(Ns-1,0):]=lp
    free=np.arange(Np,n)
    u=np.zeros(n); u[free]=sla.spsolve(K[free][:,free].tocsc(),rhs[free])
    # v
    v=np.tile(phi,Ns).astype(float)
    fr=np.array([idx(i,j) for i in range(Ns-1) for j in range(1,Np-1)]) if n<20000 else (np.arange(n).reshape(Ns,Np)[:-1,1:-1]).ravel()
    dd=np.setdiff1d(np.arange(n),fr,assume_unique=False)
    v[fr]=sla.spsolve(K[fr][:,fr].tocsc(),-K[fr][:,dd]@v[dd])
    U=u.reshape(Ns,Np); V=v.reshape(Ns,Np)
    return dict(s=s,phi=phi,U=U,V=V,n=n,LB=LB/np.pi,K=K)
if __name__=="__main__":
    R0=1.1; R=5.0; tau=4.0
    cases={'flat':lambda r,th:0*r*th,
           'nonradial':lambda r,th:(0.6*np.cos(th)+0.5*np.sin(th)**2*np.cos(3*th))/r+0.3*np.cos(2*th)/r**2}
    for name,lam in cases.items():
        print('case',name,' limit: log R0 = %.5f'%np.log(R0),' c -> R/R0 = %.4f'%(R/R0),flush=True)
        for m in [10,20,40,80,160,240]:
            t0=time.time(); d=solve(m,R0,R,tau,lam)
            iR=np.argmin(abs(d['s']-np.log(R))); i1=0; i0=np.argmin(abs(d['s']-np.log(R0)))
            uR=d['U'][iR]; vR=d['V'][iR]
            # c' from far field: u = s - log c' + O(1/r)
            c=np.exp(np.mean(np.log(60*R)-d['U'][-1]))
            print('  m=%4d unknowns %7d  max|Ups| on r=R %.4f  min %.4f  max|arg-phi| on r=R %.4f, on r=1 %.4f, on r=R0 %.4f; c=%.4f   ring bound (B3.2) exp(LB)=%.4f  (%.0fs)'%(m,d['n'],np.exp(uR.max()),np.exp(uR.min()),abs(vR-d['phi']).max(),abs(d['V'][0]-d['phi']).max(),abs(d['V'][i0]-d['phi']).max(),c,np.exp(d['LB']),time.time()-t0),flush=True)
