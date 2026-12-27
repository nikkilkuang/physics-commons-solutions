"""Ungauged Dirac energy, marginal inner boundary, and conformal charge tests."""
from itertools import combinations
import mpmath as mp
import numpy as np
import sympy as sp
from check_charge_horizon_inverse import full_surface


def matrices():
    # An irreducible Clifford module with timelike index zero.
    sx=sp.Matrix([[0,1],[1,0]])
    sy=sp.Matrix([[0,-sp.I],[sp.I,0]])
    sz=sp.diag(1,-1)
    kron=sp.kronecker_product
    return [kron(sp.I*sy,sp.eye(2)),kron(sx,sx),kron(sx,sy),kron(sx,sz),kron(sz,sp.eye(2))]


def scalar_and_gravitational_identity(G):
    E=sp.eye(4)
    Z=sp.zeros(4)
    x,y=sp.symbols('x y',positive=True)
    X=[x,y,1/(x*y)]
    T=sum(X)
    deriv=[xi-T/3 for xi in X]
    potential=-4*sum(1/xi for xi in X)
    assert sp.factor(potential/4+T**2/3-sum(a*a for a in deriv)/2)==0
    # Work on the three embedded scalar coordinates with sum zero, equivalently
    # on the two independent orthonormal coordinates of their Euclidean plane.
    Y=sp.Matrix([[2,0,-1,3],[0,-2,1,5],[-2,2,0,-8]])/7
    t=[sp.Rational(2,9),sp.Rational(-1,6),sp.Rational(-1,18)]
    assert sum(t)==0 and all(sum(Y[:,j])==0 for j in range(4))
    time=G[0]
    spatial=G[1:]
    pair=[time*g for g in spatial]
    sums=lambda vs:sum(vs,Z)
    theta=sp.Matrix([[2,-1,3,5],[-1,4,0,-2],[3,0,-1,6],[5,-2,6,1]])/11
    tau=sp.trace(theta)
    c=sp.symbols('c',real=True)
    A=[sums(theta[i,j]*pair[j]/2 for j in range(4))+c*spatial[i] for i in range(4)]
    sl=sums(spatial[i]*A[i] for i in range(4))
    assert (sl-4*c*E+tau*time/2).applyfunc(sp.simplify)==Z
    for i,g in enumerate(spatial):
        assert sp.simplify(A[i]-g*sl-sums((theta[i,j]-tau*int(i==j))*pair[j]/2
                                           for j in range(4))+3*c*g)==Z
    geom=sl.H*sl-sums(ai.H*ai for ai in A)
    assert sp.simplify(geom-(12*c*c+(tau**2-sp.trace(theta**2))/4)*E)==Z
    # Reconstruct the Einstein scalar constraint contribution with no squares.
    density=sum(ti*ti for ti in t)+sum(s*s for s in Y)
    p=density*E/8+(potential/4+T*T/3)*E
    quart=sums(t[a]*Y[a,j]*pair[j]/4 for a in range(3) for j in range(4))
    dT=sums(X[a]*Y[a,j]*spatial[j]/2 for a in range(3) for j in range(4))
    p+=quart-dT
    M=[-t[a]*time+sums(Y[a,j]*spatial[j] for j in range(4))-2*deriv[a]*E for a in range(3)]
    assert (p-sums(a.H*a for a in M)/8).applyfunc(sp.factor)==Z
    # Strict positive mass term survives arbitrary trace k in the Witten operator.
    assert ((sl+sl.H)/2-4*c*E).applyfunc(sp.simplify)==Z


def horizon_projector(G):
    E=sp.eye(4)
    Z=sp.zeros(4)
    time=G[0]
    normal=G[4]
    B=time*normal
    P=(E+B)/2
    assert B.H==B and B*B==E and P.rank()==2
    assert P*time*P==Z and P*normal*P==Z
    for a in G[1:4]:
        assert P*normal*a*P==Z
        assert B*(sp.I*normal*a)==-(sp.I*normal*a)*B
    l=sp.Matrix([[3,5,1],[5,-2,4],[1,4,7]])/9
    k=sp.Matrix([[1,-4,2,-9],[-4,3,5,12],[2,5,-12,3],[-9,12,3,8]])/13
    s=sp.symbols('s',real=True)
    for eps in [-1,1]:
        Q=(E+eps*B)/2
        U=sp.zeros(4)
        for a in range(3):
            spin=sum((l[a,b]*G[b+1]*normal/2 for b in range(3)),Z)
            spin+=sum((k[a,b]*time*G[b+1]/2 for b in range(4)),Z)+s*G[a+1]
            U-=normal*G[a+1]*spin
        assert (Q*U*Q+(l.trace()+eps*k[:3,:3].trace())*Q/2).applyfunc(sp.simplify)==Z
    # Clifford wedges used in differentiating the mixed vacuum surface form.
    for a,b,c in combinations(range(5),3):
        assert G[a]*G[b]*G[c]==G[b]*G[c]*G[a]


