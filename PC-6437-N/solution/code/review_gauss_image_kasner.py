# Fully independent test of Lemma 10 on the Levi-Civita (Kasner) metric, coordinates q=(r,phi,z), u=r^k, g=diag(r^{2k(k-1)}, r^{2(1-k)}, r^{2k(k-1)}).
# No conformal trick: K_gamma from the Brioschi formula, flux from g, A_M from Christoffel symbols of g, parallel transport with Christoffel symbols of ghat=u^2 g.
import sympy as sp, numpy as np, sys
k0=float(sys.argv[1]) if len(sys.argv)>1 else 0.3
r,p,z,a,b=sp.symbols('r p z a b',real=True); q=(r,p,z); k=sp.Float(k0)
g=sp.diag(r**(2*k*(k-1)),r**(2*(1-k)),r**(2*k*(k-1))); u=r**k; gh=u**2*g
def chris(G):
    Gi=G.inv(); return [[[sum(Gi[i,l]*(sp.diff(G[l,j],q[m])+sp.diff(G[l,m],q[j])-sp.diff(G[j,m],q[l])) for l in range(3))/2 for m in range(3)] for j in range(3)] for i in range(3)]
Cg=sp.lambdify(r,sp.Array(chris(g)).tolist(),'numpy'); Ch=sp.lambdify(r,sp.Array(chris(gh)).tolist(),'numpy')
def arr(C,rr):
    o=np.zeros(rr.shape+(3,3,3)); L=C(rr)
    for i in range(3):
        for j in range(3):
            for m in range(3): o[...,i,j,m]=L[i][j][m]
    return o
# Sigma: r=1+a, phi=b, z=f(a,b)
f=sp.Rational(1,5)*a*b+sp.Rational(3,10)*a**2-sp.Rational(1,10)*b**2+sp.Rational(1,5)*sp.sin(2*a+b)
sub={r:1+a}; gs=g.subs(sub); J=sp.Matrix([[1,0],[0,1],[sp.diff(f,a),sp.diff(f,b)]]); gam=(J.T*gs*J)
E,F,G=gam[0,0],gam[0,1],gam[1,1]; D=sp.diff
ders=sp.lambdify((a,b),[E,F,G,D(E,a),D(E,b),D(F,a),D(F,b),D(G,a),D(G,b),D(E,b,2),D(F,a,b),D(G,a,2)],'numpy')
def KdA(x,y):
    E,F,G,Ea,Eb,Fa,Fb,Ga,Gb,Ebb,Fab,Gaa=[np.asarray(v,float)*np.ones_like(x) for v in ders(x,y)]
    def det3(m): return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
    d1=det3([[-Ebb/2+Fab-Gaa/2,Ea/2,Fa-Eb/2],[Fb-Ga/2,E,F],[Gb/2,F,G]]); d2=det3([[0*E,Eb/2,Ga/2],[Eb/2,E,F],[Ga/2,F,G]])
    return (d1-d2)/(E*G-F**2)**1.5
