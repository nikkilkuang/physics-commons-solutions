"""Full nonlinear solution of the 5D Einstein-Maxwell equations for independent J1,J2 (cohomogeneity two), without any perturbation theory.
 Method: Einstein-DeTurck equations  R_ab - nabla_(a xi_b) = 2(F_ac F_b^c - g_ab F^2/6),  nabla^a F_ab = 0,  xi^a = g^bc(Gamma^a_bc - Gammabar^a_bc), reference metric = RNT with the same
 temperature and potential.  Coordinates y = 1-1/x in (0,1), z = sin^2(theta) in (0,1), units x_+ = 1 of the reference metric.  Spectral collocation on Gauss-Chebyshev points,
 Newton iteration with the Jacobian from complex-step differentiation.  All curvature terms are computed from the 5x5 metric (no reduced equations).
 Fixed data: x_-/x_+ of the reference metric (temperature T=(1-x_-)/2pi, potential sqrt3 sqrt(x_-)/2) and the horizon angular velocities O1,O2.
 A solution of the original equations is obtained iff xi=0; max |xi^a xi_a| is reported.
 "Hatted" charges: mh = 8GM/(3pi), Jh_i = 4GJ_i/pi, qh = q, Ah = area/(2 pi^2); Smarr: mh = (1-x_-)Ah + O1 J1h + O2 J2h + 2 sqrt(x_-) qh (not imposed, reported as a check)."""
import numpy as np, sys, time
# ---------------- jets: arrays (6,P): f,f_y,f_z,f_yy,f_yz,f_zz
def mul(a,b): return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])
def fun(a,g0,g1,g2): return np.array([g0,g1*a[1],g1*a[2],g2*a[1]*a[1]+g1*a[3],g2*a[1]*a[2]+g1*a[4],g2*a[2]*a[2]+g1*a[5]])
def inv(a): i=1/a[0]; return fun(a,i,-i*i,2*i**3)
def M(*a):
    r=a[0]
    for b in a[1:]: r=mul(r,b)
    return r
