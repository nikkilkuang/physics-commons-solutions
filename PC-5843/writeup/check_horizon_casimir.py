"""The five-dimensional action Hessian on a varying-scalar near-horizon solution.

Radial Mellin pairing and a compactly supported angular trial space keep both
ends of the integrations by parts explicit. All five spacetime indices enter.
"""

from itertools import permutations

import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss


MOMENTA = (2, -1)
NFREE = 3
SIZE = 9
delta = 0.23
alpha = 1.14
charges = np.array([0.04, -0.03, -0.01])


def arrays(y):
    """Coefficients at R=1 before applying the radial and angular exponents."""
    dtype = np.result_type(y, float)
    g = np.zeros((SIZE + 1, 5, 5), dtype)
    A = np.zeros((SIZE + 1, 3, 5), dtype)
    phi = np.zeros((SIZE + 1, 3), dtype)
    h = np.prod(y + 3*charges)
    warp = h**(1/3)
    pol = h - (y-alpha)**2/4 - delta**2
    rot = delta*(alpha-y)/(h-delta**2)
    c = warp*(1-delta**2/h)
    gamma = np.array([[warp/(4*pol),0,0],
                      [0,c,c*rot],[0,c*rot,c*rot**2+4*warp*pol/(h-delta**2)]])
    g[0,2:,2:] = gamma
    g[0,0,1] = g[0,1,0] = warp
    g[0,0,2:] = g[0,2:,0] = gamma[1,:]
    g[0,0,0] = -warp+c
    A[0,:,0] = A[0,:,3] = delta/(y+3*charges)
    A[0,:,4] = (y-alpha)/(y+3*charges)
    phi[0,:] = np.log(warp/(y+3*charges))
    # Angular shapes vanish together with their first derivative at both ends.
    # The r*v and v*(h_{kA},a_k) terms of the special conformal transformation
    # stay inside this trial space, including the trace-free breather.
    w = (y-1)**2*(2-y)**2
    g[1,2,3] = g[1,3,2] = w
    g[1,3,3] = w
    g[1,2,2] = -w*gamma[0,0]*np.linalg.inv(gamma)[1,1]
    A[2,:,2:] = w*np.array([[1,2,-1],[-1,1,3],[2,-1,1]])
    phi[3,:] = w*np.array([1,-2,1])
    for j in range(3):
        g[4+j,0,2+j] = g[4+j,2+j,0] = w
        A[7+j,j,0] = w
    return g,A,phi


def jets(y, p, sign):
    g,A,phi = arrays(y)
    # All shapes and background coefficients at unit radius are real analytic
    # in the orbit-space label. The holomorphic derivative supplies full jets.
    gs,As,phis = [u.imag/1e-22 for u in arrays(y+1e-22j)]
    dg = np.zeros((SIZE+1,5,5,5),complex)
    dA = np.zeros((SIZE+1,3,5,5),complex)
    dphi = np.zeros((SIZE+1,3,5),complex)
    dg[:,2] = gs
    dA[:,:,2,:] = As
    dphi[:,:,2] = phis
    for j,m in zip((3,4),MOMENTA):
        dg[1:,j] = 1j*sign*m*g[1:]
        dA[1:,:,j,:] = 1j*sign*m*A[1:]
        dphi[1:,:,j] = 1j*sign*m*phi[1:]
    cov_weights = np.array([1,-1,0,0,0])
    for i in range(SIZE+1):
        order = p if i else 0
        dg[i,1] = (order+cov_weights[:,None]+cov_weights[None,:])*g[i]
        dA[i,:,1,:] = (order+cov_weights)*A[i]
        dphi[i,:,1] = order*phi[i]
    F=dA-dA.swapaxes(-1,-2)
    return g,dg,A,F,phi,dphi


WEDGES=[]
for indices in permutations(range(5)):
    a,b,c,d,e=indices
    if b<c and d<e:
        parity=sum(indices[i]>indices[j] for i in range(5) for j in range(i+1,5))
        WEDGES.append((a,b,c,d,e,(-1)**parity))
ia,ib,ic,id_,ie,sgn=np.array(WEDGES).T


