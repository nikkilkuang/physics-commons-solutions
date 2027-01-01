"""solver with reference metric = pull-back of the round metric by phi(x)=Lam x/|Lam x| , Lam=diag(l1,l1,l3,l4); transfer of solutions between different Lam"""
from s16b import *
from u1solver import jac as jacp
# E_a x = J_a x  (4x4), from the definition of the frame in u1solver (z1=x1+i x2=sqrt(1-x)e^{i phi1}, z2=x3+i x4=sqrt(x)e^{i phi2})
def frame_matrices():
    x=.3; s=np.sqrt(x*(1-x)); c1=(2j*s*(-1/(2*np.sqrt(1-x)))-1j*(x/s)*np.sqrt(1-x))/np.sqrt(x); c2=(2j*s/(2*np.sqrt(x))+1j*((1-x)/s)*np.sqrt(x))/np.sqrt(1-x)
    J=np.zeros((3,4,4))
    for k in range(4):
        X=np.eye(4)[k]; z1=X[0]+1j*X[1]; z2=X[2]+1j*X[3]; w1=c1*np.conj(z2); w2=c2*np.conj(z1)
        for a,(u1,u2) in enumerate(((w1/2,w2/2),(1j*w1/2,1j*w2/2),(1j*z1,1j*z2))): J[a,:,k]=[u1.real,u1.imag,u2.real,u2.imag]
    return J
JF=frame_matrices()
class Jet:
    def __init__(s,v,d,dd): s.v,s.d,s.dd=v,d,dd
    def __mul__(f,g): 
        if not isinstance(g,Jet): return Jet(f.v*g,f.d*g,f.dd*g)
        return Jet(f.v*g.v,f.d*g.v+f.v*g.d,f.dd*g.v+f.v*g.dd+f.d[:,None]*g.d[None]+(f.d[None]*g.d[:,None]))
    __rmul__=__mul__
    def __add__(f,g): return Jet(f.v+g.v,f.d+g.d,f.dd+g.dd)
    def __sub__(f,g): return Jet(f.v-g.v,f.d-g.d,f.dd-g.dd)
    def inv(f): i=1/f.v; return Jet(i,-f.d*i**2,-f.dd*i**2+2*f.d[:,None]*f.d[None]*i**3)
def quad(M,X):
    q=lambda M:np.einsum('ij,iN,jN->N',M,X,X); D=lambda M,c:JF[c].T@M+M@JF[c]      # E_c (x^T M x)
    return Jet(q(M),np.array([q(D(M,c)) for c in range(3)]),np.array([[q(D(D(M,d),c)) for d in range(3)] for c in range(3)]))   # E_c E_d f
def ref_metric(Lam,X):
    L2=np.diag(np.asarray(Lam)**2); r=quad(L2,X).inv(); lin=[quad(L2@JF[a],X)*r for a in range(3)]; out=np.zeros((10,13,X.shape[1]))
    for i,(a,b) in enumerate(((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))):
        g=(quad(JF[a].T@L2@JF[b],X)*r-lin[a]*lin[b])*4.0; out[1+i,0]=g.v; out[1+i,1:4]=g.d; out[1+i,4:]=g.dd.reshape(9,-1)
    out[0,0]=1; return out
class SL(S16):
    def __init__(B,lev,Lam=(1,1,1,1),**k):
        B.Lam=np.array(Lam,float); super().__init__(lev,**k)
    def points(B):
        x=np.tile(B.S.x,B.Np); t1=np.repeat(B.t1,B.Nx); t2=np.repeat(B.t2,B.Nx)
        # phases: charge mu=al*v1+be*v2 at angles (phi1,phi2): mu.phi = al*(v1.phi)+be*(v2.phi) = al*t1+be*t2
        V=np.array([B.v1,B.v2],float); ph=np.linalg.solve(V,np.array([t1,t2])); B.phi=ph
        return np.array([np.sqrt(1-x)*np.cos(ph[0]),np.sqrt(1-x)*np.sin(ph[0]),np.sqrt(x)*np.cos(ph[1]),np.sqrt(x)*np.sin(ph[1])])
    def setref(B,z=None):
        """reference metric; frame components in the rotated slice: tables are taken at phi=0 with factors e^{i mu.phi}; the frame component of charge q at phi has the extra phase e^{-iq(phi1+phi2)}"""
        X=B.points(); j=ref_metric(B.Lam,X); g,dg,gi,det,U,dU=conn(rot(B,j,X)); B.ref=(U,dU)
def rotmat(B):
    """the code stores fields F_f(x,t)=sum v_c e^{i mu.phi} instead of e^{i(m,n).phi}, (m,n)=mu-q(1,1): i.e. components in the frame rotated by chi=phi1+phi2 about E3"""
    chi=B.phi.sum(0); return np.cos(chi),np.sin(chi)