class Prob:
    def __init__(s,xm,O1,O2,Ny,Nz):
        s.xm,s.q,s.O=xm,np.sqrt(xm),(O1,O2); s.Ny,s.Nz=Ny,Nz
        def cheb(N):                                       # Gauss points on (0,1), differentiation matrix, interpolation helper
            k=np.arange(N); t=np.cos(np.pi*(k+.5)/N); x=(1+t)/2; w=(-1.)**k*np.sin(np.pi*(k+.5)/N); D=np.zeros((N,N))
            for i in range(N):
                for j in range(N):
                    if i!=j: D[i,j]=w[j]/w[i]/(x[i]-x[j])
                D[i,i]=-D[i].sum()
            return x,w,D
        s.y,s.wy,Dy=cheb(Ny); s.z,s.wz,Dz=cheb(Nz); Iy,Iz=np.eye(Ny),np.eye(Nz); s.P=Ny*Nz
        s.D=[np.eye(s.P),np.kron(Dy,Iz),np.kron(Iy,Dz),np.kron(Dy@Dy,Iz),np.kron(Dy,Dz),np.kron(Iy,Dz@Dz)]
        Y,Z=[a.ravel() for a in np.meshgrid(s.y,s.z,indexing='ij')]; o,e=np.zeros(s.P),np.ones(s.P); s.Y,s.Z=Y,Z
        s.jy=np.array([Y,e,o,o,o,o]); s.jz=np.array([Z,o,e,o,o,o]); s.one=np.array([e,o,o,o,o,o]); s.ref=s.geom(s.metric(np.zeros((12,6,s.P)))[0])
    def metric(s,U):
        k=U.shape[2]//s.P; y,z,one=[np.tile(a,(1,k)) for a in (s.jy,s.jz,s.one)]; m=one-y; x=inv(m); omz=one-z; q=s.q; f=mul(y,one-s.xm*m); O1,O2=s.O
        Q2=one+mul(m,U[0]); Q1=Q2+M(y,m,U[1]); Q3=one+mul(m,U[2]); Q4=Q3+M(z,m,U[3]); Q5=Q3+M(omz,m,U[4]); Q6=mul(m,U[5]); Q7=mul(m,U[6])
        W1=M(m,m,O1*one+mul(y,U[7])); W2=M(m,m,O2*one+mul(y,U[8])); a1=mul(m,U[9]); a2=mul(m,U[10])
        at=q/2*y-mul(m,O1*mul(z,a1)+O2*mul(omz,a2))+M(y,m,U[11])
        n=U.shape[2]; Z0=np.zeros((6,n),dtype=U.dtype); g=[[Z0]*5 for _ in range(5)]
        g11=M(x,z,Q4); g22=M(x,omz,Q5); g12=M(x,z,omz,Q7); l1=-mul(g11,W1)-mul(g12,W2); l2=-mul(g12,W1)-mul(g22,W2)
        g[0][0]=-mul(f,Q1)-mul(l1,W1)-mul(l2,W2); g[1][1]=M(x,x,x,inv(4*f),Q2); g[2][2]=M(x,Q3,inv(4*mul(z,omz))); g[1][2]=g[2][1]=.25*M(x,x,Q6)
        g[3][3]=g11; g[4][4]=g22; g[3][4]=g[4][3]=g12; g[0][3]=g[3][0]=l1; g[0][4]=g[4][0]=l2
        r=np.sqrt(3); return np.array(g),np.array([r*at,Z0,Z0,r*mul(z,a1),r*mul(omz,a2)])
    def geom(s,g):
        n=g.shape[3]; g0=np.moveaxis(g[:,:,0],2,0); dg=np.zeros((n,5,5,5),dtype=g.dtype); ddg=np.zeros((n,5,5,5,5),dtype=g.dtype)
        dg[...,1],dg[...,2]=np.moveaxis(g[:,:,1],2,0),np.moveaxis(g[:,:,2],2,0); ddg[...,1,1],ddg[...,2,2]=np.moveaxis(g[:,:,3],2,0),np.moveaxis(g[:,:,5],2,0); ddg[...,1,2]=ddg[...,2,1]=np.moveaxis(g[:,:,4],2,0)
        gi=np.linalg.inv(g0); Gl=.5*(np.einsum('nabc->nabc',dg)+np.einsum('nacb->nabc',dg)-np.einsum('nbca->nabc',dg))            # Gamma_{a bc}
        dGl=.5*(ddg+np.einsum('nacbm->nabcm',ddg)-np.einsum('nbcam->nabcm',ddg)); dgi=-np.einsum('nab,nbcm,ncd->nadm',gi,dg,gi,optimize=True)
        G=np.einsum('nra,nabc->nrbc',gi,Gl); dG=np.einsum('nram,nabc->nrbcm',dgi,Gl)+np.einsum('nra,nabcm->nrbcm',gi,dGl); return g0,gi,dg,dgi,G,dG
    def res(s,U,full=False):
        g,A=s.metric(U); g0,gi,dg,dgi,G,dG=s.geom(g); _,_,_,_,Gb,dGb=s.ref; n=g0.shape[0]
        if n!=s.P: k=n//s.P; Gb,dGb=np.tile(Gb,(k,1,1,1)),np.tile(dGb,(k,1,1,1,1))
        Ric=np.einsum('nrabr->nab',dG)-np.einsum('nrrab->nab',dG)+np.einsum('nrrs,nsab->nab',G,G)-np.einsum('nrbs,nsra->nab',G,G)
        C=G-Gb; xi=np.einsum('nab,nrab->nr',gi,C); dxi=np.einsum('nabm,nrab->nrm',dgi,C)+np.einsum('nab,nrabm->nrm',gi,dG-dGb)
        xl=np.einsum('nab,nb->na',g0,xi); dxl=np.einsum('nabm,nb->nam',dg,xi)+np.einsum('nab,nbm->nam',g0,dxi); nx=dxl-np.einsum('nrab,nr->nab',G,xl)
        dA=np.zeros((n,5,5),dtype=g.dtype); ddA=np.zeros((n,5,5,5),dtype=g.dtype)                                                  # dA[n,mu,nu]=d_nu A_mu
        dA[...,1],dA[...,2]=A[:,1].T,A[:,2].T; ddA[...,1,1],ddA[...,2,2]=A[:,3].T,A[:,5].T; ddA[...,1,2]=ddA[...,2,1]=A[:,4].T
        F=np.einsum('nba->nab',dA)-dA; dF=np.einsum('nbam->nabm',ddA)-ddA; Fm=np.einsum('nab,nbc->nac',F,gi); F2=np.einsum('nab,nab->n',np.einsum('nab,nbc->nac',gi,F),Fm)   # F_{ab}, F_a^c , F^{ab}F_{ab}
        T=2*(np.einsum('nac,nbc->nab',Fm,F)-g0*F2[:,None,None]/6); E=Ric-.5*(nx+np.einsum('nba->nab',nx))-T
        # Maxwell: nabla^m F_{m b}=g^{ma}(d_a F_{mb}-G^r_{am}F_{rb}-G^r_{ab}F_{mr})
        Mx=np.einsum('nma,nmba->nb',gi,dF)-np.einsum('nma,nram,nrb->nb',gi,G,F,optimize=True)-np.einsum('nma,nrab,nmr->nb',gi,G,F,optimize=True)
        Em=np.einsum('nab,nbc->nac',gi,E); x=1/(1-np.tile(s.Y,n//s.P)); z=np.tile(s.Z,n//s.P)
        rows=np.array([Em[:,0,0]*x**2,Em[:,1,1]*x**2,Em[:,2,2]*x**2,Em[:,3,3]*x**2,Em[:,4,4]*x**2,E[:,1,2],E[:,3,4]/(z*(1-z))*x,Em[:,3,0]*x**3,Em[:,4,0]*x**3,Mx[:,0]*x**2,Mx[:,3]/z*x**2,Mx[:,4]/(1-z)*x**2])
        if full: return rows,np.einsum('na,na->n',xl,xi)
        return rows
    def jets(s,u): u=u.reshape(12,s.P); return np.array([[D@u[k] for D in s.D] for k in range(12)])
    def solve(s,u=None,tol=3e-10,verbose=False):
        """Newton iteration with backtracking; Jacobian by complex step (all 6 jets of one unknown function at a time)"""
        P=s.P; u=np.zeros(12*P) if u is None else u.copy(); h=1e-30; R=s.res(s.jets(u)).ravel(); nr=np.abs(R).max()
        for it in range(20):
            if verbose: print('   Newton %d: max residual %.2e'%(it,nr),flush=True)
            if nr<tol: break
            U=s.jets(u); J=np.zeros((12*P,12*P))
            for k in range(12):
                UU=np.tile(U,(1,1,6)).astype(complex)
                for j in range(6): UU[k,j,j*P:(j+1)*P]+=1j*h
                dR=s.res(UU).imag/h
                for j in range(6): J[:,k*P:(k+1)*P]+=(dR[:,j*P:(j+1)*P,None]*s.D[j][None]).reshape(12*P,P)
            du=np.linalg.solve(J,-R); t=1.
            while True:
                Rn=s.res(s.jets(u+t*du)).ravel(); nn=np.abs(Rn).max()
                if nn<(1-t/4)*nr or t<1e-3 or nn<20*tol: break
                t/=2
            stalled=nn>nr/2 and nr<100*tol; u,R,nr=u+t*du,Rn,nn
            if stalled: break
        s.u=u; s.newton=(it,nr); return u
    def at(s,k,y0,z0):                                                          # barycentric evaluation of unknown k
        def b(x,w,x0):
            d=x0-x
            if np.abs(d).min()<1e-14: return (np.abs(d)<1e-14).astype(float)
            c=w/d; return c/c.sum()
        return b(s.y,s.wy,y0)@s.u.reshape(12,s.Ny,s.Nz)[k]@b(s.z,s.wz,z0)
    def phys(s,nz=40):
        """hatted charges (x_+=1): mh=8GM/3pi, Jh=4GJ/pi, qh, mu_i, Ah=Area/2pi^2, Smarr defect, z-variation of the charges"""
        t,w=np.polynomial.legendre.leggauss(nz); zz,w=(1+t)/2,w/2
        def ev(k,y0): return np.array([s.at(k,y0,z) for z in zz])
        inf=lambda k: ev(k,1.); hor=lambda k: ev(k,0.)
        mz=1+s.xm-inf(0)-inf(1); J1=s.O[0]+inf(7); J2=s.O[1]+inf(8); qz=s.q-2*inf(11); mu1,mu2=inf(9),inf(10)
        Q3=1+hor(2); Q4=Q3+zz*hor(3); Q5=Q3+(1-zz)*hor(4); Q7=hor(6)
        A=(w*np.sqrt(Q3*(Q4*Q5-zz*(1-zz)*Q7**2))).sum()
        av=lambda f:(w*f).sum(); d=dict(mh=av(mz),J1=av(J1),J2=av(J2),qh=av(qz),mu1=av(mu1),mu2=av(mu2),Ah=A)
        d['smarr']=d['mh']-(1-s.xm)*A-s.O[0]*d['J1']-s.O[1]*d['J2']-2*s.q*d['qh']
        d['var']=max(np.ptp(f) for f in (mz,J1,J2,qz,mu1,mu2)); return d