def density(g,dg,A,F,phi,dphi):
    inv=np.linalg.inv(g)
    vol=np.sqrt(-np.linalg.det(g))
    lower=(dg.swapaxes(-3,-2)+dg.swapaxes(-3,-1)-dg)/2
    conn=np.einsum('...ad,...dbc->...abc',inv,lower)
    ric=np.einsum('...ij,...aib,...bja->...',inv,conn,conn,optimize=True)
    trace=np.einsum('...bab->...a',conn)
    ric-=np.einsum('...ij,...aij,...a->...',inv,conn,trace,optimize=True)
    raised=inv[...,None,:,:]@F@inv[...,None,:,:]
    kinetic_F=np.sum(np.exp(-2*phi)*np.sum(F*raised,axis=(-2,-1)),axis=-1)/4
    kinetic_s=np.einsum('...si,...ij,...sj->...',dphi,inv,dphi,optimize=True)/2
    result=vol*(ric-kinetic_F-kinetic_s+4*np.sum(np.exp(-phi),axis=-1))
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        result-=np.sum(sgn*A[...,i,ia]*F[...,j,ib,ic]*F[...,k,id_,ie],axis=-1)/3
    return result


def batch_samples(p,npts):
    points,weights=leggauss(npts)
    points=1.5+points/2
    weights=weights/2
    inputs=[jets(y,p,1) for y in points]
    tests=[jets(y,-1-p,-1) for y in points]
    base,rows,cols=[],[],[]
    for i in range(len(inputs[0])):
        col=np.stack([d[i] for d in inputs])
        row=np.stack([d[i] for d in tests])
        base.append(col[:,0,None,None].copy())
        # Add one zero row and column to subtract each separate second variation.
        col[:,0]=0
        row[:,0]=0
        rows.append(row[:,:,None])
        cols.append(col[:,None,:])
    return base,[r+c for r,c in zip(rows,cols)],weights


def action_hessian(p,npts,radius=0.025):
    base,shapes,weights=batch_samples(p,npts)
    coefficient=np.zeros((SIZE+1,SIZE+1),complex)
    samples=8
    for j in range(samples):
        phase=np.exp(2j*np.pi*j/samples)
        t=radius*phase
        lag=density(*[b+t*a for b,a in zip(base,shapes)])
        coefficient+=np.einsum('a,aij->ij',weights,lag)/(samples*t*t)
    full=coefficient[1:,1:]-coefficient[0,None,1:]-coefficient[1:,0,None]+coefficient[0,0]
    aux=full[NFREE:,NFREE:]
    red=full[:NFREE,:NFREE]-full[:NFREE,NFREE:]@np.linalg.solve(aux,full[NFREE:,:NFREE])
    return full,red


def kinetic_form(npts):
    points,weights=leggauss(npts)
    mat=np.zeros((NFREE,NFREE))
    for t,w in zip(points,weights):
        g,A,phi=arrays(1.5+t/2)
        gamma=g[0,2:,2:]
        inv=np.linalg.inv(gamma)
        grav=g[1,2:,2:]
        assert abs(np.trace(inv@grav))<1e-14
        mat[0,0]+=w/2*np.sqrt(np.linalg.det(gamma))*np.trace(inv@grav@inv@grav)
        qi=np.exp(-2*phi[0])/2
        mat[1,1]+=w/2*np.sqrt(np.linalg.det(gamma))*sum(4*qi[i]*A[2,i,2:]@inv@A[2,i,2:]
                                                          for i in range(3))
        mat[2,2]+=w/2*np.sqrt(np.linalg.det(gamma))*2*phi[3]@phi[3]
    return mat


def principal_symbol():
    warp,xi_v,xi_r,q=sp.symbols("Gamma av ar Q", nonzero=True)
    g=sp.diag(sp.Matrix([[0,warp],[warp,0]]),sp.eye(3))
    inverse=g.inv()
    cov=sp.Matrix([xi_v,xi_r,0,0,0])
    raised=inverse*cov
    norm=cov.dot(raised)
    aux=sp.symbols("hvv hv1 hv2 hv3")
    weights=sp.symbols("h0:6")
    h=sp.zeros(5)
    h[0,0]=aux[0]
    for i in range(3):
        h[0,i+2]=h[i+2,0]=aux[i+1]
    angular=sp.Matrix([[weights[0],weights[1],weights[2]],
                       [weights[1],weights[3],weights[4]],
                       [weights[2],weights[4],weights[5]]])
    h[2:,2:]=angular
    tr=sp.trace(inverse*h)
    ric=(cov*(h*raised).T+(h*raised)*cov.T-norm*h-tr*cov*cov.T)/2
    ein=-warp*inverse*(ric-g*sp.trace(inverse*ric)/2)*inverse
    zero=lambda a: sp.expand(a)==0
    assert zero(ein[0,0]-xi_r**2*tr/(2*warp))
    for i in range(3):
        assert zero(2*ein[0,i+2]+xi_r**2*aux[i+1]/warp)
    tf=lambda a:a-sp.eye(3)*sp.trace(a)/3
    assert (tf(ein[2:,2:])-xi_v*xi_r*tf(angular)).applyfunc(sp.expand)==sp.zeros(3)
    assert zero(sp.diff(sp.trace(ein[2:,2:]),aux[0])-3*xi_r**2/(2*warp))
    pot=sp.Matrix([sp.Symbol("avector"),0,*sp.symbols("a1:4")])
    maxwell=2*warp*q*(norm*inverse*pot-raised*raised.dot(pot))
    assert zero(maxwell[0]+2*q*xi_r**2*pot[0]/warp)
    assert (maxwell[2:,:]-4*q*xi_v*xi_r*pot[2:,:]).applyfunc(sp.expand)==sp.zeros(3,1)
    p,lam=sp.symbols("p lam",real=True)
    coeff=p*(p+1)/2-sp.I*(p+sp.Rational(1,2))*lam
    assert zero(coeff-coeff.subs(p,p-1)-(p-sp.I*lam))
    assert zero(sp.conjugate(coeff)-coeff.subs(p,-1-p))
    print("All constrained Einstein and Maxwell principal rows and the "
          "special-conformal difference and adjoint identities hold exactly.")