def rot(B,j,X):
    # W'=e^{i chi} W : W' = E1'-iE2' ; frame E' = (E1',E2',E3) is NOT left-invariant, but the code only uses pointwise algebra with components and derivatives in the frame E at phi=0 transported by the torus action
    c,s=rotmat(B); O=np.zeros((3,3,len(c))); O[0,0]=c; O[0,1]=s; O[1,0]=-s; O[1,1]=c; O[2,2]=1    # E'_a = O_ab E_b
    idx={(0,0):1,(0,1):2,(0,2):3,(1,1):4,(1,2):5,(2,2):6}; G=np.empty((3,3,13,j.shape[2]))
    for (a,b),i in idx.items(): G[a,b]=G[b,a]=j[i]
    v=np.einsum('acN,bdN,cdN->abN',O,O,G[:,:,0]); d=np.einsum('ecN,agN,bhN,ghcN->abeN',O,O,O,G[:,:,1:4]); dd=np.einsum('ecN,fdN,agN,bhN,ghcdN->abefN',O,O,O,O,G[:,:,4:].reshape(3,3,3,3,-1))
    o=np.zeros_like(j); o[0]=j[0]
    for (a,b),i in idx.items(): o[i,0]=v[a,b]; o[i,1:4]=d[a,b]; o[i,4:]=dd[a,b].reshape(9,-1)
    return o
def eval_fields(B,z,X):
    """true left-invariant frame components (10,N) at points X (4,N)"""
    z1=X[0]+1j*X[1]; z2=X[2]+1j*X[3]; x=np.clip(np.abs(z2)**2,1e-13,1-1e-13); p1=np.angle(z1); p2=np.angle(z2); out=np.zeros((10,X.shape[1])); cache={}
    for c,f,(m,n),a,b in B.blk:
        M,Nn=abs(m),abs(n); v=np.zeros(len(x))
        for l in range(b-a):
            if (l,M,Nn) not in cache: cache[l,M,Nn]=jacp(l,M,Nn,2*x-1,0)*np.sqrt(2.0**(M+Nn+1))*(1-x)**(M/2)*x**(Nn/2)
            v+=z[a+l]*cache[l,M,Nn]
        v=v*np.exp(1j*(m*p1+n*p2)); fac=1.0 if c==(0,0) and QF[f]==0 else 2.0
        for i in np.nonzero(CO[f])[0]: out[i]+=fac*np.real(CO[f][i]*v)
    return out
def transfer(B,A,zA):
    """solution zA of solver A (reference Lam_A) in the coordinates of solver B: new = psi^* old, psi(x)=M x/|M x|, M=Lam_A^{-1} Lam_B"""
    X=B.points(); M=B.Lam/A.Lam; Y=M[:,None]*X; r=np.sqrt((Y**2).sum(0)); Y=Y/r; v=eval_fields(A,zA,Y)
    # d psi(E_a) at x = P_Y (M J_a x)/r ; components in the frame at Y
    C=np.empty((3,3,X.shape[1]))
    for a in range(3):
        w=M[:,None]*(JF[a]@X)/r; w-=Y*(Y*w).sum(0)
        for b in range(3): C[a,b]=(w*(JF[b]@Y)).sum(0)
    G=np.empty((3,3,X.shape[1]))
    for (a,b),i in {(0,0):1,(0,1):2,(0,2):3,(1,1):4,(1,2):5,(2,2):6}.items(): G[a,b]=G[b,a]=v[i]
    G=np.einsum('acN,bdN,cdN->abN',C,C,G); Av=np.einsum('acN,cN->aN',C,v[7:])
    # rotate to the slice frame of the code
    c,s=rotmat(B); O=np.zeros((3,3,len(c))); O[0,0]=c; O[0,1]=s; O[1,0]=-s; O[1,1]=c; O[2,2]=1
    G=np.einsum('acN,bdN,cdN->abN',O,O,G); Av=np.einsum('acN,cN->aN',O,Av); return B.project(np.array([G[0,0],G[0,1],G[0,2],G[1,1],G[1,2],G[2,2],v[0],Av[0],Av[1],Av[2]]))
if __name__=='__main__':
    # tests: ref_metric with Lam=1 is 4*delta ; the reference metric itself has (up to truncation) DeTurck vector zero and solves the round equations
    B=SL(16,(1,1,1,1)); C=S16(16); print('ref diff',abs(B.ref[0]-C.ref[0]).max(),abs(B.ref[1]-C.ref[1]).max())
    for lev in (16,24):
        A=SL(8); B=SL(lev,(.8,.8,1,.7)); z=transfer(B,A,A.z0); r,R=B.F(z,.75,True); print(lev,'round metric in stretched coordinates: max residual %.1e'%abs(R).max(),fmt(B.info(z,.75)))
