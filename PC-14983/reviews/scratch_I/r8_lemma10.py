# Lemma 10: rank of the three gap functionals omega_k on the 6-dim space of affine perturbations, kernel; and rank on the slice B_p
import numpy as np
rng=np.random.default_rng(1)
def J(g): return np.array([g[1],-g[0]])
def test(l,ell,h):
    # affine functions L_k(z)=ell_k.z+h_k ; field q=sum l_i prod_{j!=i}L_j J grad L_i
    ell=np.array(ell,float);h=np.array(h,float);l=np.array(l,float)
    L=lambda k,z: ell[k]@z+h[k]
    def q(z): 
        return sum(l[i]*np.prod([L(j,z) for j in range(3) if j!=i])*J(ell[i]) for i in range(3))
    def Dq(z,e=1e-6): return np.array([(q(z+e*np.eye(2)[k])-q(z-e*np.eye(2)[k]))/(2*e) for k in range(2)]).T
    V={}
    for (i,j) in [(0,1),(1,2),(0,2)]: V[(i,j)]=np.linalg.solve(ell[[i,j]],-h[[i,j]])
    Ks=[]
    def omega(qd):
        w=[]
        for k in range(3):
            ends=[V[p] for p in V if k in p]
            dA=[-np.linalg.solve(Dq(z),qd(z)) for z in ends]
            tdir=(ends[1]-ends[0]); T=np.linalg.norm(tdir); tdir/=T
            m=[-ell[k]@dA[0],-ell[k]@dA[1]]        # m_k at the two vertices
            mu=(m[1]-m[0])/T
            nrm=ell[k]/ (ell[k]@ell[k])            # unit so that L_k(nrm)=1
            # m_k = m0+mu*s (no normal part), gradient: mu*tdir + 0*normal ; choose zero normal component
            gradm=mu*tdir
            s=0.37*T; z=ends[0]+s*tdir
            K=(q(z+1e-5*nrm)-q(z-1e-5*nrm))@ell[k]/(2e-5)
            val=-K*(m[0]+mu*s)+qd(z)@ell[k]+q(z)@gradm
            S=s*(T-s); w1=val/S
            s=0.81*T; z=ends[0]+s*tdir
            K=(q(z+1e-5*nrm)-q(z-1e-5*nrm))@ell[k]/(2e-5)
            val=-K*(m[0]+mu*s)+qd(z)@ell[k]+q(z)@gradm
            w2=val/(s*(T-s)); assert abs(w1-w2)<1e-4*(1+abs(w1)),(w1,w2)
            w.append(w1)
        return np.array(w)
    basis=[lambda z,a=a,b=b:np.array([[1,0],[0,1]][a])*[1,z[0],z[1]][b] for a in range(2) for b in range(3)]
    O=np.array([omega(b) for b in basis]).T
    sv=np.linalg.svd(O)[1]
    # translations are in the kernel: d/dt q(z+tv)
    tr=[omega(lambda z,v=v:Dq(z)@v) for v in np.eye(2)]
    # slice: first row of linear part zero -> basis elements const1,const2, (0,x),(0,y) if P2 nondegenerate, at the point where grad P=0
    return sv, np.abs(np.array(tr)).max()
for l in [(3,1,4),(3,1,3),(1.5,1,1.7)]+[tuple(rng.uniform(.5,3,3)) for _ in range(6)]:
    a=np.sort(rng.uniform(-1,1,3)); ell=[(a[0],1),(a[1],1),(a[2],1)]; h=rng.uniform(-1,1,3)
    sv,tr=test(l,ell,h); print(np.round(l,3),'singular values',sv,'translations',tr)