def cut_and_drift():
    # The trace shift is computed from the induced metric on the displaced
    # affine null cut, including its nonzero intrinsic near-horizon shift.
    y=sp.symbols("y")
    G=sp.Function("G")(y)
    w=sp.Function("w")(y)
    a,b,m=sp.symbols("a b m", real=True)
    # A variable diagonal angular metric with determinant one, and k=b d/dphi.
    angle=sp.Symbol("phi",real=True)
    t=sp.exp(sp.I*m*angle)
    labels=(y,angle)
    gamma=sp.diag(1/G,G)
    grad=gamma.inv()*sp.Matrix([sp.diff(w*t,j) for j in labels])
    vec=-sp.Function("Gamma")(y)*grad
    shift=gamma*sp.Matrix([0,b])
    hj=vec.jacobian(labels)
    metric_change=gamma.diff(y)*vec[0]+hj.T*gamma+gamma*hj
    dt=sp.Matrix([sp.diff(w*t,j) for j in labels])
    metric_change+=shift*dt.T+dt*shift.T
    expected=2*sum(sp.diff(v,j) for v,j in zip(vec,labels))+2*b*sp.I*m*w*t
    assert sp.simplify(sp.trace(gamma.inv()*metric_change)-expected)==0
    h=a-b
    P=1-a-b-a*b+a*a+b*b
    # Consistency with the explicit one-rotation unequal-spin deformation.
    ratio=sp.factor(a*(P+3*h)/(b*(P-3*h)))
    assert ratio.subs({a:sp.Rational(5,17),b:sp.Rational(8,17)})==-sp.Rational(1,12)
    # On any strictly unequal spin pair the drift slope varies with charge norm.
    c=sp.symbols("s", real=True)
    slope=a*(P-c+3*h)/(b*(P-c-3*h))
    assert sp.factor(sp.diff(slope,c)-6*a*h/(b*(P-c-3*h)**2))==0
    print("Finite-cut trace symbol checked with a varying link and warp. The "
          "known unequal-spin one-rotation example gives the exact slope -1/12.")


def main():
    principal_symbol()
    cut_and_drift()
    p=3
    full,red=action_hessian(p,22)
    _,older=action_hessian(p-1,22)
    _,adj=action_hessian(-1-p,22,0.031)
    mass=kinetic_form(30)
    mag=np.linalg.norm(red)
    drift=MOMENTA[0]
    shift=np.linalg.norm(red-older-(p-1j*drift)*mass)/mag
    herm=np.linalg.norm(red.conj().T-adj)/mag
    imag=np.linalg.norm((red-red.conj().T)/(2j)+(p+0.5)*drift*mass)/mag
    print("Mass diagonal:",np.diag(mass),"angular off-diagonal:",red[~np.eye(NFREE,dtype=bool)])
    print("relative shift, adjoint and imaginary-part errors:",shift,herm,imag)
    print("uneliminated coupling norms:",
          np.linalg.norm(full[:NFREE,NFREE:]),np.linalg.norm(full[NFREE:,:NFREE]))
    assert min(np.diag(mass))>0 and np.linalg.norm(red[~np.eye(NFREE,dtype=bool)])>1e-4
    assert max(shift,herm,imag)<2e-8
    _,first=action_hessian(1,28,0.055)
    first_anti=np.linalg.norm((first-first.conj().T)/(2j)+1.5*drift*mass)/np.linalg.norm(first)
    shift_one=np.linalg.norm(older-first-(2-1j*drift)*mass)/mag
    print("Order-one trace-free sector on an independent quadrature: "
          f"imaginary-part discrepancy {first_anti:.3g}, shift discrepancy {shift_one:.3g}.")
    assert max(first_anti,shift_one)<2e-8


if __name__=="__main__":
    main()