gamf=sp.lambdify((a,b),[E,F,G],'numpy')
ff=sp.lambdify((a,b),[f,D(f,a),D(f,b)],'numpy')
def run(R,bulge,nphi=1200,nr=800):
    th=np.arange(nphi)*2*np.pi/nphi; dth=2*np.pi/nphi; A,B=R*np.cos(th),R*np.sin(th)
    rho=(np.arange(nr)+.5)/nr*R; dr=R/nr; T,RR=np.meshgrid(th,rho,indexing='ij'); AA,BB=RR*np.cos(T),RR*np.sin(T)
    intK=np.sum(KdA(AA,BB)*RR)*dr*dth
    e,F_,G_=[np.asarray(v)*np.ones_like(A) for v in gamf(A,B)]; det=np.sqrt(e*G_-F_**2); la=k0/(1+A)
    flux=np.sum(det*((G_*la)*np.cos(th)+(-F_*la)*np.sin(th))/det**2)*R*dth   # sqrt(gamma) gamma^{ab} l_b m_a
    LHS=flux-intK
    f0,fa,fb=ff(A,B); X=np.stack([1+A,B,f0],-1); rr=X[:,0]
    gd=np.stack([rr**(2*k0*(k0-1)),rr**(2*(1-k0)),rr**(2*k0*(k0-1))],-1); uu=rr**k0
    t=np.stack([-B,A,-fa*B+fb*A],-1)          # dX/dth
    nl=np.stack([-fa,-fb,1+0*fa],-1); nrm=np.sqrt(np.sum(nl**2/gd,-1)); nu=nl/gd/nrm[:,None]   # unit normal, up
    # A_M(t,.)+ (omega/u) t : covariant derivative of nu along c
    dnu=(np.roll(nu,-1,0)-np.roll(nu,1,0))/(2*dth)+np.einsum('kijm,kj,km->ki',arr(Cg,rr),t,nu)
    om=nu[:,0]*k0/rr
    v=dnu+om[:,None]*t; lA=np.sum(np.sqrt(np.sum(gd*v**2,-1)))*dth
    # S: z=f+bulge(1-rho^2/R^2); energy and radial transport in ghat
    F0,Fa,Fb=ff(AA,BB); Fa=Fa-2*bulge*AA/R**2; Fb=Fb-2*bulge*BB/R**2; r2=1+AA
    Gd=np.stack([r2**(2*k0*(k0-1)),r2**(2*(1-k0)),r2**(2*k0*(k0-1))],-1)
    ee=Gd[...,0]+Gd[...,2]*Fa**2; ff_=Gd[...,2]*Fa*Fb; gg_=Gd[...,1]+Gd[...,2]*Fb**2
    en=np.sum((k0/r2)**2/Gd[...,0]*np.sqrt(ee*gg_-ff_**2)*RR)*dr*dth
    hh=np.ones(3)                              # ghat at the centre (r=1) is the identity
    V=np.tile(np.eye(3),(nphi,1,1)); I=np.eye(3)[None]
    td=np.stack([np.cos(T),np.sin(T),Fa*np.cos(T)+Fb*np.sin(T)],-1)*dr
    for j in range(nr):
        m=np.einsum('kijm,kj->kim',arr(Ch,r2[:,j]),td[:,j]); V=np.linalg.solve(I+m/2,(I-m/2)@V)
    ghd=uu[:,None]**2*gd; nuh=nu/uu[:,None]
    N=np.einsum('ki,ki,kij->kj',ghd,nuh,V); N1=np.roll(N,-1,0); lenN=np.sum(np.linalg.norm(N1-N,axis=1))
    orth=np.max(np.abs(np.einsum('kia,ki,kib->kab',V,ghd,V)-np.eye(3)))
    N0=N.mean(0); N0/=np.linalg.norm(N0)
    sol=2*np.sum(np.arctan2(np.einsum('i,ki->k',N0,np.cross(N,N1)),1+N@N0+N1@N0+np.sum(N*N1,1)))
    dV=(np.roll(V,-1,0)-np.roll(V,1,0))/(2*dth)+np.einsum('kijm,kj,kmb->kib',arr(Ch,rr),t,V)
    af=np.einsum('kia,ki,kib->kab',V,ghd,dV); af=(af-np.swapaxes(af,1,2))/2
    an=np.sum(np.sqrt(np.sum(af**2,(1,2))/2))*dth
    be=np.sum(af[:,2,1]*N[:,0]+af[:,0,2]*N[:,1]+af[:,1,0]*N[:,2])*dth
    md=lambda v: v-2*np.pi*np.round(v/2/np.pi)
    print('k=%.2f R=%.2f bulge=%.2f: flux=%.5f intK=%.5f LHS=%.5f | int|A+w/u|=%.5f len(N)=%.5f solid=%.5f beta=%.5f oint|a|=%.5f energy=%.5f | LHS+solid-beta=%.1e | wrong sign of K: %.1e | orth err %.0e | dist<=len^2/2+|a|:%s len ok:%s |a|<=energy:%s'%(k0,R,bulge,flux,intK,LHS,lA,lenN,sol,be,an,en,md(LHS+sol-be),md(flux+intK+sol-be),orth,abs(md(LHS))<=lenN**2/2+an,lenN<=lA+an+1e-5,an<=en))
for R,bu in ((.3,.2),(.5,.5),(.7,.3),(.7,-.6)): run(R,bu)