def independent_stress_tests():
    rng=np.random.default_rng(5843)
    mink=np.diag([-1.,1.,1.,1.,1.])
    small=1.
    for _ in range(120):
        raw=rng.normal(size=(5,5))
        F=raw-raw.T
        b=rng.uniform(-.72,.72)
        B=np.eye(5)
        B[0,0]=B[1,1]=1/np.sqrt(1-b*b)
        B[0,1]=B[1,0]=b*B[0,0]
        F=B.T@F@B
        F2=np.einsum('ab,ab',F,mink@F@mink)
        stress=F@mink@F.T-mink*F2/4
        rho=stress[0,0]
        gap=(rho-np.linalg.norm(stress[0,1:]))/rho
        assert gap>0
        small=min(small,gap)
    # Plane wave control and Coulomb/magnetic fields with arbitrary transverse
    # radiative terms on a regular null cut. Raychaudhuri means F(l,e_A)=0.
    l=np.array([1.,0,0,0,1])
    ell=mink@l
    v=np.array([0.,1.,0.,0.,0.])
    wave=np.outer(ell,v)-np.outer(v,ell)
    def flux_gap(F):
        T=F@mink@F.T-mink*np.sum(F*(mink@F@mink))/4
        return T[0,0]**2-np.sum(T[0,1:]**2)
    assert abs(flux_gap(wave))<1e-13
    for e,b in ((1,0),(0,.5),(-1,.75)):
        F=13*wave.copy()
        F[0,4]+=e
        F[4,0]-=e
        F[2,3]+=b
        F[3,2]-=b
        assert np.linalg.norm(F@l-e*np.array([1.,0,0,0,-1]))<1e-12
        assert flux_gap(F)>0
    print('120 independent Maxwell stresses; minimum fractional strict gap',f'{small:.8g}')


def surface_tests(G):
    mp.mp.dps=75
    gamma=[mp.matrix([[complex(v) for v in row] for row in a.tolist()]) for a in G]
    fields=[mp.mpf(3)/11,-mp.mpf(1)/4,-mp.mpf(1)/44]
    assert abs(sum(fields))<mp.eps
    response=mp.matrix([[0,2,1,-4],[2,4,3,2],[1,3,-2,-1],[-4,2,-1,5]])/9
    response[0,0]=sum(response[i,i] for i in range(1,4))+sum(x*x for x in fields)/3
    worst=mp.mpf(0)
    currents=[[0]*4 for _ in range(3)]
    for sign in (-1,1):
        for spin in ((1,0),(2+3j,1-4j)):
            n,st=full_surface(mp.mpf('1e-12'),sign,spin,response,currents,fields,gamma)
            worst=max(worst,abs(n-st))
    assert worst<mp.mpf('2e-23')
    print('Four full five-metric uncharged surfaces with BF scalar response: maximum discrepancy',
          mp.nstr(worst,9))


def rest_frame_tests():
    # Build trial charge forms in boosted SU(2,2) frames; recover the time
    # plane by a positive square-root generalized Hermitian eigenproblem.
    import scipy.linalg as la
    rng=np.random.default_rng(295)
    eta=np.diag([1.,1.,-1.,-1.])
    worst=0.
    for _ in range(24):
        u,v,w=rng.uniform(.3,2.0,3)
        h=np.diag([u+v,w+v,u+w,2*v])
        b=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        b=.10*(b-b.conjugate().T)
        A=la.expm(eta@b)
        assert np.max(np.abs(A.conjugate().T@eta@A-eta))<2e-13
        M=A.conjugate().T@h@A
        vals,cols=la.eigh(eta,M)
        ords=np.argsort(-vals)
        U=cols[:,ords]/np.sqrt(np.abs(vals[ords]))
        target=np.diag(1/np.abs(vals[ords]))
        worst=max(worst,np.max(np.abs(U.conjugate().T@M@U-target)),
                        np.max(np.abs(U.conjugate().T@eta@U-eta)))
    assert worst<2e-12
    print('24 positive charge matrices in boosted frames: maximum rest-frame residual',f'{worst:.9g}')


if __name__=='__main__':
    gamma=matrices()
    scalar_and_gravitational_identity(gamma)
    horizon_projector(gamma)
    print('Exact five-dimensional Clifford, projected boundary and scalar superpotential identities passed.')
    independent_stress_tests()
    surface_tests(gamma)
    rest_frame_tests()
